"""Passo 2zd: Cheope, faccia OVEST, solo FUORI BANDA. Paragrafo 23 di PASSO2_CATENA.md, scritto prima di questo script;
le previsioni stanno in log/cheope_2zd_previsione.txt (2026-11-10T09:35:57Z).

Quanto e' piccola la vibrazione che lo stimatore del 22b ritrova sulle strisce di bordo della faccia ovest, con bersagli
finti a 3,3 / 4,7 / 7,3 Hz. La banda vera (1,7-2,9 Hz) NON si apre: tutte le storie escono da `storie_cieche`, che le
acceca (celle 53..98 azzerate), e si valutano solo con `matrice_cieca`, che si ferma fra 1,5 e 3,1 Hz.

prepara:  grezzo finto del corpo (faccia nominale + 24 righe a nord): proietta(immagine a piena apertura / k), in un file
          a parte che contiene solo il bersaglio. Poi la sua immagine a piena apertura sul corpo: guadagno, correlazione
          e residuo contro l'immagine vera, corpo intero e regione per regione. Nessuna serie nel tempo lento.
misura:   serie a blocchi vera e finta dei pixel delle strisce, IN MEMORIA, mai su disco. Esce solo il registro.
collaudo: lo stesso conto di misura su numeri finti (rumore gaussiano), senza leggere il grezzo. Serve a provare il codice.
Uso: passo2zd_cheope.py prepara|misura|collaudo [processi] [spettri gaussiani]     (prlimit --as=21474836480)
"""
import sys, os, time, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from numpy.lib.stride_tricks import sliding_window_view
from scipy.special import jv
from bp import *
from slcgeo import *
from passo2s_facce import griglia_ovest_larga
from passo2v_serie import CONTROLLO, UM
from passo2z_stretta import PRIMARIA, FASI, QS, NREAL
from passo2zb_soglie import Fin, stat, soglia, AMPIEZZE, CRIT
from cieco import celle_tolte, acceca, matrice_cieca, CELLE

TILE, CORR = "cheope", "tcq"
F_FINTO, F_META = f"{DERIVATI}/finto_cheope_ovest.npy", f"{DERIVATI}/finto_cheope_ovest.json"
F_OUT, F_RIF = (3.3, 4.7, 7.3), 2.3
RITMO = (4.0, 6.0, 8.0)
NOMI = {1: "S1", 2: "S2", 3: "S3", 4: "S4", 5: "N1", 6: "N2", 7: "N3", 8: "N4"}
REGIONI = (("N1", (5,)), ("N2", (6,)), ("N3", (7,)), ("N4", (8,)), ("N tutte", (5, 6, 7, 8)), ("S1", (1,)), ("S2", (2,)), ("S3", (3,)), ("S4", (4,)))
VERDETTO = ("N1", "N2", "N3", "N4", "S1")
SOLO_SINUSOIDE = ("S2", "S3", "S4")
if len(sys.argv) > 1 and sys.argv[1] == "fine":            # paragrafo 23, aggiunta: scala infittita, solo sinusoide
    import passo2zb_soglie as _zb
    AMPIEZZE = (150.0, 100.0, 90.0, 80.0, 70.0, 60.0, 50.0, 40.0, 30.0); _zb.AMPIEZZE = AMPIEZZE
    SOLO_SINUSOIDE = tuple(n for n, _ in REGIONI)
LATO = lambda nome: +1 if nome.startswith("N") else -1          # lato libero dichiarato nel paragrafo 23
SEGNO = {+1: "+", -1: "-"}


def lav_pro(a):
    pts, val, ja, jb, celle = a
    return proietta(Tassello(TILE, "tile_1004"), pts, val, js=slice(ja, jb), celle=celle, corr=CORR)[0]


def lav_bp(a):
    pts, dati = a
    return retroproietta(Tassello(TILE, "tile_1004", dati=dati), pts, corr=CORR)


def lav_serie(a):
    pts, dati = a
    return retroproietta_serie(Tassello(TILE, "tile_1004", dati=dati), pts, nb=16, corr=CORR)


