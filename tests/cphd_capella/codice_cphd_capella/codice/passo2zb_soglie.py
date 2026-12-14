"""Passo 2zb: pavimento gaussiano e soglie 19 su 20 col nuovo stimatore (Blackman, cieco), solo sul TERRENO (finestra
piao). Paragrafo 22b di PASSO2_CATENA.md; le previsioni stanno in log/soglie_2zb_previsione.txt e sono state scritte
prima di questo script.

Mai la piramide: finestra, tassello e guardia sono quelli di passo2w_diretto.py e passo2x_regione.py.
Non legge campioni del grezzo: usa le serie a blocchi gia' su disco (passo2x_regione.py prepara).

Il conto del bersaglio e' quello di `prova` in passo2z_stretta.py (tutta la finestra A+B+C in moto, messa sui blocchi).
In banda (2,0 / 2,3 / 2,6 Hz, sul terreno il protocollo lo permette): storia NON accecata, Blackman, banda primaria.
Fuori banda (3,3 / 4,7 / 7,3 Hz): storia accecata, finestre gemelle di 71 punti.
sigma: punti di controllo a piu' di 0,5 Hz dalla finestra, col bersaglio dentro.

Uso: prlimit --as=21474836480 python -I passo2zb_soglie.py [spettri gaussiani, default 16000]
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
from passo2z_stretta import PRIMARIA, FASI, QS, NREAL
from cieco import finestra, celle_tolte, acceca, matrice_cieca, CELLE

assert NOME not in VIETATI
LS, NSTR = 90, 13
AMPIEZZE = (2000.0, 1500.0, 1000.0, 700.0, 500.0, 400.0, 300.0, 250.0, 200.0, 150.0, 100.0, 30.0, 10.0, 3.0, 1.0, 0.3, 0.1, 0.03)
F_IN, F_OUT, F_RIF = (2.3, 2.6, 2.0), (3.3, 4.7, 7.3), 2.3
LONTANO = 0.5                      # Hz: sigma dai punti di controllo piu' lontani di cosi' dalla finestra
RITMO = (2.0, 4.0, 6.0, 8.0)       # Hz: righe del ritmo del radar (protocollo)
CRIT = ("P>pG", "M>kG", "P>p99", "M>k99")


class Fin:
    def __init__(self, nome, f, i0, n, ctrl, cieca):
        self.nome, self.cieca = nome, cieca
        self.idx = slice(i0, i0 + n); self.fa, self.fb = float(f[i0]), float(f[i0 + n - 1])
        self.sig = ctrl & ((f < self.fa - LONTANO + 1e-9) | (f > self.fb + LONTANO - 1e-9))
        self.ns = int(self.sig.sum())


def stat(A, W):
    """A = |V| sulla griglia della finestra W, (nf,) o (nf, n). Restituisce sigma, M, P."""
    s2 = np.mean(A[W.sig] ** 2, axis=0); x = A[W.idx]
    return np.sqrt(s2), x.max(axis=0) / np.sqrt(s2), np.mean(x ** 2, axis=0) / s2


def soglia(conta):
    """conta: ritrovati su 20 per ogni ampiezza, dalla piu' grande. Restituisce (soglia, da dove in su non e' piu' ritrovata)."""
    ok = [c >= 19 for c in conta]
    if not any(ok):
        return None, None
    i = ok.index(True); j = i
    while j + 1 < len(ok) and ok[j + 1]:
        j += 1
    return AMPIEZZE[j], (AMPIEZZE[i - 1] if i > 0 else None)


def gradino(a, b):
    """Distanza in gradini della scala fra due soglie; None vale un gradino sopra la piu' grande."""
    ia = -1 if a is None else AMPIEZZE.index(a); ib = -1 if b is None else AMPIEZZE.index(b)
    return ia - ib                 # positivo: a e' piu' bassa (migliore) di b


