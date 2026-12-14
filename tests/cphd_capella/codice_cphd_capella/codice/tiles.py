"""Passo 2e: dal grezzo ai tasselli regionali.

Per ogni impulso: lettura (coniugata), AmpSF, correzione del moto sul centro del tassello (rampa lungo la frequenza
piu' fase di portante), trasformata lungo la frequenza (29.160 punti, nessuna finestra), ritaglio di NR celle di
distanza attorno al centro. Nel tempo lento: media pesata con una finestra di Hann lunga TW, pesi moltiplicati per
l'intervallo vero fra gli impulsi, normalizzata sulla somma dei pesi; griglia di uscita uniforme a FS. Gli 8 impulsi
vuoti hanno peso zero. Si salva anche il baricentro dei tempi di ogni campione (tbar), che e' il tempo vero da usare.

Uso: python tiles.py [--prova]
"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import scipy.fft as sfft
from multiprocessing import Pool
from comune import *

FS = 1000.0
TW = 0.004
NR = 2048
NB = 256
NPROC = 24

TILES = {
    "cheope": obliquo_a_enu(0, 0),
    # terreno nudo nella stessa fascia di distanza di Cheope, ai due lati in azimut (scelto sull'immagine di ampiezza)
    "nordovest": obliquo_a_enu(-100, 660),
    "sudest": obliquo_a_enu(-130, -900),
    # terreno nudo piu' vicino al radar
    "pianoro_ovest": obliquo_a_enu(-650, 350),
    # necropoli accanto a Cheope: monumenti bassi, fuori dalla definizione sigillata di terreno, solo confronto dichiarato
    "cim_ovest": obliquo_a_enu(-130, 290),
    "cim_est": obliquo_a_enu(80, -300),
    # esplorativi
    "chefren": np.array([-330.5, -343.6, 10.0]),
    "micerino": np.array([-574.6, -737.1, 0.0]),
    "srp": ecef_to_enu(SRP_ECF)[0],
}

P = PVP()
DT = np.gradient(P.t)
VAL = P.valid.astype(np.float32)
TJ0 = P.t[0] + TW / 2
NJ = int(np.floor((P.t[-1] - TW / 2 - TJ0) * FS)) + 1


def prepara(nomi):
    return {k: P.dtoa(enu_to_ecef(TILES[k])[0]) for k in nomi}


def lavora(args):
    ja, jb, nomi, prefisso = args
    dtoa = G_DTOA
    tj = TJ0 + np.arange(ja, jb) / FS
    n_lo = int(np.searchsorted(P.t, tj[0] - TW / 2, "left")); n_hi = int(np.searchsorted(P.t, tj[-1] + TW / 2, "right"))
    acc = {k: np.zeros((jb - ja, NR), np.complex64) for k in nomi}
    wsum = np.zeros(jb - ja); tsum = np.zeros(jb - ja)
    for a in range(n_lo, n_hi, NB):
        b = min(a + NB, n_hi)
        x = leggi_impulsi(a, b, P.amp, VAL)
        tn = P.t[a:b]
        j0 = max(ja, int(np.ceil((tn[0] - TW / 2 - TJ0) * FS))); j1 = min(jb, int(np.floor((tn[-1] + TW / 2 - TJ0) * FS)) + 1)
        if j1 <= j0:
            continue
        d = tn[:, None] - (TJ0 + np.arange(j0, j1) / FS)[None, :]
        W = np.where(np.abs(d) < TW / 2, 0.5 * (1 + np.cos(2 * np.pi * d / TW)), 0.0) * (DT[a:b] * VAL[a:b])[:, None]
        wsum[j0 - ja:j1 - ja] += W.sum(0); tsum[j0 - ja:j1 - ja] += (W * d).sum(0)
        Wt = np.ascontiguousarray(W.T).astype(np.complex64)
        for k in nomi:
            dt = dtoa[k][a:b]
            y = sfft.fft(x * rampa(P.scss[a:b] * dt), axis=1, overwrite_x=True)
            yc = np.concatenate([y[:, -NR // 2:], y[:, :NR // 2]], axis=1)
            yc *= fasore(P.sc0[a:b] * dt).astype(np.complex64)[:, None]
            acc[k][j0 - ja:j1 - ja] += Wt @ yc
    for k in nomi:
        m = np.load(f"{DERIVATI}/{prefisso}_{k}.npy", mmap_mode="r+")
        m[ja - G_JOFF:jb - G_JOFF] = acc[k] / np.maximum(wsum, 1e-30)[:, None].astype(np.float32)
        m.flush(); del m
    return ja, jb, wsum, tsum / np.maximum(wsum, 1e-30)


if __name__ == "__main__":
    prova = "--prova" in sys.argv
    if prova:
        nomi = ["srp", "cheope"]; prefisso = "tileprova_1004"
        jc = int((16.437 - TJ0) * FS); j_lo, j_hi = jc - 1000, jc + 1000
        nproc = 8
    else:
        nomi = list(TILES); prefisso = "tile_1004"; j_lo, j_hi = 0, NJ; nproc = NPROC
    G_DTOA = prepara(nomi); G_JOFF = j_lo
    for k in nomi:
        m = np.lib.format.open_memmap(f"{DERIVATI}/{prefisso}_{k}.npy", mode="w+", dtype=np.complex64, shape=(j_hi - j_lo, NR)); del m
    bordi = np.linspace(j_lo, j_hi, nproc * 4 + 1).astype(int)
    lavori = [(int(bordi[i]), int(bordi[i + 1]), nomi, prefisso) for i in range(len(bordi) - 1)]
    t0 = time.time()
    wsum = np.zeros(j_hi - j_lo); dtbar = np.zeros(j_hi - j_lo)
    with Pool(nproc) as pool:
        for ja, jb, w, tb in pool.imap_unordered(lavora, lavori):
            wsum[ja - j_lo:jb - j_lo] = w; dtbar[ja - j_lo:jb - j_lo] = tb
            print(f"  fatto {ja}-{jb}  {time.time() - t0:.0f} s", flush=True)
    tj = TJ0 + np.arange(j_lo, j_hi) / FS
    np.save(f"{DERIVATI}/{prefisso}_tempi.npy", np.column_stack([tj, tj + dtbar, wsum]))
    json.dump({"FS": FS, "TW": TW, "NR": NR, "TJ0": TJ0, "j_lo": j_lo, "j_hi": j_hi, "NJ": NJ,
               "tiles_enu": {k: list(map(float, TILES[k])) for k in nomi},
               "convenzione": "coniugato alla lettura; fase = +2 pi f dTOA; colonna c = cella di distanza c - NR/2 rispetto al centro del tassello; passo 1/(NS*SCSS)",
               "tempi": "colonne di _tempi.npy: tempo nominale, baricentro vero, somma dei pesi"},
              open(f"{DERIVATI}/{prefisso}_meta.json", "w"), indent=1)
    print("fine", time.time() - t0, "s; scarto massimo del baricentro", np.abs(dtbar).max(), "s; pesi min/max", wsum.min(), wsum.max())
