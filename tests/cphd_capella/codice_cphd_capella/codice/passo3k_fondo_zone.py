"""Passo 3k, ESPLORATIVO: per i 32 pezzi della striscia nord, il massimo di |V|/sigma(controllo) a fette fra 1,0 e 2,6 Hz."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from bp import *
from passo2v_serie import CONTROLLO
from cieco import finestra
import passo2zd_cheope as zd

if __name__ == "__main__":
    mm = np.load(f"{DERIVATI}/maschere_cheope_ovest.npz"); reg = mm["reg"]
    p, x0, ok, meta = zd.griglia_ovest_larga(0.0); T = Tassello(zd.TILE, "tile_1004"); tm = float(T.t.mean())
    sel = reg >= 5; pts = p[sel]; rr, cc = np.nonzero(sel)
    with Pool(24) as pool:
        S, tb, _ = zd.serie(pool, 24, pts)
    ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean()); df = 1 / (nb * dtb); w = finestra(nb)
    f = np.arange(1.0, 2.6, df / 8); fc = np.concatenate([np.arange(c[0], c[1], df / 2) for c in CONTROLLO])
    E = np.exp(-2j * np.pi * np.outer(f, ts)) * w[None]; Ec = np.exp(-2j * np.pi * np.outer(fc, ts)) * w[None]
    orli = np.arange(1.0, 2.6, 0.1); cols = np.unique(cc); M = []
    print("pezzo (colonne)  " + " ".join(f"{a:5.1f}" for a in orli))
    for g in np.array_split(cols, 32):
        m = np.isin(cc, g); Sk = S[:, m]; Ik = Sk.sum(axis=0); v = (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())
        r = np.abs(E @ v) / np.sqrt(np.mean(np.abs(Ec @ v) ** 2)); x = [float(r[(f >= a) & (f < a + 0.1)].max()) for a in orli]; M.append(x)
        print(f"   {g.min():4d}-{g.max():4d}     " + " ".join(f"{y:5.2f}" for y in x), flush=True)
    M = np.array(M)
    print("massimo dei 32 pezzi " + " ".join(f"{y:5.2f}" for y in M.max(axis=0)))
    print("mediana              " + " ".join(f"{y:5.2f}" for y in np.median(M, axis=0)))
    print("pezzi sopra 4,5      " + " ".join(f"{int((M[:, k] > 4.5).sum()):5d}" for k in range(M.shape[1])))
    a = M[:, 5:9]; print(f"fette 1,5-1,9 Hz, 128 valori: sopra 4,5: {int((a > 4.5).sum())}; sopra 4: {int((a > 4).sum())}; massimo {a.max():.2f}; mediana {np.median(a):.2f}")
    b = M[:, 10:16]; print(f"fette 2,0-2,6 Hz, 192 valori: sopra 4,5: {int((b > 4.5).sum())}; sopra 4: {int((b > 4).sum())}; massimo {b.max():.2f}; mediana {np.median(b):.2f}")