if __name__ == "__main__":
    NSIM = int(sys.argv[1]) if len(sys.argv) > 1 else 16000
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
    via, kk = celle_tolte(nb, dtb); assert (int(np.abs(kk[via]).min()), int(np.abs(kk[via]).max())) == CELLE
    w = finestra(nb)
    fo = np.arange(int(np.ceil(1.90 / passo)), int(8.0 / passo) + 1) * passo        # griglia dei paragrafi 18-20
    fc = fo[fo >= 3.1 - 1e-9]                                                         # griglia ammessa sul cieco
    in_b = lambda f, b: (f >= b[0] - 1e-9) & (f <= b[1] + 1e-9)
    ctrl_o = np.zeros(len(fo), bool); ctrl_c = np.zeros(len(fc), bool)
    for c in CONTROLLO:
        ctrl_o |= in_b(fo, c); ctrl_c |= in_b(fc, c)
    assert int(ctrl_o.sum()) == int(ctrl_c.sum())
    prim = in_b(fo, PRIMARIA); nw = int(prim.sum()); ip = int(np.flatnonzero(prim)[0]); p0 = float(fo[ip])
    Eo = {s: np.exp(-2j * np.pi * s * np.outer(fo, ts)) for s in (+1, -1)}             # storia NON accecata: solo terreno
    Ec = {s: matrice_cieca(ts, s * fc) for s in (+1, -1)}                               # storia accecata: guardia dentro

    # finestre: la primaria (in banda, non accecata) e le gemelle fuori banda (accecate)
    WP = Fin("primaria", fo, ip, nw, ctrl_o, False)
    assert WP.ns == int(ctrl_o.sum()), "per la banda primaria sigma deve venire da tutto il controllo"
    GEM = {}
    for f0 in F_OUT:
        for x, fr in (("c", 2.3), ("a", 2.6), ("s", 2.0)):
            a = f0 - (fr - p0)
            if fc[0] - a > passo / 2:
                if x != "c":
                    continue
                i0 = 0
            else:
                i0 = int(np.argmin(np.abs(fc - a)))
            W = Fin(f"{f0}{x}", fc, i0, nw, ctrl_c, True)
            assert any(W.fa >= c[0] - 1e-9 and W.fb <= c[1] + 1e-9 for c in CONTROLLO), "gemella fuori dal controllo"
            GEM[(f0, x)] = W
    TUTTE = [WP] + list(GEM.values())
    print(f"== soglie col nuovo stimatore, terreno: serie caricate in {time.time() - t0:.0f} s; {nb} blocchi da {dtb * 1e3:.4f} ms, T = {nb * dtb:.3f} s, passo naturale {df:.5f} Hz, "
          f"griglia {passo:.5f} Hz; celle tolte {CELLE[0]}..{CELLE[1]}; media di w^2 {np.mean(w ** 2):.4f}; {UM:.2f} um per radiante; controllo {int(ctrl_c.sum())} punti; finestre di {nw} punti")
    print("   finestre: " + "; ".join(f"{W.nome} {W.fa:.4f}-{W.fb:.4f} (sigma da {W.ns} punti)" for W in TUTTE), flush=True)

    def scorre(A):
        """M e P sulle finestre di nw punti dentro le bande di controllo, griglia fc, sigma da tutto il controllo."""
        s2 = float(np.mean(A[ctrl_c] ** 2)); m, p = [], []
        for c in CONTROLLO:
            x = A[in_b(fc, c)]
            m.append(sliding_window_view(x, nw).max(axis=1) / np.sqrt(s2)); p.append(sliding_window_view(x ** 2, nw).mean(axis=1) / s2)
        return np.concatenate(m), np.concatenate(p)

    pc = lambda x, q: float(np.percentile(x, q))
    fetta = lambda r0: slice(r0 * NC, (r0 + LS) * NC)

    # 1. pavimento gaussiano bianco simulato
    rng = np.random.default_rng(20261112)
    gM = {W.nome: [] for W in TUTTE}; gP = {W.nome: [] for W in TUTTE}; gsm, gsp = [], []
    for _ in range(NSIM // 400):
        v = (rng.standard_normal((nb, 200)) + 1j * rng.standard_normal((nb, 200))) / np.sqrt(2)
        vb = w[:, None] * v; vc = acceca(v, dtb)
        for s in (+1, -1):
            Ao = np.abs(Eo[s] @ vb); Ac = np.abs(Ec[s] @ vc)
            for W in TUTTE:
                _, m, p = stat(Ac if W.cieca else Ao, W); gM[W.nome].append(m); gP[W.nome].append(p)
            for j in range(20):
                a, b = scorre(Ac[:, j]); gsm.append(a); gsp.append(b)
    gsm = np.concatenate(gsm); gsp = np.concatenate(gsp)
    kG, pG = {}, {}
    print(f"\n-- 1. pavimento gaussiano bianco simulato, Blackman ({NSIM // 400 * 400} spettri per finestra)")
    print("   finestra     M: mediana   95%    99% = kG      P: mediana   95%    99% = pG")
    for W in TUTTE:
        m = np.concatenate(gM[W.nome]); p = np.concatenate(gP[W.nome]); kG[W.nome], pG[W.nome] = pc(m, 99), pc(p, 99)
        print(f"   {W.nome:9s}      {pc(m, 50):.3f}    {pc(m, 95):.3f}    {kG[W.nome]:.3f}           {pc(p, 50):.3f}    {pc(p, 95):.3f}    {pG[W.nome]:.3f}")
    print(f"   finestre di controllo che scorrono (cieco): M mediana {pc(gsm, 50):.3f}, 95% {pc(gsm, 95):.3f}, 99% {pc(gsm, 99):.3f}; P mediana {pc(gsp, 50):.3f}, 95% {pc(gsp, 95):.3f}, 99% {pc(gsp, 99):.3f}", flush=True)
    del gM, gP

    def storia(Sk, SRk, Ik, phi=None):
        """Conto alla lettera di `prova` (passo2z_stretta.py): storia intera, in doppia precisione, senza togliere niente."""
        if phi is None:
            return (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())
        m = np.exp(1j * phi).astype(np.complex64); dm = m - 1
        I1 = Ik + dm @ SRk; wg = np.conj(I1); N1 = float((np.abs(I1) ** 2).sum())
        return (Sk @ wg + dm * (SRk @ wg)).astype(np.complex128) / N1

    # 2. terreno senza bersaglio
    print("\n-- 2. terreno senza bersaglio: 13 strisce, 2 lati (in banda: storia non accecata; gemelle: storia accecata)")
    print("   striscia     lato   sigma (controllo)   primaria: M     P      P nelle gemelle: " + "  ".join(f"{W.nome:>5s}" for W in GEM.values()))
    fr_ritmo = {f: f + np.arange(-0.06, 0.06 + 1e-9, passo / 2) for f in RITMO}
    sm, sp = [], []; nt = {W.nome: [] for W in TUTTE}; ritmo = {f: [] for f in RITMO}
    for k in range(NSTR):
        Sk = np.ascontiguousarray(S[:, fetta(k * LS)]); Ik = Sk.sum(axis=0); v = storia(Sk, None, Ik)
        vb = w * v; vc = acceca(v, dtb)
        for s in (+1, -1):
            Ao = np.abs(Eo[s] @ vb); Ac = np.abs(Ec[s] @ vc); st = {W.nome: stat(Ac if W.cieca else Ao, W) for W in TUTTE}
            for W in TUTTE:
                nt[W.nome].append((float(st[W.nome][1]), float(st[W.nome][2])))
            a, b = scorre(Ac); sm.append(a); sp.append(b)
            sg = float(np.sqrt(np.mean(Ac[ctrl_c] ** 2)))
            for f in RITMO:                                           # terreno, storia non accecata con Blackman
                x = np.abs(np.exp(-2j * np.pi * s * np.outer(fr_ritmo[f], ts)) @ vb) / sg
                ritmo[f].append((float(x[len(x) // 2]), float(x.max())))
            print(f"   {k * LS:5d}-{k * LS + LS - 1:<5d}   {'+' if s > 0 else '-'}      {sg:.3e}            {st['primaria'][1]:5.2f}   {st['primaria'][2]:5.3f}                      "
                  + "  ".join(f"{st[W.nome][2]:5.3f}" for W in GEM.values()))
    sm = np.concatenate(sm); sp = np.concatenate(sp); k99, p99 = pc(sm, 99), pc(sp, 99)
    print(f"   finestre di controllo del terreno ({len(sm)}): M mediana {pc(sm, 50):.3f}, 95% {pc(sm, 95):.3f}, 99% k99 = {k99:.3f}, massimo {sm.max():.3f}; "
          f"P mediana {pc(sp, 50):.3f}, 95% {pc(sp, 95):.3f}, 99% p99 = {p99:.3f}, massimo {sp.max():.3f}")
    print("   senza bersaglio, 26 coppie per finestra:   finestra    P: minimo mediana massimo   sopra pG  sopra p99     M: mediana massimo   sopra kG  sopra k99")
    tot = [0, 0]
    for W in TUTTE:
        x = np.array(nt[W.nome]); M, P = x[:, 0], x[:, 1]
        if W.cieca:
            tot[0] += int((P > pG[W.nome]).sum()); tot[1] += int((M > kG[W.nome]).sum())
        print(f"                                              {W.nome:9s}   {P.min():.3f}  {np.median(P):.3f}  {P.max():.3f}      {int((P > pG[W.nome]).sum()):2d}       {int((P > p99).sum()):2d}            "
              f"{np.median(M):.3f}  {M.max():.3f}      {int((M > kG[W.nome]).sum()):2d}       {int((M > k99).sum()):2d}")
    print(f"   gemelle in tutto ({26 * len(GEM)} casi): P sopra pG {tot[0]}, M sopra kG {tot[1]}")
    print("   righe del ritmo del radar sul terreno (|V|/sigma, Blackman, 26 coppie):  " + ";  ".join(
        f"{f:.3f} Hz: mediana {np.median([a for a, _ in ritmo[f]]):.2f}, massimo {max(a for a, _ in ritmo[f]):.2f}, massimo entro 0,06 Hz {max(b for _, b in ritmo[f]):.2f}" for f in RITMO), flush=True)

    # 3. bersagli
    fk = np.arange(0.05, 12.0, df / 8)
    EK = np.exp(2j * np.pi * np.outer(ts, fk))                       # nb x nk
    fg = np.arange(1, int(12.0 / passo) + 1) * passo
    EG = np.exp(-2j * np.pi * np.outer(fg, ts))

    def gobbe(f0, Q, seme):
        """20 realizzazioni di d(t), valore efficace 1 (oscillatore smorzato del paragrafo 18), e il loro spettro di potenza su fg."""
        r = np.random.default_rng(seme)
        H = 1.0 / (f0 ** 2 - fk ** 2 + 1j * f0 * fk / Q)
        out, D2 = [], []
        for _ in range(NREAL):
            c = (r.standard_normal(len(fk)) + 1j * r.standard_normal(len(fk)))
            d = (EK @ (c * H)).real; d -= d.mean(); d /= np.sqrt(np.mean(d ** 2))
            D2.append(np.abs(EG @ d) ** 2); out.append(d)
        return np.array(out), np.array(D2)

    def frazione(D2, W):
        x = D2[:, (fg >= W.fa - 1e-9) & (fg <= W.fb + 1e-9)].sum(axis=1) / D2.sum(axis=1)
        return f"{W.nome} {x.mean():.3f} ({x.min():.3f}-{x.max():.3f})"

    riass = {}
    for nome_s, r0, lato in (("prime 90 righe (0-89)", 0, -1), (f"ultime 90 righe ({NR - LS}-{NR - 1})", NR - LS, +1)):
        Sk = np.ascontiguousarray(S[:, fetta(r0)]); SRk = np.ascontiguousarray(SR[:, fetta(r0)]); Ik = Sk.sum(axis=0)
        v0 = storia(Sk, SRk, Ik); A0o = np.abs(Eo[lato] @ (w * v0)); A0c = np.abs(Ec[lato] @ acceca(v0, dtb))
        s0 = {W.nome: stat(A0c if W.cieca else A0o, W) for W in TUTTE}
        print(f"\n-- 3. bersaglio, striscia {nome_s}, lato libero {'+' if lato > 0 else '-'}. Senza bersaglio: "
              + "; ".join(f"{W.nome} sigma {s0[W.nome][0]:.3e} M {s0[W.nome][1]:.2f} P {s0[W.nome][2]:.3f}" for W in TUTTE), flush=True)

        def tabella(titolo, forme, chiave, fin):
            """forme: 20 funzioni del tempo di ampiezza unitaria (picco 1 la sinusoide, efficace 1 il rumore) con la loro scala."""
            cieca = fin[0].cieca; assert all(W.cieca == cieca for W in fin)
            print(f"   {titolo}")
            print("        um   " + "   ".join(f"[{W.nome}] P>pG M>kG P>p99 M>k99  P med   M med " for W in fin) + "  sigma/sigma0")
            conta = {W.nome: [] for W in fin}
            for amp in AMPIEZZE:
                V = np.stack([storia(Sk, SRk, Ik, amp * scala / UM * g) for g, scala in forme], axis=1)       # nb x 20
                A = np.abs(Ec[lato] @ acceca(V, dtb)) if cieca else np.abs(Eo[lato] @ (w[:, None] * V))
                riga_s = f"   {amp:7.2f}   "
                for W in fin:
                    sg, M, P = stat(A, W)
                    c = (int((P > pG[W.nome]).sum()), int((M > kG[W.nome]).sum()), int((P > p99).sum()), int((M > k99).sum())); conta[W.nome].append(c)
                    riga_s += f"{' ' * (len(W.nome) + 2)} {c[0]:3d}  {c[1]:3d}  {c[2]:3d}   {c[3]:3d}   {np.median(P):6.3f} {np.median(M):6.2f}    "
                print(riga_s + f"  {float(np.mean(stat(A, fin[0])[0])) / s0[fin[0].nome][0]:.3f}", flush=True)
            for W in fin:
                sog = [soglia([c[i] for c in conta[W.nome]]) for i in range(4)]
                riass[(nome_s, chiave, W.nome)] = [x[0] for x in sog]
                print(f"      [{W.nome}] soglia 19 su 20 (um): " + ", ".join(
                    f"{CRIT[i]} {sog[i][0]}" + (f" (da {sog[i][1]:.0f} in su non ritrovata)" if sog[i][1] else "") for i in range(4)))

        for f0 in F_IN:                                               # in banda, storia non accecata
            tabella(f"IN BANDA, sinusoide a {f0} Hz, 20 fasi", [(np.sin(2 * np.pi * f0 * ts + psi), 1.0) for psi in FASI], f"sinusoide {f0}", [WP])
        for f0 in F_IN:
            for Q in QS:
                d, D2 = gobbe(f0, Q, int(round(f0 * 1000)) * 100 + Q)
                tabella(f"IN BANDA, rumore a banda stretta, f0 = {f0} Hz, Q = {Q}: potenza di d(t) nella finestra: {frazione(D2, WP)}",
                        [(d[i], 1.0 / np.sqrt(2)) for i in range(NREAL)], f"rumore {f0} Q{Q}", [WP])
        for f0 in F_OUT:                                              # fuori banda, storia accecata
            fin = [GEM[(f0, x)] for x in "cas" if (f0, x) in GEM]
            tabella(f"FUORI BANDA (cieco), sinusoide a {f0} Hz, 20 fasi", [(np.sin(2 * np.pi * f0 * ts + psi), 1.0) for psi in FASI], f"sinusoide {f0}", fin)
            for Q in QS:
                for tipo, Qv, seme in (("Q del protocollo", float(Q), int(round(f0 * 1000)) * 100 + Q), ("stessa larghezza", Q * f0 / F_RIF, int(round(f0 * 1000)) * 100 + Q + 50)):
                    d, D2 = gobbe(f0, Qv, seme)
                    tabella(f"FUORI BANDA (cieco), rumore a banda stretta, f0 = {f0} Hz, {tipo}, Q = {Qv:.1f} (largo {f0 / Qv:.3f} Hz): potenza di d(t) nelle finestre: "
                            + "; ".join(frazione(D2, W) for W in fin), [(d[i], 1.0 / np.sqrt(2)) for i in range(NREAL)],
                            f"rumore {f0} Q{Q}" + ("" if tipo == "Q del protocollo" else " largh."), fin)

    # 4. riassunto e confronti
    print("\n== riassunto, soglia 19 su 20 in um di ampiezza della sinusoide equivalente (efficace = ampiezza / 1,414)")
    print("   striscia                      bersaglio               finestra     P>pG     M>kG     P>p99    M>k99")
    for (nome_s, chiave, nomew), sog in riass.items():
        print(f"   {nome_s:28s}  {chiave:22s}  {nomew:9s}  " + "  ".join(f"{str(x):>7s}" for x in sog))

    print("\n== confronti fuori banda (cieco) contro in banda, stessa striscia e stessa forma. Gradini: + vuol dire fuori banda piu' ALTA (peggiore)")
    strisce = sorted({k[0] for k in riass})
    forme_c = [("sinusoide", "sinusoide {f}", "sinusoide {f}")] + [(f"rumore Q{Q} stessa larghezza", f"rumore {{f}} Q{Q}", f"rumore {{f}} Q{Q} largh.") for Q in QS]
    for titolo, x, fin_b in (("O1: finestra c contro 2,3 Hz", "c", 2.3), ("O2: finestra a contro 2,6 Hz", "a", 2.6), ("O3: finestra s contro 2,0 Hz", "s", 2.0)):
        entro = [0, 0]; n = 0
        print(f"   {titolo}")
        for st_ in strisce:
            for nome_f, ch_in, ch_out in forme_c:
                rif = riass[(st_, ch_in.format(f=fin_b), "primaria")]
                for f0 in F_OUT:
                    if (f0, x) not in GEM:
                        continue
                    out = riass[(st_, ch_out.format(f=f0), f"{f0}{x}")]
                    g = [gradino(rif[i], out[i]) for i in range(2)]; n += 1
                    entro[0] += abs(g[0]) <= 1; entro[1] += abs(g[1]) <= 1
                    print(f"      {st_:28s} {nome_f:28s} {f0} Hz: P>pG {str(out[0]):>7s} contro {str(rif[0]):>7s} ({g[0]:+d});  M>kG {str(out[1]):>7s} contro {str(rif[1]):>7s} ({g[1]:+d})")
        print(f"      entro un gradino: P>pG {entro[0]} su {n}, M>kG {entro[1]} su {n}")
    print("   O4: Q del protocollo contro stessa larghezza, fuori banda, stessa finestra (gradini: + vuol dire Q del protocollo piu' alta)")
    for st_ in strisce:
        for f0 in F_OUT:
            for x in "cas":
                if (f0, x) not in GEM:
                    continue
                r = []
                for Q in QS:
                    a = riass[(st_, f"rumore {f0} Q{Q}", f"{f0}{x}")]; b = riass[(st_, f"rumore {f0} Q{Q} largh.", f"{f0}{x}")]
                    r.append(f"Q{Q}: P {str(a[0])} contro {str(b[0])} ({gradino(b[0], a[0]):+d}), M {str(a[1])} contro {str(b[1])} ({gradino(b[1], a[1]):+d})")
                print(f"      {st_:28s} {f0}{x}:  " + ";  ".join(r))
    print(f"\ntempo totale {time.time() - t0:.0f} s")
