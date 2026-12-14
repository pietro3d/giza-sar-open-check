"""Passo 2z, componente statica: quanto della parte ferma dello stimatore finisce nello spettro per il taglio netto ai
due capi della ripresa (nessuna media tolta, nessuna finestra negli script 2v-2z).

Solo sul TERRENO (finestra piao). Mai la piramide: finestra, tassello e guardia sono quelli di passo2w_diretto.py.
Non legge campioni del grezzo: usa la serie a blocchi vera gia' su disco (passo2x_regione.py prepara).
Controllo aggiunto DOPO aver visto stretta_2z.log (2 coppie su 26 sopra pG in banda senza bersaglio): non e' un
criterio fissato prima. Previsione in statica_2z_previsione.txt.

Varianti dello stimatore v0(t) prima dello spettro: nessuna; media tolta; polinomio complesso di grado 3 o 5 tolto;
finestra di Hann. Per ognuna, sulle 13 strisce per 2 lati: sigma, M e P nella banda primaria, potenza sui multipli di
1/T e a meta' fra due multipli, proiezione sulla forma calcolata della perdita della parte ferma piatta.
Uso: passo2z_statica.py [spettri gaussiani per la finestra di Hann, default 4000]
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from numpy.polynomial import legendre
from bp import *
from slcgeo import *
from passo2w_diretto import NOME, HR, HC, VIETATI
from passo2x_regione import F_SERIE, griglia
from passo2v_serie import CONTROLLO

assert NOME not in VIETATI
LS, NSTR = 90, 13
PRIMARIA = (2.06, 2.60)
KG, PG = 2.952, 1.679          # 99% gaussiano in banda primaria, da stretta_2z.log (finestra rettangolare)

if __name__ == "__main__":
    NSIM = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    T = Tassello(NOME, "tile_1004"); tm = float(T.t.mean())
    _, riga = griglia(); NR, NC = 2 * HR, 2 * HC
    assert np.array_equal(riga, np.repeat(np.arange(NR), NC)), "i punti non sono in ordine di riga"
    t0 = time.time()
    S = np.load(F_SERIE("vera"))
    tb = np.load(f"{DERIVATI}/serie_piao_tb.npy"); ts = tb - tm; nb = len(tb)
    dtb = float(np.diff(tb).mean()); irr = float(np.abs(np.diff(tb) / dtb - 1).max())
    assert irr < 1e-4, "blocchi non equispaziati"
    df = 1.0 / (nb * dtb); passo = df / 4
    kk = np.arange(int(np.ceil(1.90 / passo)), int(8.0 / passo) + 1); fp = kk * passo
    E = {+1: np.exp(-2j * np.pi * np.outer(fp, ts)), -1: np.exp(+2j * np.pi * np.outer(fp, ts))}
    in_b = lambda b: (fp >= b[0] - 1e-9) & (fp <= b[1] + 1e-9)
    ctrl = np.zeros(len(fp), bool)
    for c in CONTROLLO:
        ctrl |= in_b(c)
    prim = in_b(PRIMARIA)
    nat = kk % 4 == 0; mez = kk % 4 == 2
    print(f"== componente statica: serie caricata in {time.time() - t0:.0f} s; {nb} blocchi, T = {nb * dtb:.3f} s, passo naturale {df:.5f} Hz; "
          f"banda primaria {int(prim.sum())} punti ({int((prim & nat).sum())} sui multipli di 1/T, {int((prim & mez).sum())} a meta'), controllo {int(ctrl.sum())}", flush=True)

    fetta = lambda r0: slice(r0 * NC, (r0 + LS) * NC)
    V0 = []
    for k in range(NSTR):
        Sk = S[:, fetta(k * LS)]; Ik = Sk.sum(axis=0)
        V0.append((Sk @ np.conj(Ik)) / float((np.abs(Ik) ** 2).sum()))
    V0 = np.array(V0, np.complex128)                                  # 13 x nb
    del S
    som = V0.sum(axis=1)
    print(f"somma di v0 sui blocchi, 13 strisce: parte reale fra {som.real.min():.6f} e {som.real.max():.6f}, parte immaginaria massima {np.abs(som.imag).max():.2e}")
    rum = np.sqrt(np.mean(np.abs(V0 - V0.mean(axis=1, keepdims=True)) ** 2))
    print(f"per blocco: parte ferma 1/nb = {1 / nb:.3e}, scarto efficace attorno alla media {rum:.3e} ({rum * nb:.2f} volte la parte ferma)")

    # andamento nel tempo della parte ferma: 8 tratti
    seg = np.array_split(np.arange(nb), 8)
    print("\n-- parte ferma lungo la ripresa: media di v0 per tratto, per nb (1 = piatta). ampiezza / fase in gradi")
    print("   tratto (s dal centro)      " + "   ".join(f"{ts[s].mean():+6.1f}" for s in seg))
    for nome, v in (("media delle 13 strisce", V0.mean(axis=0)), ("striscia 0-89", V0[0]), ("striscia 540-629", V0[6]), ("striscia 1080-1169", V0[12])):
        m = np.array([v[s].mean() * nb for s in seg])
        print(f"   {nome:24s} amp  " + "   ".join(f"{abs(x):6.3f}" for x in m))
        print(f"   {'':24s} fase " + "   ".join(f"{np.degrees(np.angle(x)):+6.1f}" for x in m))
    vm = V0.mean(axis=0)
    for n in (32, 64, 128):
        a, b = vm[:n].mean() * nb, vm[-n:].mean() * nb
        print(f"   capi della ripresa, media delle 13 strisce, primi e ultimi {n} blocchi: {abs(a):.3f} a {np.degrees(np.angle(a)):+.1f} gradi, {abs(b):.3f} a {np.degrees(np.angle(b)):+.1f} gradi")

    # forma calcolata della perdita per una parte ferma piatta
    perd = {s: E[s] @ (np.ones(nb) / nb) for s in (+1, -1)}
    print(f"\nperdita calcolata della parte ferma piatta: |l| a 2,06 / 2,3 / 2,6 Hz sui massimi dei lobi circa {1 / (np.pi * 2.06 * nb * dtb):.5f} / {1 / (np.pi * 2.3 * nb * dtb):.5f} / {1 / (np.pi * 2.6 * nb * dtb):.5f}; "
          f"efficace in banda {np.sqrt(np.mean(np.abs(perd[1][prim]) ** 2)):.5f}, nel controllo {np.sqrt(np.mean(np.abs(perd[1][ctrl]) ** 2)):.5f}; sui multipli di 1/T in banda al massimo {np.abs(perd[1][prim & nat]).max():.1e}")

    x = (ts - ts.mean()) / (ts.max() - ts.min()) * 2
    hann = 0.5 - 0.5 * np.cos(2 * np.pi * (np.arange(nb) + 0.5) / nb); hann /= np.sqrt(np.mean(hann ** 2))

    def pol(v, g):
        A = legendre.legvander(x, g).astype(np.complex128)
        c, *_ = np.linalg.lstsq(A, v, rcond=None)
        return v - A @ c

    VAR = (("nessuna", lambda v: v), ("media tolta", lambda v: v - v.mean()), ("polinomio grado 3", lambda v: pol(v, 3)),
           ("polinomio grado 5", lambda v: pol(v, 5)), ("finestra di Hann", lambda v: v * hann), ("media tolta + Hann", lambda v: (v - v.mean()) * hann))

    # riferimento gaussiano per la finestra di Hann
    rng = np.random.default_rng(20261113); gM, gP = [], []
    for _ in range(NSIM // 400):
        g = (rng.standard_normal((nb, 200)) + 1j * rng.standard_normal((nb, 200))) / np.sqrt(2) * hann[:, None]
        for s in (+1, -1):
            A = np.abs(E[s] @ g); s2 = np.mean(A[ctrl] ** 2, axis=0)
            gM.append(A[prim].max(axis=0) / np.sqrt(s2)); gP.append(np.mean(A[prim] ** 2, axis=0) / s2)
    gM = np.concatenate(gM); gP = np.concatenate(gP)
    KGH, PGH = float(np.percentile(gM, 99)), float(np.percentile(gP, 99))
    print(f"\nfondo gaussiano con la finestra di Hann ({len(gM)} spettri), banda primaria: M mediana {np.median(gM):.3f}, 99% {KGH:.3f}; P mediana {np.median(gP):.3f}, 95% {np.percentile(gP, 95):.3f}, 99% {PGH:.3f}"
          f"   (rettangolare, da stretta_2z.log: kG {KG}, pG {PG})")

    tab = {}
    print("\n-- 13 strisce per 2 lati, senza bersaglio, per variante")
    print("   variante              sigma medio   P: media  mediana  massimo  sopra 99% gauss   media dei 14 indip. +- errore    M: media  massimo  sopra 99%    "
          "in banda: su 1/T   a meta'   differenza     controllo: su 1/T  a meta'    proiezione sulla perdita: reale +- errore, immaginaria")
    for nome, f in VAR:
        kg, pg = (KGH, PGH) if "Hann" in nome else (KG, PG)
        r = []
        for k in range(NSTR):
            v = f(V0[k])
            for s in (+1, -1):
                Vf = E[s] @ v; A = np.abs(Vf); s2 = float(np.mean(A[ctrl] ** 2))
                c = np.vdot(perd[s][prim], Vf[prim]) / float((np.abs(perd[s][prim]) ** 2).sum())
                r.append((np.sqrt(s2), np.mean(A[prim] ** 2) / s2, A[prim].max() / np.sqrt(s2), np.mean(A[prim & nat] ** 2) / s2, np.mean(A[prim & mez] ** 2) / s2,
                          np.mean(A[ctrl & nat] ** 2) / s2, np.mean(A[ctrl & mez] ** 2) / s2, c.real, c.imag))
        r = np.array(r); tab[nome] = r
        P = r[:, 1]; Pp, Pm = P[0::2], P[1::2]
        ind = np.array([(Pp[k] + Pm[k + 1]) / 2 for k in range(NSTR - 1)] + [Pm[0], Pp[NSTR - 1]])
        d = r[:, 4] - r[:, 3]
        print(f"   {nome:20s}  {r[:, 0].mean():.3e}     {P.mean():.3f}    {np.median(P):.3f}    {P.max():.3f}      {int((P > pg).sum()):2d}/26            {ind.mean():.3f} +- {ind.std(ddof=1) / np.sqrt(len(ind)):.3f}             "
              f"{r[:, 2].mean():.3f}    {r[:, 2].max():.3f}    {int((r[:, 2] > kg).sum()):2d}/26          {r[:, 3].mean():.3f}     {r[:, 4].mean():.3f}    {d.mean():+.3f} +- {d.std(ddof=1) / np.sqrt(14):.3f}        "
              f"{r[:, 5].mean():.3f}     {r[:, 6].mean():.3f}       {r[:, 7].mean():+.3f} +- {r[:, 7].std(ddof=1) / np.sqrt(14):.3f}, {r[:, 8].mean():+.3f}", flush=True)

    print("\n-- P in banda per coppia striscia/lato:   striscia  lato   nessuna   media tolta   polinomio 5   Hann (99% proprio)   proiezione reale (nessuna)")
    for i in range(2 * NSTR):
        k, s = i // 2, "+-"[i % 2]
        print(f"   {k * LS:5d}-{k * LS + LS - 1:<5d}   {s}     {tab['nessuna'][i, 1]:.3f}      {tab['media tolta'][i, 1]:.3f}         {tab['polinomio grado 5'][i, 1]:.3f}         {tab['finestra di Hann'][i, 1]:.3f}"
              f"                {tab['nessuna'][i, 7]:+.2f}")
    print(f"\ntempo totale {time.time() - t0:.0f} s")
