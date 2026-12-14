"""Passo 2z: quante volte su 20 si ritrova la sinusoide. Solo sul TERRENO (finestra piao), criterio del paragrafo 16
di PASSO2_CATENA.md, scritto prima di questo script.

Mai la piramide: finestra, tassello e guardia sono quelli di passo2w_diretto.py e passo2x_regione.py.
Non legge campioni del grezzo: usa le serie a blocchi gia' su disco (passo2x_regione.py prepara).

1. 13 strisce di 90 righe (0-89, ..., 1.080-1.169), pesi uniformi. Spettro V(f) della storia comune su una griglia
   4 volte piu' fitta di 1/T, sui due lati. sigma = valore efficace di |V| nelle tre bande di controllo.
2. k99 = 99o percentile del massimo di |V|/sigma su finestre larghe quanto la banda primaria (2,06-2,60 Hz) fatte
   scorrere nelle bande di controllo, senza bersaglio, 13 strisce e 2 lati insieme. Accanto, lo stesso numero per un
   fondo gaussiano bianco simulato con gli stessi tempi e la stessa griglia.
3. Falsi allarmi: quante delle 26 coppie striscia/lato superano k99 nella banda primaria, senza bersaglio.
4. Bersaglio: in moto tutta la finestra (A+B+C), messo sui blocchi. Strisce di bordo: righe 0-89 (lato libero -f0) e
   1.110-1.199 (lato libero +f0). 20 fasi da 0 a 342 gradi. Ritrovato = massimo in banda sopra k99 e a non piu' di
   un passo naturale da f0. sigma si calcola sullo spettro col bersaglio dentro, come si fara' sul dato vero.
   2,0 Hz (frequenza esclusa dal protocollo) a parte, sulla finestra 1,94-2,06, con lo stesso k99.
Uso: passo2z_ritrovato.py [simulazioni gaussiane, default 4000]
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from bp import *
from slcgeo import *
from passo2w_diretto import NOME, HR, HC, VIETATI
from passo2x_regione import F_SERIE, griglia
from passo2v_serie import CONTROLLO, UM

assert NOME not in VIETATI
LS, NSTR = 90, 13
PRIMARIA = (2.06, 2.60); ESCLUSA = (1.94, 2.06)
AMPIEZZE = (1000.0, 300.0, 250.0, 200.0, 150.0, 100.0, 30.0, 10.0, 3.0, 1.0, 0.3, 0.1, 0.03)
FASI = np.radians(np.arange(0, 360, 18))
FREQ_B = (2.3, 2.6, 2.0)

if __name__ == "__main__":
    NSIM = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    T = Tassello(NOME, "tile_1004"); tm = float(T.t.mean())
    _, riga = griglia(); NR, NC = 2 * HR, 2 * HC
    assert np.array_equal(riga, np.repeat(np.arange(NR), NC)), "i punti non sono in ordine di riga"
    t0 = time.time()
    S = np.load(F_SERIE("vera")); SR = np.load(F_SERIE("A"))
    for x in "BC":
        SR += np.load(F_SERIE(x))
    tb = np.load(f"{DERIVATI}/serie_piao_tb.npy"); ts = tb - tm; nb = len(tb); dtb = float(tb[1] - tb[0])
    dtb = float(np.diff(tb).mean()); irr = float(np.abs(np.diff(tb) / dtb - 1).max())
    assert irr < 1e-4, "blocchi non equispaziati"          # misurato 1,3e-5 (0,2 microsecondi su 16 ms): lo spettro usa i tempi veri
    df = 1.0 / (nb * dtb); passo = df / 4
    fp = np.arange(int(np.ceil(1.90 / passo)), int(8.0 / passo) + 1) * passo
    E = {+1: np.exp(-2j * np.pi * np.outer(fp, ts)), -1: np.exp(+2j * np.pi * np.outer(fp, ts))}
    in_b = lambda b: (fp >= b[0] - 1e-9) & (fp <= b[1] + 1e-9)
    ctrl = np.zeros(len(fp), bool)
    for c in CONTROLLO:
        ctrl |= in_b(c)
    prim = in_b(PRIMARIA); escl = in_b(ESCLUSA); nw = int(prim.sum())
    print(f"== ritrovato: serie caricate in {time.time() - t0:.0f} s; {nb} blocchi da {dtb * 1e3:.3f} ms (irregolarita' massima {irr:.1e}), T = {nb * dtb:.3f} s, passo naturale {df:.5f} Hz, "
          f"griglia {passo:.5f} Hz; banda primaria {PRIMARIA[0]}-{PRIMARIA[1]} = {nw} punti di griglia ({(nw - 1) * passo:.3f} Hz), "
          f"controllo {int(ctrl.sum())} punti", flush=True)
    sigma = lambda A: float(np.sqrt(np.mean(A[ctrl] ** 2)))

    def scorre(A, s):
        """massimi di A / s sulle finestre di nw punti dentro le bande di controllo."""
        out = []
        for c in CONTROLLO:
            x = A[in_b(c)]
            out.append(sliding_window_view(x, nw).max(axis=1) / s)
        return np.concatenate(out)

    def spettri(v):
        return {s: np.abs(E[s] @ v) for s in (+1, -1)}

    fetta = lambda r0: slice(r0 * NC, (r0 + LS) * NC)
    # 1-3: fondo senza bersaglio
    mass, inband, righe = [], [], []
    print("\n-- senza bersaglio: 13 strisce, 2 lati.  striscia  lato  sigma      massimo in banda / sigma   a Hz     massimo nel controllo / sigma")
    for k in range(NSTR):
        Sk = S[:, fetta(k * LS)]; Ik = Sk.sum(axis=0)
        v0 = (Sk @ np.conj(Ik)) / float((np.abs(Ik) ** 2).sum())
        A = spettri(v0)
        for s in (+1, -1):
            sg = sigma(A[s]); m = scorre(A[s], sg); mass.append(m)
            ib = float(A[s][prim].max() / sg); inband.append(ib)
            print(f"   {k * LS:5d}-{k * LS + LS - 1:<5d}   {'+' if s > 0 else '-'}   {sg:.3e}        {ib:5.2f}            {fp[prim][A[s][prim].argmax()]:.3f}        {m.max():5.2f}")
    mass = np.concatenate(mass); inband = np.array(inband)
    k99 = float(np.percentile(mass, 99)); k95 = float(np.percentile(mass, 95)); k50 = float(np.percentile(mass, 50))
    nind = sum((c[1] - c[0]) / ((nw - 1) * passo) for c in CONTROLLO) * 2 * NSTR
    print(f"\nfinestre scorrevoli: {len(mass)} (indipendenti circa {nind:.0f}); massimo/sigma: mediana {k50:.3f}, 95% {k95:.3f}, 99% k99 = {k99:.3f}, massimo {mass.max():.3f}")
    rng = np.random.default_rng(20261110)
    gm, gi = [], []
    for _ in range(NSIM // 200):
        v = (rng.standard_normal((nb, 200)) + 1j * rng.standard_normal((nb, 200))) / np.sqrt(2)
        for s in (+1, -1):
            A = np.abs(E[s] @ v)
            for j in range(200):
                sg = sigma(A[:, j]); gm.append(scorre(A[:, j], sg)); gi.append(A[prim, j].max() / sg)
    ns = len(gm) // 26                               # insiemi di 26 spettri gaussiani, come le 26 coppie vere
    k99s = np.array([np.percentile(np.concatenate(gm[i * 26:(i + 1) * 26]), 99) for i in range(ns)])
    maxs = np.array([np.concatenate(gm[i * 26:(i + 1) * 26]).max() for i in range(ns)])
    gm = np.concatenate(gm); gi = np.array(gi)
    kg = float(np.percentile(gm, 99)); kgb = float(np.percentile(gi, 99))
    print(f"fondo gaussiano bianco simulato ({len(gi)} spettri): finestre scorrevoli mediana {np.percentile(gm, 50):.3f}, 95% {np.percentile(gm, 95):.3f}, 99% {kg:.3f}; "
          f"massimo nella banda primaria: 99% {np.percentile(gi, 99):.3f}")
    print(f"   il k99 preso da 26 spettri gaussiani ({ns} insiemi): 5% {np.percentile(k99s, 5):.3f}, mediana {np.median(k99s):.3f}, 95% {np.percentile(k99s, 95):.3f}; "
          f"insiemi con k99 <= {k99:.3f}: {100 * np.mean(k99s <= k99):.1f}%; con massimo <= {mass.max():.3f}: {100 * np.mean(maxs <= mass.max()):.1f}%")
    print(f"   (aggiunta dopo il primo lancio) seconda soglia kG = {kgb:.3f}: 99% del massimo nella banda primaria su fondo gaussiano")
    print(f"falsi allarmi nella banda primaria senza bersaglio: {int((inband > k99).sum())} coppie su {len(inband)} sopra k99 (attese {0.01 * len(inband):.2f}); "
          f"sopra il k99 gaussiano: {int((inband > kg).sum())}; mediana del massimo in banda {np.median(inband):.3f}, massimo {inband.max():.3f}", flush=True)

    # 4: bersaglio
    c64 = lambda x: np.asarray(x, np.complex64)
    for nome_s, r0, lato in (("prime 90 righe (0-89)", 0, -1), (f"ultime 90 righe ({NR - LS}-{NR - 1})", NR - LS, +1)):
        Sk = np.ascontiguousarray(S[:, fetta(r0)]); SRk = np.ascontiguousarray(SR[:, fetta(r0)])
        Ik = Sk.sum(axis=0); IRk = SRk.sum(axis=0)
        v0 = (Sk @ np.conj(Ik)) / float((np.abs(Ik) ** 2).sum()); A0 = np.abs(E[lato] @ v0); s0 = sigma(A0)
        a = complex((np.conj(Ik) * IRk).sum()) / float((np.abs(Ik) ** 2).sum())
        print(f"\n-- bersaglio, striscia {nome_s}, lato libero {'+' if lato > 0 else '-'}f0: a = {a.real:.4f}{a.imag:+.4f}i, sigma senza bersaglio {s0:.3e} "
              f"({2 * s0 * UM:.1f} um a risposta 1); massimo in banda senza bersaglio {A0[prim].max() / s0:.2f} sigma a {fp[prim][A0[prim].argmax()]:.3f} Hz", flush=True)
        for f0 in FREQ_B:
            fin = escl if f0 < 2.06 else prim
            n0 = abs(complex(np.exp(-2j * np.pi * lato * f0 * ts) @ v0)) / s0
            print(f"   f0 = {f0} Hz (finestra {fp[fin][0]:.3f}-{fp[fin][-1]:.3f}; fondo a f0 senza bersaglio {n0:.2f} sigma)")
            print("      um     ritrovato   sopra k99   entro un passo   massimo/sigma: minimo  mediana  massimo    sigma medio   ritrovato con kG")
            for amp in AMPIEZZE:
                beta = amp / UM; st, vic = [], []
                for psi in FASI:
                    m = c64(np.exp(1j * beta * np.sin(2 * np.pi * f0 * ts + psi))); dm = m - 1
                    I1 = Ik + dm @ SRk
                    w = np.conj(I1); N1 = float((np.abs(I1) ** 2).sum())
                    v1 = (Sk @ w + dm * (SRk @ w)) / N1
                    A = np.abs(E[lato] @ v1); sg = sigma(A)
                    i = int(A[fin].argmax()); st.append((A[fin][i] / sg, sg)); vic.append(abs(fp[fin][i] - f0) <= df + 1e-9)
                st = np.array(st); vic = np.array(vic); su = st[:, 0] > k99
                print(f"   {amp:7.2f}     {int((su & vic).sum()):2d}/20       {int(su.sum()):2d}/20        {int(vic.sum()):2d}/20              "
                      f"{st[:, 0].min():6.2f}  {np.median(st[:, 0]):6.2f}  {st[:, 0].max():6.2f}    {st[:, 1].mean():.3e}       {int(((st[:, 0] > kgb) & vic).sum()):2d}/20", flush=True)
    print(f"\ntempo totale {time.time() - t0:.0f} s")
