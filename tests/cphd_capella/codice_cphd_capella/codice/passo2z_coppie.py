"""Passo 2z (b): le 26 coppie striscia/lato del terreno sono indipendenti? Solo TERRENO (finestra piao), senza bersaglio.

Mai la piramide: finestra e guardia di passo2w_diretto.py. Non legge campioni del grezzo: usa la serie vera su disco.
Fatto DOPO aver visto ritrovato_2z.log (il massimo del fondo nelle bande di controllo, 2,661 sigma, e' piu' basso di
quello di 26 spettri gaussiani nel 99,7% dei casi). Ipotesi mia: V_k(+f) della striscia k e V_j(-f) della striscia j
sono lo stesso prodotto di coppie di punti quando lo scarto in righe di f vale 90 (j - k), quindi non sono 26 spettri.
Stampa la correlazione fra V_k(+f) e il coniugato di V_j(-f) per j - k = 0..4, banda per banda, e lo scarto in righe.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *
from slcgeo import *
from passo2w_diretto import NOME, HR, HC, VIETATI
from passo2x_regione import F_SERIE
from passo2v_serie import CONTROLLO

assert NOME not in VIETATI
LS, NSTR = 90, 13
if __name__ == "__main__":
    T = Tassello(NOME, "tile_1004"); tm = float(T.t.mean()); NC = 2 * HC
    S = np.load(F_SERIE("vera"), mmap_mode="r")
    tb = np.load(f"{DERIVATI}/serie_piao_tb.npy"); ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean())
    df = 1.0 / (nb * dtb)
    dfa = float(np.abs(np.gradient(T.f_az, T.t)).mean())
    kk = np.arange(int(np.ceil(1.9 / df)), int(8.0 / df) + 1); fp = kk * df          # passo naturale: valori indipendenti
    Ep = np.exp(-2j * np.pi * np.outer(fp, ts)); Em = np.conj(Ep)
    Vp, Vm = [], []
    for k in range(NSTR):
        Sk = np.asarray(S[:, k * LS * NC:(k + 1) * LS * NC]); Ik = Sk.sum(axis=0)
        v = (Sk @ np.conj(Ik)) / float((np.abs(Ik) ** 2).sum())
        Vp.append(Ep @ v); Vm.append(Em @ v)
    Vp, Vm = np.array(Vp), np.array(Vm)
    print(f"== coppie: {NSTR} strisce di {LS} righe, passo naturale {df:.5f} Hz, {1 / dfa:.2f} righe per Hz (scarto = f / {dfa:.5f})")
    bande = (("2,06-2,60", 2.06, 2.60),) + tuple((f"{a}-{b}", a, b) for a, b in CONTROLLO)
    print("   banda        scarto in righe   correlazione |rho| fra V_k(+f) e conj V_j(-f), j - k = 0, 1, 2, 3, 4     (fra V_k(+f) e V_k+1(+f))")
    for et, a, b in bande:
        m = (fp >= a) & (fp <= b); riga = []
        for d in range(5):
            x = np.concatenate([Vp[k][m] for k in range(NSTR - d)]); y = np.concatenate([np.conj(Vm[k + d][m]) for k in range(NSTR - d)])
            riga.append(abs(np.vdot(x, y)) / np.sqrt(np.vdot(x, x).real * np.vdot(y, y).real))
        x = np.concatenate([Vp[k][m] for k in range(NSTR - 1)]); y = np.concatenate([Vp[k + 1][m] for k in range(NSTR - 1)])
        stesso = abs(np.vdot(x, y)) / np.sqrt(np.vdot(x, x).real * np.vdot(y, y).real)
        print(f"   {et:10s}   {a / dfa:5.0f}-{b / dfa:<5.0f}      " + "  ".join(f"{r:5.3f}" for r in riga) + f"        {stesso:5.3f}   ({int(m.sum())} passi per striscia)")
    # a fette di 0,3 Hz, lo scarto j - k che correla di piu'
    print("\n   f centrale   scarto righe   |rho| per j - k = 1, 2, 3")
    for f0 in np.arange(2.2, 7.9, 0.4):
        m = (fp >= f0 - 0.15) & (fp <= f0 + 0.15); riga = []
        for d in (1, 2, 3):
            x = np.concatenate([Vp[k][m] for k in range(NSTR - d)]); y = np.concatenate([np.conj(Vm[k + d][m]) for k in range(NSTR - d)])
            riga.append(abs(np.vdot(x, y)) / np.sqrt(np.vdot(x, x).real * np.vdot(y, y).real))
        print(f"      {f0:4.1f}        {f0 / dfa:5.0f}        " + "  ".join(f"{r:5.3f}" for r in riga))
    # gaussiano: massimo su insiemi di 13 e di 26 spettri, stessa statistica di passo2z_ritrovato
    print(f"\n   rumore atteso di |rho| fra serie indipendenti: circa {1 / np.sqrt(12 * 26):.3f} (banda stretta), {1 / np.sqrt(12 * 59):.3f} (bande larghe)")
