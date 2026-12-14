"""Passo 2z, insiemi: quanto spesso un fondo gaussiano bianco da' un k99 basso come quello misurato sul terreno,
se gli spettri indipendenti sono 26 (come contava il paragrafo 16) oppure 13 (legame totale a coppie, coppie_2z.log).

Solo simulazione. Legge soltanto i tempi dei blocchi (serie_piao_tb.npy): nessun campione del segnale, nessun punto
della piramide. Stessa griglia, stesse bande e stesso sigma di passo2z_ritrovato.py.
Aggiunta fatta dopo aver visto il risultato: non e' un criterio fissato prima.
Uso: passo2z_insiemi.py [spettri simulati, default 16000] [k99 misurato, default 2.650] [massimo misurato, default 2.661]
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from bp import *
from slcgeo import *
from passo2v_serie import CONTROLLO

PRIMARIA = (2.06, 2.60)

if __name__ == "__main__":
    NSIM = int(sys.argv[1]) if len(sys.argv) > 1 else 16000
    K99 = float(sys.argv[2]) if len(sys.argv) > 2 else 2.650
    MAX = float(sys.argv[3]) if len(sys.argv) > 3 else 2.661
    t0 = time.time()
    tb = np.load(f"{DERIVATI}/serie_piao_tb.npy"); nb = len(tb); ts = tb - tb.mean()
    dtb = float(np.diff(tb).mean()); df = 1.0 / (nb * dtb); passo = df / 4
    fp = np.arange(int(np.ceil(1.90 / passo)), int(8.0 / passo) + 1) * passo
    E = {+1: np.exp(-2j * np.pi * np.outer(fp, ts)), -1: np.exp(+2j * np.pi * np.outer(fp, ts))}
    in_b = lambda b: (fp >= b[0] - 1e-9) & (fp <= b[1] + 1e-9)
    ctrl = np.zeros(len(fp), bool)
    for c in CONTROLLO:
        ctrl |= in_b(c)
    prim = in_b(PRIMARIA); nw = int(prim.sum())
    print(f"== insiemi: {nb} blocchi, passo naturale {df:.5f} Hz, griglia {passo:.5f} Hz, banda primaria {nw} punti, controllo {int(ctrl.sum())} punti", flush=True)

    rng = np.random.default_rng(20261111)
    gm, gi = [], []
    for _ in range(NSIM // 400):
        v = (rng.standard_normal((nb, 200)) + 1j * rng.standard_normal((nb, 200))) / np.sqrt(2)
        for s in (+1, -1):
            A = np.abs(E[s] @ v)
            for j in range(200):
                sg = float(np.sqrt(np.mean(A[ctrl, j] ** 2)))
                m = np.concatenate([sliding_window_view(A[in_b(c), j], nw).max(axis=1) for c in CONTROLLO]) / sg
                gm.append(m); gi.append(A[prim, j].max() / sg)
    gi = np.array(gi); tutti = np.concatenate(gm)
    print(f"spettri simulati {len(gm)}; finestre scorrevoli: mediana {np.percentile(tutti, 50):.3f}, 95% {np.percentile(tutti, 95):.3f}, 99% {np.percentile(tutti, 99):.3f}; "
          f"massimo nella banda primaria: 99% {np.percentile(gi, 99):.3f}")
    print(f"   valori misurati sul terreno: k99 = {K99:.3f}, massimo = {MAX:.3f}")
    print("   spettri per insieme   insiemi   k99: 5%  mediana  95%    insiemi con k99 <= misurato   con massimo <= misurato   falsi allarmi in banda sopra il proprio k99: media")
    for n in (26, 20, 14, 13):
        ns = len(gm) // n
        k = np.array([np.percentile(np.concatenate(gm[i * n:(i + 1) * n]), 99) for i in range(ns)])
        mx = np.array([np.concatenate(gm[i * n:(i + 1) * n]).max() for i in range(ns)])
        fa = np.array([(gi[i * n:(i + 1) * n] > k[i]).sum() for i in range(ns)])
        e1 = 100 * np.sqrt(np.mean(k <= K99) * (1 - np.mean(k <= K99)) / ns); e2 = 100 * np.sqrt(np.mean(mx <= MAX) * (1 - np.mean(mx <= MAX)) / ns)
        print(f"          {n:2d}             {ns:5d}     {np.percentile(k, 5):.3f}  {np.median(k):.3f}  {np.percentile(k, 95):.3f}        {100 * np.mean(k <= K99):5.1f}% +- {e1:.1f}             "
              f"{100 * np.mean(mx <= MAX):5.1f}% +- {e2:.1f}              {fa.mean():.2f}")
    print(f"tempo totale {time.time() - t0:.0f} s")
