"""Passo 3i, ESPLORATIVO: forma del fondo fra 0,5 e 3,5 Hz sulle strisce di Cheope ovest. Lettura in PASSO3_RISULTATI.md."""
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
    sel = reg > 0; pts = p[sel]; rk = reg[sel]
    with Pool(24) as pool:
        S, tb, _ = zd.serie(pool, 24, pts)
    ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean()); df = 1 / (nb * dtb); w = finestra(nb)
    f = np.arange(int(0.5 / (df / 4)), int(3.5 / (df / 4)) + 1) * (df / 4)
    fc = np.concatenate([np.arange(c[0], c[1], df / 2) for c in CONTROLLO]); orli = np.arange(0.5, 3.51, 0.1)
    print("efficace (massimo) di |V|/sigma(controllo) per fetta di 0,1 Hz; ogni fetta ha circa 3 punti indipendenti")
    print("fetta da (Hz):      " + " ".join(f"{a:10.1f}" for a in orli[:-1]))
    for nome, ks in zd.REGIONI:
        idx = np.flatnonzero(np.isin(rk, ks)); Sk = S[:, idx]; Ik = Sk.sum(axis=0)
        v = (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())
        for s in (+1, -1):
            A = np.abs(np.exp(-2j * np.pi * s * np.outer(f, ts)) @ (w * v)); sg = np.sqrt(np.mean(np.abs(np.exp(-2j * np.pi * s * np.outer(fc, ts)) @ (w * v)) ** 2)); r = A / sg
            print(f"{nome:8s} {zd.SEGNO[s]}{'*' if s == zd.LATO(nome) else ' '}        " + " ".join(f"{np.sqrt(np.mean(r[(f >= a) & (f < a + 0.1)] ** 2)):4.2f} ({r[(f >= a) & (f < a + 0.1)].max():4.2f})" for a in orli[:-1]), flush=True)
