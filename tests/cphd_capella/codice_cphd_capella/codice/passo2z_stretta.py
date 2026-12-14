"""Passo 2z, banda stretta: quante volte su 20 si ritrova un rumore a banda stretta (Q 5, 10, 20). Solo sul TERRENO
(finestra piao), criterio del paragrafo 18 di PASSO2_CATENA.md, scritto prima di questo script.

Mai la piramide: finestra, tassello e guardia sono quelli di passo2w_diretto.py e passo2x_regione.py.
Non legge campioni del grezzo: usa le serie a blocchi gia' su disco (passo2x_regione.py prepara).

Bersaglio: tutta la finestra (A+B+C) in moto con lo stesso d(t), messo sui blocchi. d(t) = rumore bianco filtrato da
un oscillatore smorzato H(f) = 1/(f0^2 - f^2 + i f0 f/Q), valore efficace sulla ripresa = ampiezza / radice di 2.
Statistiche sul lato libero delle due strisce di bordo (righe 0-89 lato -, 1.110-1.199 lato +):
   M = massimo di |V|/sigma nella banda primaria;  P = media di |V|^2 nella banda primaria / sigma^2.
Soglie: 99% su fondo gaussiano bianco simulato nella banda primaria (kG, pG); accanto quelle dalle finestre di
controllo del terreno (k99, p99). sigma dalle bande di controllo, col bersaglio dentro.
Uso: passo2z_stretta.py [spettri gaussiani, default 16000] [media]
Con `media` (aggiunto il 10/11 dopo statica_2z.log, paragrafo 20): la media sui blocchi viene tolta da v(t) prima
dello spettro, nel fondo gaussiano, nel fondo vero e nelle prove col bersaglio. Senza, lo script e' quello di prima.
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
PRIMARIA = (2.06, 2.60)
AMPIEZZE = (1000.0, 700.0, 500.0, 400.0, 300.0, 250.0, 200.0, 150.0, 100.0, 30.0, 10.0, 3.0, 1.0, 0.3, 0.1, 0.03)
FASI = np.radians(np.arange(0, 360, 18))
FREQ_B = (2.3, 2.6, 2.0)
QS = (20, 10, 5)
NREAL = 20

if __name__ == "__main__":
    NSIM = int(sys.argv[1]) if len(sys.argv) > 1 else 16000
    TOGLI = len(sys.argv) > 2 and sys.argv[2] == "media"
    assert len(sys.argv) <= 2 or TOGLI, "secondo argomento: media"
    fm = (lambda v: v - v.mean(axis=0)) if TOGLI else (lambda v: v)
    T = Tassello(NOME, "tile_1004"); tm = float(T.t.mean())
    _, riga = griglia(); NR, NC = 2 * HR, 2 * HC
    assert np.array_equal(riga, np.repeat(np.arange(NR), NC)), "i punti non sono in ordine di riga"
    t0 = time.time()
    S = np.load(F_SERIE("vera")); SR = np.load(F_SERIE("A"))
    for x in "BC":
        SR += np.load(F_SERIE(x))
    tb = np.load(f"{DERIVATI}/serie_piao_tb.npy"); ts = tb - tm; nb = len(tb)
    dtb = float(np.diff(tb).mean()); irr = float(np.abs(np.diff(tb) / dtb - 1).max())
    assert irr < 1e-4, "blocchi non equispaziati"
    df = 1.0 / (nb * dtb); passo = df / 4
    fp = np.arange(int(np.ceil(1.90 / passo)), int(8.0 / passo) + 1) * passo
    E = {+1: np.exp(-2j * np.pi * np.outer(fp, ts)), -1: np.exp(+2j * np.pi * np.outer(fp, ts))}
    in_b = lambda b: (fp >= b[0] - 1e-9) & (fp <= b[1] + 1e-9)
    ctrl = np.zeros(len(fp), bool)
    for c in CONTROLLO:
        ctrl |= in_b(c)
    prim = in_b(PRIMARIA); nw = int(prim.sum())
    print(f"== banda stretta{', MEDIA TOLTA' if TOGLI else ''}: serie caricate in {time.time() - t0:.0f} s; {nb} blocchi, T = {nb * dtb:.3f} s, passo naturale {df:.5f} Hz, griglia {passo:.5f} Hz; "
          f"banda primaria {nw} punti ({(nw - 1) * passo:.3f} Hz, {nb * dtb * (nw - 1) * passo:.1f} passi naturali), controllo {int(ctrl.sum())} punti", flush=True)

    def stat(A):
        """A = |V| sulla griglia. Restituisce sigma, M, P nella banda primaria."""
        s2 = float(np.mean(A[ctrl] ** 2))
        return np.sqrt(s2), float(A[prim].max() / np.sqrt(s2)), float(np.mean(A[prim] ** 2) / s2)

    def scorre(A):
        """M e P sulle finestre di nw punti dentro le bande di controllo."""
        s2 = float(np.mean(A[ctrl] ** 2)); m, p = [], []
        for c in CONTROLLO:
            x = A[in_b(c)]
            m.append(sliding_window_view(x, nw).max(axis=1) / np.sqrt(s2))
            p.append(sliding_window_view(x ** 2, nw).mean(axis=1) / s2)
        return np.concatenate(m), np.concatenate(p)

    fetta = lambda r0: slice(r0 * NC, (r0 + LS) * NC)
    pc = lambda x, q: float(np.percentile(x, q))

    # fondo gaussiano simulato
    rng = np.random.default_rng(20261112)
    gM, gP, gsm, gsp = [], [], [], []
    for _ in range(NSIM // 400):
        v = fm((rng.standard_normal((nb, 200)) + 1j * rng.standard_normal((nb, 200))) / np.sqrt(2))
        for s in (+1, -1):
            A = np.abs(E[s] @ v)
            for j in range(200):
                _, m, p = stat(A[:, j]); gM.append(m); gP.append(p)
                if j < 20:
                    a, b = scorre(A[:, j]); gsm.append(a); gsp.append(b)
    gM = np.array(gM); gP = np.array(gP); gsm = np.concatenate(gsm); gsp = np.concatenate(gsp)
    kG, pG = pc(gM, 99), pc(gP, 99)
    print(f"\nfondo gaussiano bianco simulato ({len(gM)} spettri), banda primaria: M mediana {pc(gM, 50):.3f}, 95% {pc(gM, 95):.3f}, 99% kG = {kG:.3f}; "
          f"P mediana {pc(gP, 50):.3f}, 95% {pc(gP, 95):.3f}, 99% pG = {pG:.3f}")
    print(f"   finestre di controllo gaussiane: M mediana {pc(gsm, 50):.3f}, 95% {pc(gsm, 95):.3f}, 99% {pc(gsm, 99):.3f}; P mediana {pc(gsp, 50):.3f}, 95% {pc(gsp, 95):.3f}, 99% {pc(gsp, 99):.3f}", flush=True)

    # fondo vero senza bersaglio
    sm, sp, ibM, ibP = [], [], [], []
    print("\n-- senza bersaglio: 13 strisce, 2 lati.  striscia  lato   sigma       M in banda   P in banda")
    for k in range(NSTR):
        Sk = S[:, fetta(k * LS)]; Ik = Sk.sum(axis=0)
        v0 = fm((Sk @ np.conj(Ik)) / float((np.abs(Ik) ** 2).sum()))
        for s in (+1, -1):
            A = np.abs(E[s] @ v0); sg, m, p = stat(A); a, b = scorre(A); sm.append(a); sp.append(b); ibM.append(m); ibP.append(p)
            print(f"   {k * LS:5d}-{k * LS + LS - 1:<5d}   {'+' if s > 0 else '-'}   {sg:.3e}     {m:5.2f}        {p:5.3f}")
    sm = np.concatenate(sm); sp = np.concatenate(sp); ibM = np.array(ibM); ibP = np.array(ibP)
    k99, p99 = pc(sm, 99), pc(sp, 99)
    print(f"finestre di controllo del terreno ({len(sm)}): M mediana {pc(sm, 50):.3f}, 95% {pc(sm, 95):.3f}, 99% k99 = {k99:.3f}, massimo {sm.max():.3f}; "
          f"P mediana {pc(sp, 50):.3f}, 95% {pc(sp, 95):.3f}, 99% p99 = {p99:.3f}, massimo {sp.max():.3f}")
    print(f"in banda senza bersaglio, 26 coppie: P minimo {ibP.min():.3f}, mediana {np.median(ibP):.3f}, massimo {ibP.max():.3f}; sopra pG {int((ibP > pG).sum())}, sopra p99 {int((ibP > p99).sum())}; "
          f"M sopra kG {int((ibM > kG).sum())}, sopra k99 {int((ibM > k99).sum())}", flush=True)

    # d(t) a banda stretta, valore efficace 1
    fk = np.arange(0.05, 12.0, df / 8)
    EK = np.exp(2j * np.pi * np.outer(ts, fk))                       # nb x nk
    fg = np.arange(1, int(12.0 / passo) + 1) * passo
    EG = np.exp(-2j * np.pi * np.outer(fg, ts)); gprim = (fg >= PRIMARIA[0] - 1e-9) & (fg <= PRIMARIA[1] + 1e-9)

    def gobbe(f0, Q):
        r = np.random.default_rng(int(round(f0 * 1000)) * 100 + Q)
        H = 1.0 / (f0 ** 2 - fk ** 2 + 1j * f0 * fk / Q)
        out, fr = [], []
        for _ in range(NREAL):
            c = (r.standard_normal(len(fk)) + 1j * r.standard_normal(len(fk)))
            d = (EK @ (c * H)).real; d -= d.mean(); d /= np.sqrt(np.mean(d ** 2))
            D2 = np.abs(EG @ d) ** 2; fr.append(float(D2[gprim].sum() / D2.sum()))
            out.append(d)
        return np.array(out), np.array(fr)

    c64 = lambda x: np.asarray(x, np.complex64)
    riass = []
    for nome_s, r0, lato in (("prime 90 righe (0-89)", 0, -1), (f"ultime 90 righe ({NR - LS}-{NR - 1})", NR - LS, +1)):
        Sk = np.ascontiguousarray(S[:, fetta(r0)]); SRk = np.ascontiguousarray(SR[:, fetta(r0)])
        Ik = Sk.sum(axis=0)
        v0 = fm((Sk @ np.conj(Ik)) / float((np.abs(Ik) ** 2).sum())); s0, m0, p0 = stat(np.abs(E[lato] @ v0))
        print(f"\n-- bersaglio, striscia {nome_s}, lato libero {'+' if lato > 0 else '-'}: sigma senza bersaglio {s0:.3e} ({2 * s0 * UM:.1f} um a risposta 1); "
              f"senza bersaglio M = {m0:.2f}, P = {p0:.3f}", flush=True)

        def prova(phi):
            m = c64(np.exp(1j * phi)); dm = m - 1
            I1 = Ik + dm @ SRk
            w = np.conj(I1); N1 = float((np.abs(I1) ** 2).sum())
            v1 = fm((Sk @ w + dm * (SRk @ w)) / N1)
            return np.abs(E[lato] @ v1)

        def tabella(titolo, forme, chiave):
            """forme: lista di 20 funzioni del tempo di ampiezza unitaria (picco 1 per la sinusoide, efficace 1 per il rumore)."""
            print(f"   {titolo}")
            print("      um    efficace um   P>pG    M>kG    P>p99   M>k99    P: minimo mediana massimo     M: minimo mediana massimo   sigma/sigma0")
            conta = {}
            for amp in AMPIEZZE:
                r = []
                for g, scala in forme:
                    A = prova(amp * scala / UM * g); sg, m, p = stat(A); r.append((p, m, sg))
                r = np.array(r); P, M = r[:, 0], r[:, 1]
                conta[amp] = (int((P > pG).sum()), int((M > kG).sum()), int((P > p99).sum()), int((M > k99).sum()))
                print(f"   {amp:7.2f}   {amp / np.sqrt(2):8.2f}    {conta[amp][0]:2d}/20   {conta[amp][1]:2d}/20   {conta[amp][2]:2d}/20   {conta[amp][3]:2d}/20     "
                      f"{P.min():6.3f} {np.median(P):6.3f} {P.max():7.3f}      {M.min():5.2f} {np.median(M):5.2f} {M.max():6.2f}      {r[:, 2].mean() / s0:.3f}", flush=True)
            sog = []
            for i in range(4):
                ok = None
                for amp in AMPIEZZE:                                  # dalla piu' grande in giu', finche' regge 19 su 20
                    if conta[amp][i] >= 19:
                        ok = amp
                    else:
                        break
                sog.append(ok)
            print(f"      soglia 19 su 20 (um): P>pG {sog[0]}, M>kG {sog[1]}, P>p99 {sog[2]}, M>k99 {sog[3]}")
            riass.append((nome_s, chiave, sog))

        for f0 in (2.3, 2.6):
            forme = [(np.sin(2 * np.pi * f0 * ts + psi), 1.0) for psi in FASI]
            tabella(f"sinusoide a {f0} Hz, 20 fasi", forme, f"sinusoide {f0}")
        for f0 in FREQ_B:
            for Q in QS:
                d, fr = gobbe(f0, Q)
                forme = [(d[i], 1.0 / np.sqrt(2)) for i in range(NREAL)]
                tabella(f"rumore a banda stretta, f0 = {f0} Hz, Q = {Q}: potenza di d(t) nella banda primaria {fr.mean():.3f} (minimo {fr.min():.3f}, massimo {fr.max():.3f})",
                        forme, f"rumore {f0} Q{Q}")

    print("\n== riassunto, soglia 19 su 20 in um di ampiezza della sinusoide equivalente (efficace = ampiezza / 1,414)")
    print("   striscia                      bersaglio          P>pG     M>kG     P>p99    M>k99")
    for nome_s, chiave, sog in riass:
        print(f"   {nome_s:28s}  {chiave:16s}  " + "  ".join(f"{str(x):>7s}" for x in sog))
    print(f"\ntempo totale {time.time() - t0:.0f} s")