def a_pezzi(pts, n):
    return np.array_split(np.argsort(ecef_to_rc(pts)[:, 1], kind="stable"), n)      # pezzi contigui in distanza


def serie(pool, nproc, pts, dati=None):
    pezzi = a_pezzi(pts, nproc * 2)
    ris = pool.map(lav_serie, [(pts[i], dati) for i in pezzi], chunksize=1)
    S = np.zeros((ris[0][0].shape[0], len(pts)), np.complex64)
    for i, r in zip(pezzi, ris):
        S[:, i] = r[0]
    return S, ris[0][1], ris[0][2]


def confronto(a_, b_):
    """Guadagno complesso, correlazione e residuo di b_ contro a_."""
    a_ = np.asarray(a_, np.complex128); b_ = np.asarray(b_, np.complex128)
    g = np.vdot(a_, b_) / np.vdot(a_, a_)
    return g, abs(np.vdot(a_, b_)) / np.sqrt(np.vdot(a_, a_).real * np.vdot(b_, b_).real), np.linalg.norm(b_ - g * a_) / np.linalg.norm(g * a_)


def misura(S, SR, tb, tm, rk, nsim):
    """S, SR: serie a blocchi vera e finta (blocchi, pixel delle strisce); rk: regione 1..8 di ogni pixel."""
    t0 = time.time()
    ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean())
    assert float(np.abs(np.diff(tb) / dtb - 1).max()) < 1e-4, "blocchi non equispaziati"
    df = 1.0 / (nb * dtb); passo = df / 4
    via, kk = celle_tolte(nb, dtb); assert (int(np.abs(kk[via]).min()), int(np.abs(kk[via]).max())) == CELLE
    fo = np.arange(int(np.ceil(1.90 / passo)), int(8.0 / passo) + 1) * passo        # solo per la larghezza della finestra primaria
    fc = fo[fo >= 3.1 - 1e-9]                                                         # griglia ammessa sul cieco
    in_b = lambda f, b: (f >= b[0] - 1e-9) & (f <= b[1] + 1e-9)
    ctrl = np.zeros(len(fc), bool)
    for c in CONTROLLO:
        ctrl |= in_b(fc, c)
    prim = in_b(fo, PRIMARIA); nw = int(prim.sum()); p0 = float(fo[np.flatnonzero(prim)[0]])
    Ec = {s: matrice_cieca(ts, s * fc) for s in (+1, -1)}                             # guardia dentro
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
            W = Fin(f"{f0}{x}", fc, i0, nw, ctrl, True)
            assert any(W.fa >= c[0] - 1e-9 and W.fb <= c[1] + 1e-9 for c in CONTROLLO), "gemella fuori dal controllo"
            GEM[(f0, x)] = W
    print(f"== {nb} blocchi da {dtb * 1e3:.4f} ms, T = {nb * dtb:.3f} s, passo naturale {df:.5f} Hz, griglia {passo:.5f} Hz da {fc[0]:.4f} Hz; celle tolte {CELLE[0]}..{CELLE[1]}; "
          f"{UM:.2f} um per radiante; controllo {int(ctrl.sum())} punti; finestre di {nw} punti")
    print("   finestre gemelle: " + "; ".join(f"{W.nome} {W.fa:.4f}-{W.fb:.4f} (sigma da {W.ns} punti)" for W in GEM.values()), flush=True)

    def storie_cieche(Sk, SRk, Ik, phis=None):
        """La sola porta da cui escono le storie della piramide: sempre accecate. phis: lista di fasi phi(t) del bersaglio."""
        if phis is None:
            return acceca((Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum()), dtb)
        V = np.empty((nb, len(phis)), np.complex128)
        for i, phi in enumerate(phis):
            dm = np.exp(1j * phi).astype(np.complex64) - 1
            I1 = Ik + dm @ SRk; wg = np.conj(I1)
            V[:, i] = (Sk @ wg + dm * (SRk @ wg)).astype(np.complex128) / float((np.abs(I1) ** 2).sum())
        return acceca(V, dtb)

    def scorre(A):
        s2 = float(np.mean(A[ctrl] ** 2)); m, p = [], []
        for c in CONTROLLO:
            x = A[in_b(fc, c)]
            m.append(sliding_window_view(x, nw).max(axis=1) / np.sqrt(s2)); p.append(sliding_window_view(x ** 2, nw).mean(axis=1) / s2)
        return np.concatenate(m), np.concatenate(p)

    pc = lambda x, q: float(np.percentile(x, q))
    estrai = lambda ks: np.flatnonzero(np.isin(rk, ks))

    # 1. pavimento gaussiano bianco simulato (stesso seme del 22b: le gemelle devono ridare kG 2,860-2,894 e pG 2,230-2,272)
    rng = np.random.default_rng(20261112)
    gM = {W.nome: [] for W in GEM.values()}; gP = {W.nome: [] for W in GEM.values()}; gsm, gsp = [], []
    for _ in range(nsim // 400):
        vc = acceca((rng.standard_normal((nb, 200)) + 1j * rng.standard_normal((nb, 200))) / np.sqrt(2), dtb)
        for s in (+1, -1):
            Ac = np.abs(Ec[s] @ vc)
            for W in GEM.values():
                _, m, p = stat(Ac, W); gM[W.nome].append(m); gP[W.nome].append(p)
            for j in range(20):
                a, b = scorre(Ac[:, j]); gsm.append(a); gsp.append(b)
    gsm = np.concatenate(gsm); gsp = np.concatenate(gsp); kG, pG = {}, {}
    print(f"\n-- 1. pavimento gaussiano bianco simulato ({nsim // 400 * 400} spettri per finestra)")
    for W in GEM.values():
        m = np.concatenate(gM[W.nome]); p = np.concatenate(gP[W.nome]); kG[W.nome], pG[W.nome] = pc(m, 99), pc(p, 99)
        print(f"   {W.nome:6s} M: mediana {pc(m, 50):.3f}, 99% kG = {kG[W.nome]:.3f};  P: mediana {pc(p, 50):.3f}, 99% pG = {pG[W.nome]:.3f}")
    print(f"   finestre di controllo che scorrono: M 99% {pc(gsm, 99):.3f}; P 99% {pc(gsp, 99):.3f}", flush=True)
    del gM, gP

    # 2. senza bersaglio, tutte le regioni, due lati
    print("\n-- 2. senza bersaglio (storia accecata). sigma = efficace di |V| nelle bande di controllo; um = 2 x sigma x um per radiante")
    print("   regione   pixel   intensita' media   finto: guadagno      correlaz.  residuo   lato   sigma       um     P nelle gemelle: " + " ".join(f"{W.nome:>5s}" for W in GEM.values())
          + "    M massimo   ritmo |V|/sigma a 4, 6, 8 Hz (massimo entro 0,06 Hz)")
    base = {}; sm, sp = [], []; sopra = [0, 0, 0]
    fr = {f: f + np.arange(-0.06, 0.06 + 1e-9, passo / 2) for f in RITMO}
    for nome, ks in REGIONI:
        idx = estrai(ks)
        if len(idx) == 0:
            continue
        Sk = np.ascontiguousarray(S[:, idx]); Ik = Sk.sum(axis=0); IR = SR[:, idx].sum(axis=0)
        g, rho, res = confronto(Ik, IR)
        v0 = storie_cieche(Sk, None, Ik); base[nome] = dict(rho=rho, sg={})
        for s in (+1, -1):
            Ac = np.abs(Ec[s] @ v0); sg = float(np.sqrt(np.mean(Ac[ctrl] ** 2))); base[nome]["sg"][s] = sg
            st = {W.nome: stat(Ac, W) for W in GEM.values()}
            if nome in VERDETTO:
                a, b = scorre(Ac); sm.append(a); sp.append(b)
                sopra[0] += sum(st[W.nome][2] > pG[W.nome] for W in GEM.values()); sopra[1] += sum(st[W.nome][1] > kG[W.nome] for W in GEM.values()); sopra[2] += len(GEM)
            rit = []
            for f in RITMO:
                x = np.abs(matrice_cieca(ts, s * fr[f]) @ v0) / sg; rit.append(f"{x[len(x) // 2]:.2f} ({x.max():.2f})")
            print(f"   {nome:8s} {len(idx):6d}   {float(np.mean(np.abs(Ik) ** 2)):10.4g}        {g.real:.4f}{g.imag:+.4f}i   {rho:.5f}   {100 * res:5.2f}%    {SEGNO[s]}{'*' if s == LATO(nome) else ' '}   "
                  f"{sg:.3e}  {2 * sg * UM:7.1f}                      " + " ".join(f"{st[W.nome][2]:5.3f}" for W in GEM.values())
                  + f"    {max(st[W.nome][1] for W in GEM.values()):5.2f}       " + "  ".join(rit), flush=True)
    sm = np.concatenate(sm); sp = np.concatenate(sp); k99, p99 = pc(sm, 99), pc(sp, 99)
    print("   (* = lato libero dichiarato)")
    print(f"   regioni del verdetto, due lati, finestre di controllo che scorrono ({len(sm)}): M mediana {pc(sm, 50):.3f}, 99% k99 = {k99:.3f}, massimo {sm.max():.3f}; "
          f"P mediana {pc(sp, 50):.3f}, 99% p99 = {p99:.3f}, massimo {sp.max():.3f}")
    print(f"   regioni del verdetto, gemelle senza bersaglio ({sopra[2]} casi): P sopra pG {sopra[0]}, M sopra kG {sopra[1]}", flush=True)

    # 3. bersagli
    fk = np.arange(0.05, 12.0, df / 8); EK = np.exp(2j * np.pi * np.outer(ts, fk))
    fg = np.arange(1, int(12.0 / passo) + 1) * passo; EG = np.exp(-2j * np.pi * np.outer(fg, ts))

    def gobbe(f0, Q, seme):
        """20 realizzazioni di d(t), valore efficace 1 (oscillatore smorzato del paragrafo 18), e il loro spettro di potenza su fg."""
        r = np.random.default_rng(seme); H = 1.0 / (f0 ** 2 - fk ** 2 + 1j * f0 * fk / Q); out, D2 = [], []
        for _ in range(NREAL):
            c = (r.standard_normal(len(fk)) + 1j * r.standard_normal(len(fk)))
            d = (EK @ (c * H)).real; d -= d.mean(); d /= np.sqrt(np.mean(d ** 2))
            D2.append(np.abs(EG @ d) ** 2); out.append(d)
        return np.array(out), np.array(D2)

    def frazione(D2, W):
        x = D2[:, (fg >= W.fa - 1e-9) & (fg <= W.fb + 1e-9)].sum(axis=1) / D2.sum(axis=1)
        return f"{W.nome} {x.mean():.3f}"

    riass = {}; cento = {}; b1000 = 1000.0 / UM
    for nome, ks in REGIONI:
        if nome not in base:
            continue
        idx = estrai(ks); Sk = np.ascontiguousarray(S[:, idx]); SRk = np.ascontiguousarray(SR[:, idx]); Ik = Sk.sum(axis=0)
        lato = LATO(nome); v0 = storie_cieche(Sk, None, Ik)
        print(f"\n-- 3. bersaglio sulla regione {nome} ({len(idx)} pixel), lato libero dichiarato {SEGNO[lato]}, correlazione del finto {base[nome]['rho']:.4f}"
              + ("" if base[nome]["rho"] >= 0.95 else "  SOTTO 0,95: FUORI DAL VERDETTO"))
        r_ = []
        for f0 in F_OUT:                                              # risposta sui due lati a 1.000 um, fasi 0 e 90 gradi
            E2 = matrice_cieca(ts, [f0, -f0]); V1 = E2 @ storie_cieche(Sk, SRk, Ik, [b1000 * np.sin(2 * np.pi * f0 * ts + q) for q in (0.0, np.pi / 2)])
            r = np.abs(V1 - (E2 @ v0)[:, None]).mean(axis=1) / jv(1, b1000); r_.append(f"{f0} Hz: lato + {r[0]:.3f}, lato - {r[1]:.3f}")
        print("   risposta (riga / J1) a 1.000 um:  " + ";  ".join(r_), flush=True)

        def tabella(titolo, forme, chiave, fin):
            """forme: 20 funzioni del tempo (picco 1 la sinusoide, efficace 1 il rumore) con la loro scala."""
            print(f"   {titolo}")
            print("        um   " + "   ".join(f"[{W.nome}] P>pG M>kG P>p99 M>k99  P med   M med " for W in fin) + "  sigma/sigma0")
            conta = {(W.nome, s): [] for W in fin for s in (+1, -1)}
            for amp in AMPIEZZE:
                V = storie_cieche(Sk, SRk, Ik, [amp * scala / UM * g for g, scala in forme]); riga_s = f"   {amp:7.2f}   "
                for s in (lato, -lato):
                    A = np.abs(Ec[s] @ V)
                    for W in fin:
                        sg, M, P = stat(A, W)
                        c = (int((P > pG[W.nome]).sum()), int((M > kG[W.nome]).sum()), int((P > p99).sum()), int((M > k99).sum())); conta[(W.nome, s)].append(c)
                        if s == lato:
                            riga_s += f"{' ' * (len(W.nome) + 2)} {c[0]:3d}  {c[1]:3d}  {c[2]:3d}   {c[3]:3d}   {np.median(P):6.3f} {np.median(M):6.2f}    "
                    if s == lato:
                        riga_s += f"  {float(np.sqrt(np.mean(A[ctrl] ** 2))) / base[nome]['sg'][lato]:.3f}"
                print(riga_s, flush=True)
            for W in fin:
                for s in (lato, -lato):
                    sog = [soglia([c[i] for c in conta[(W.nome, s)]]) for i in range(4)]
                    riass[(nome, chiave, W.nome, s)] = [x[0] for x in sog]
                    cento[(nome, chiave, W.nome, s)] = conta[(W.nome, s)][AMPIEZZE.index(100.0)][:2]
                    print(f"      [{W.nome}] lato {SEGNO[s]}{' (libero)' if s == lato else ' (altro)  '} soglia 19 su 20 (um): " + ", ".join(
                        f"{CRIT[i]} {sog[i][0]}" + (f" (da {sog[i][1]:.0f} in su non ritrovata)" if sog[i][1] else "") for i in range(4)))

        for f0 in F_OUT:
            fin = [GEM[(f0, x)] for x in "cas" if (f0, x) in GEM]
            tabella(f"sinusoide a {f0} Hz, 20 fasi", [(np.sin(2 * np.pi * f0 * ts + psi), 1.0) for psi in FASI], f"sinusoide {f0}", fin)
            if nome in SOLO_SINUSOIDE:
                continue
            for Q in QS:
                for tipo, Qv, seme in (("Q del protocollo", float(Q), int(round(f0 * 1000)) * 100 + Q), ("stessa larghezza", Q * f0 / F_RIF, int(round(f0 * 1000)) * 100 + Q + 50)):
                    d, D2 = gobbe(f0, Qv, seme)
                    tabella(f"rumore a banda stretta, f0 = {f0} Hz, {tipo}, Q = {Qv:.1f} (largo {f0 / Qv:.3f} Hz): potenza di d(t) nelle finestre: " + "; ".join(frazione(D2, W) for W in fin),
                            [(d[i], 1.0 / np.sqrt(2)) for i in range(NREAL)], f"rumore {f0} Q{Q}" + ("" if tipo == "Q del protocollo" else " largh."), fin)

    # 4. riassunto e verdetto
    print("\n== riassunto: soglia 19 su 20 in um di ampiezza della sinusoide equivalente (efficace = ampiezza / 1,414), finestra gemella centrale, lato libero dichiarato")
    print("   regione    bersaglio                 finestra     P>pG     M>kG     P>p99    M>k99    (altro lato: P>pG  M>kG)    ritrovati a 100 um: P>pG M>kG")
    for (nome, chiave, nomew, s), sog in riass.items():
        if s != LATO(nome) or not nomew.endswith("c"):
            continue
        alt = riass[(nome, chiave, nomew, -s)]; c = cento[(nome, chiave, nomew, s)]
        print(f"   {nome:8s}   {chiave:24s}  {nomew:6s}   " + "  ".join(f"{str(x):>7s}" for x in sog) + f"       {str(alt[0]):>7s} {str(alt[1]):>7s}                 {c[0]:2d}   {c[1]:2d}")
    trovati = [(nome, f0) for nome in VERDETTO if nome in base and base[nome]["rho"] >= 0.95 for f0 in F_OUT
               if any(x is not None and x <= 100.0 for x in riass[(nome, f"sinusoide {f0}", f"{f0}c", LATO(nome))][:2])]
    print("\n== verdetto del paragrafo 23: sinusoide da 100 um ritrovata 19 su 20 (P>pG o M>kG, gemella centrale, lato libero) su: "
          + (", ".join(f"{n} a {f} Hz" for n, f in trovati) if trovati else "NESSUNA regione del verdetto -> faccia ovest «non valutabile» con questo stimatore"))
    ex = [n for n in VERDETTO if n in base and base[n]["rho"] < 0.95]
    print("   regioni del verdetto escluse per correlazione del finto sotto 0,95: " + (", ".join(ex) if ex else "nessuna"))
    print(f"\ntempo della misura {time.time() - t0:.0f} s")


if __name__ == "__main__":
    modo = sys.argv[1]; nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 24; nsim = int(sys.argv[3]) if len(sys.argv) > 3 else 16000
    qui = os.path.dirname(os.path.abspath(__file__))
    hp = hashlib.sha256(open(os.path.join(os.path.dirname(qui), "PROTOCOLLO.md"), "rb").read()).hexdigest()
    assert hp.startswith("c3521b3417abf573"), "PROTOCOLLO.md e' cambiato"
    mm = np.load(f"{DERIVATI}/maschere_cheope_ovest.npz"); reg, corpo = mm["reg"], mm["corpo"]
    mj = json.load(open(f"{DERIVATI}/maschere_cheope_ovest.json"))
    hm = hashlib.sha256(reg.tobytes() + corpo.tobytes()).hexdigest()
    assert hm == mj["sha256"] and hm.startswith("d7078eaf7decca3e"), "maschere cambiate"
    print(f"== passo2zd {modo}: protocollo {hp[:16]}, maschere {hm[:16]}, {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}", flush=True)

    if modo == "collaudo":                                           # numeri finti, niente grezzo
        rng = np.random.default_rng(1); nb, npx = 2054, 60
        rk = np.repeat(np.arange(1, 9), npx); n = len(rk)
        I = (rng.standard_normal(n) + 1j * rng.standard_normal(n)).astype(np.complex64)
        SR = np.repeat(I[None] / nb, nb, axis=0)
        S = SR + (0.004 * (rng.standard_normal((nb, n)) + 1j * rng.standard_normal((nb, n)))).astype(np.complex64)
        misura(S, SR, 0.016 * np.arange(nb) + 0.008, 0.016 * nb / 2, rk, min(nsim, 800)); sys.exit(0)

    p, x0, ok, meta = griglia_ovest_larga(0.0)
    assert meta["riga0"] == mj["riga0"] and meta["colonna0"] == mj["colonna0"] and list(reg.shape) == mj["forma"] and ok[corpo].all() and corpo[reg > 0].all()
    F = np.load(f"{DERIVATI}/faccia_ovL_r0p00.npz"); img = F["img"]
    assert np.array_equal(F["ok"], ok) and json.load(open(f"{DERIVATI}/faccia_ovL_r0p00.json"))["corr"] == CORR
    T = Tassello(TILE, "tile_1004"); Nj = T.z.shape[0]; forma = T.z.shape; tm = float(T.t.mean())

    if modo == "prepara":
        k = json.load(open(f"{DERIVATI}/finto_punto_piao.json")); k = complex(k["k_re"], k["k_im"])
        gc = p[corpo]; Ic = img[corpo].astype(np.complex128); rc_ = reg[corpo]
        celle = celle_necessarie(T, gc, slice(None), 24, CORR)
        print(f"corpo {len(gc)} pixel, celle {celle}, k = {k.real:.4f}{k.imag:+.4f}i (terreno), {Nj} impulsi, correzioni '{CORR}', processi {nproc}", flush=True)
        with Pool(nproc) as pool:
            t0 = time.time(); tagli = np.linspace(0, Nj, nproc * 4 + 1).astype(int)
            dY = np.concatenate(pool.map(lav_pro, [(gc, Ic / k, a, b, celle) for a, b in zip(tagli[:-1], tagli[1:])], chunksize=1))
            e = float((np.abs(dY) ** 2).sum())
            z = np.lib.format.open_memmap(F_FINTO, mode="w+", dtype=np.complex64, shape=forma); z[:, celle[0]:celle[1]] = dY; z.flush(); del z, dY
            print(f"proietta {time.time() - t0:.0f} s, energia del grezzo finto {e:.4g}; scritto {F_FINTO}", flush=True)
            t0 = time.time(); pezzi = a_pezzi(gc, nproc * 2)
            ris = pool.map(lav_bp, [(gc[i], F_FINTO) for i in pezzi], chunksize=1)
        IX = np.zeros(len(gc), np.complex128)
        for i, r in zip(pezzi, ris):
            IX[i] = r
        print(f"immagine a piena apertura del grezzo finto sul corpo: {time.time() - t0:.0f} s")
        out = {}
        print("   dove          pixel    guadagno             correlazione   residuo")
        for nome, m in [("corpo", np.ones(len(gc), bool)), ("interno", rc_ == 0)] + [(NOMI[q], rc_ == q) for q in (5, 6, 7, 8, 1, 2, 3, 4)] + [("N tutte", rc_ >= 5)]:
            g, rho, res = confronto(Ic[m], IX[m]); out[nome] = dict(pixel=int(m.sum()), g_re=g.real, g_im=g.imag, rho=rho, residuo=res)
            print(f"   {nome:10s} {int(m.sum()):7d}    {g.real:.4f}{g.imag:+.4f}i     {rho:.5f}      {100 * res:5.2f}%")
        json.dump(dict(celle=list(celle), k_re=k.real, k_im=k.imag, energia=e, maschere=hm, regioni=out), open(F_META, "w"), indent=1)
        print("criterio del paragrafo 23 (correlazione sul corpo >= 0,95): " + ("RISPETTATO" if out["corpo"]["rho"] >= 0.95 else "NON RISPETTATO: mi fermo"))

    elif modo in ("misura", "fine"):
        fm = json.load(open(F_META)); assert fm["maschere"] == hm
        gam = complex(fm["regioni"]["corpo"]["g_re"], fm["regioni"]["corpo"]["g_im"])
        assert fm["regioni"]["corpo"]["rho"] >= 0.95, "correlazione del finto sul corpo sotto 0,95: non si misura"
        sel = reg > 0; pts = p[sel]; rk = reg[sel]
        print(f"strisce: {len(pts)} pixel; serie finta divisa per il guadagno sul corpo {gam.real:.4f}{gam.imag:+.4f}i; processi {nproc}", flush=True)
        with Pool(nproc) as pool:
            t0 = time.time(); S, tb, coda = serie(pool, nproc, pts)
            t1 = time.time(); SR, _, _ = serie(pool, nproc, pts, dati=F_FINTO)
        SR /= np.complex64(gam)
        d = S.sum(axis=0) - img[sel]
        print(f"serie vera {t1 - t0:.0f} s, serie finta {time.time() - t1:.0f} s; {S.shape[0]} blocchi da 16 impulsi, coda scartata {coda} impulsi; "
              f"somma dei blocchi contro l'immagine a piena apertura: scarto {np.linalg.norm(d) / np.linalg.norm(img[sel]):.2e}", flush=True)
        misura(S, SR, tb, tm, rk, nsim)
