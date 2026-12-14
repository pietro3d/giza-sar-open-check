"""Passo 3h, ESPLORATIVO: la riga a 1,95 Hz viene da una zona piccola o da tutta la striscia?
Si divide la striscia nord in pezzi lungo lo spigolo (gruppi di colonne). Ogni pezzo ha i suoi pesi e il suo fondo.
Una sorgente piccola da' un pezzo con la riga molto alta e gli altri niente; una riga distribuita da' poco in ogni pezzo.
Riferimenti: vibrazione finta di tutto il corpo (distribuita) e frequenze di solo fondo."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from bp import *
from passo2v_serie import CONTROLLO, UM
from cieco import finestra
import passo2zd_cheope as zd

if __name__ == "__main__":
    mm = np.load(f"{DERIVATI}/maschere_cheope_ovest.npz"); reg = mm["reg"]
    p, x0, ok, meta = zd.griglia_ovest_larga(0.0); T = Tassello(zd.TILE, "tile_1004"); tm = float(T.t.mean())
    sel = reg >= 5; pts = p[sel]; rk = reg[sel]; rr, cc = np.nonzero(sel)
    fm = json.load(open(zd.F_META)); gam = complex(fm["regioni"]["corpo"]["g_re"], fm["regioni"]["corpo"]["g_im"])
    with Pool(24) as pool:
        S, tb, _ = zd.serie(pool, 24, pts); SR, _, _ = zd.serie(pool, 24, pts, dati=zd.F_FINTO)
    SR /= np.complex64(gam); ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean()); df = 1 / (nb * dtb); w = finestra(nb)
    fc = np.concatenate([np.arange(c[0], c[1], df / 2) for c in CONTROLLO])
    Ec = np.exp(-2j * np.pi * np.outer(fc, ts)) * w[None]
    enu = (pts - ORIGIN) @ BASIS.T if "BASIS" in globals() else None

    def riga(Sk, f0, largo=0.03, SRk=None, phi=None):
        if phi is not None:
            dm = (np.exp(1j * phi) - 1).astype(np.complex64); Sk = Sk + dm[:, None] * SRk
        Ik = Sk.sum(axis=0); v = (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())
        f = np.arange(f0 - largo, f0 + largo + 1e-9, df / 16); A = np.abs(np.exp(-2j * np.pi * np.outer(f, ts)) @ (w * v))
        sg = float(np.sqrt(np.mean(np.abs(Ec @ v) ** 2))); i = int(np.argmax(A))
        return A[i] / sg, f[i], 2 * A[i] * UM, 2 * sg * UM

    cols = np.unique(cc); print(f"striscia nord: {len(pts)} pixel, colonne {cols.min()}-{cols.max()} ({len(cols)}), lato +")
    for npz in (8, 16, 32):
        gruppi = np.array_split(cols, npz)
        print(f"\n== {npz} pezzi lungo lo spigolo (colonne). Per pezzo: colonne, pixel, fascia prevalente, quota media (m), |V|/sigma a 1,953 Hz (um equivalenti, fondo um) | a 3,700 | 4,900 | 6,700 Hz (solo fondo) | vibrazione finta 70 um a 3,3 Hz")
        hv, h0 = [], []
        for g in gruppi:
            m = np.isin(cc, g); Sk = S[:, m]; fascia = int(np.bincount(rk[m]).argmax()) - 4
            q = float(enu[m][:, 2].mean()) if enu is not None else float("nan")
            a = riga(Sk, 1.9532); b = [riga(Sk, x)[0] for x in (3.7, 4.9, 6.7)]
            c = riga(Sk, 3.3, SRk=SR[:, m], phi=70.0 / UM * np.sin(2 * np.pi * 3.3 * ts))
            hv.append(a[0]); h0 += b
            print(f"   {g.min():4d}-{g.max():4d}  {int(m.sum()):6d}  N{fascia}  {q:6.1f}   {a[0]:5.2f} a {a[1]:.3f} Hz ({a[2]:6.1f}, {a[3]:5.1f}) | " + " ".join(f"{x:5.2f}" for x in b) + f" | {c[0]:5.2f}", flush=True)
        print(f"   massimo dei pezzi a 1,953 Hz: {max(hv):.2f}; massimo sul solo fondo ({len(h0)} valori): {max(h0):.2f}, mediana {np.median(h0):.2f}")
