"""Passo 3b, ESPLORATIVO, dopo l'apertura del passo 3 (SIGILLO2): non decide niente.
Dove sta e com'e' fatta la riga vicino a 2,000 Hz vista sulle strisce di Cheope ovest. Serie in memoria, esce solo il registro."""
import sys, os, time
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
    sel = reg > 0; pts = p[sel]; rk = reg[sel]
    with Pool(24) as pool:
        S, tb, coda = zd.serie(pool, 24, pts)
    ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean()); df = 1 / (nb * dtb); passo = df / 8
    f = np.arange(int(1.70 / passo), int(8.0 / passo) + 1) * passo
    ctrl = np.zeros(len(f), bool)
    for c in CONTROLLO:
        ctrl |= (f >= c[0]) & (f <= c[1])
    w = finestra(nb); vic = (f >= 1.90) & (f <= 2.10); larga = (f >= 1.70) & (f <= 2.90)
    print(f"griglia {passo:.5f} Hz, passo naturale {df:.5f} Hz; ampiezza equivalente = 2 x |V| x {UM:.2f} um")
    print("regione  lato  sigma(um) | picco fra 1,90 e 2,10 Hz: Hz  |V|/sigma  um equiv.  fase(gradi) | a 2,0000 Hz: |V|/sigma fase | meta' 1 e 2 al picco: |V|/sigma | i 4 picchi piu' alti fra 1,7 e 2,9 Hz (Hz, |V|/sigma) | a 4,000 e 6,000 Hz")
    out = {}
    for nome, ks in zd.REGIONI:
        idx = np.flatnonzero(np.isin(rk, ks)); Sk = S[:, idx]; Ik = Sk.sum(axis=0)
        v = (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())
        for s in (+1, -1):
            V = np.exp(-2j * np.pi * s * np.outer(f, ts)) @ (w * v); A = np.abs(V); sg = float(np.sqrt(np.mean(A[ctrl] ** 2)))
            i = np.flatnonzero(vic)[np.argmax(A[vic])]; i2 = int(np.argmin(np.abs(f - 2.0)))
            h = []
            for a, b in ((0, nb // 2), (nb // 2, nb)):
                t2 = ts[a:b]; Vh = np.exp(-2j * np.pi * s * np.outer(f, t2)) @ (finestra(b - a) * v[a:b]); h.append(abs(Vh[i]) / np.sqrt(np.mean(np.abs(Vh[ctrl]) ** 2)))
            loc = [j for j in np.flatnonzero(larga)[1:-1] if A[j] >= A[j - 1] and A[j] >= A[j + 1]]; loc = sorted(loc, key=lambda j: -A[j])[:4]
            r46 = [A[int(np.argmin(np.abs(f - x)))] / sg for x in (4.0, 6.0)]
            out[(nome, s)] = V[i]
            print(f"{nome:8s} {zd.SEGNO[s]}{'*' if s == zd.LATO(nome) else ' '}  {2 * sg * UM:7.1f}  | {f[i]:.4f}  {A[i] / sg:5.2f}  {2 * A[i] * UM:6.1f}  {np.degrees(np.angle(V[i])):7.1f} | {A[i2] / sg:5.2f} {np.degrees(np.angle(V[i2])):7.1f} | {h[0]:5.2f} {h[1]:5.2f} | "
                  + "  ".join(f"{f[j]:.3f} {A[j] / sg:.2f}" for j in loc) + f" | {r46[0]:.2f} {r46[1]:.2f}", flush=True)
