"""Passo 2x: bersaglio finto su una regione sola, col vicino fermo. Solo sul TERRENO (finestra piao, paragrafo 14).

Mai la piramide: usa il tassello e la funzione punti() di passo2w_diretto.py (rifiuta cheope, chefren, micerino, srp e
ogni finestra a meno di 250 m dal centro di Cheope). Sul terreno la banda 2,0-2,6 Hz e' permessa dal protocollo.

prepara: serie a blocchi S della finestra dal grezzo vero e immagine I = somma dei blocchi. Per le fasce A, B, C
         (righe 0-399, 400-799, 800-1199 della finestra, tutte le colonne) il grezzo finto proietta(I * 1_X / k), messo
         in un file a parte, e la sua serie a blocchi S_X / GAMMA. Stampa quanto l'immagine di S_X somiglia a I dentro X
         e quanta energia esce da X.
misura:  regione in moto R (B, A+B, A+B+C) e pesi uniformi su G (B, A+B, A+B+C); 100 um, psi 40 gradi, a 2,0 2,3 2,6
         3,3 4,7 7,3 Hz. Il bersaglio e' messo sui blocchi: s'_b = s_b + (m_b - 1) s^R_b, m_b = exp(i beta sin(...)).
         Risposta misurata (V' - V0 a +f0 e -f0) contro il primo ordine (beta/2)(a - rho) e contro la legge dei bordi.
         Fondo |V0| con gli stessi pesi e rumore in micron per passo di frequenza.
impulsi: il bersaglio messo impulso per impulso nel grezzo SOMMATO (grezzo vero piu' (exp(i theta_j) - 1) Y_R / GAMMA),
         serie di quel grezzo, confronto con la scorciatoia sui blocchi. Fatto per B a 2,3 Hz e per A+B+C a 7,3 Hz.
         La colonna "vera" di misura porta la scorciatoia al bersaglio impulso per impulso: sinc * a - (a - d) / sinc.
Uso: passo2x_regione.py prepara|misura [processi]   oppure   impulsi processi [frequenza] [fasce in moto, es. B, AB, ABC]
"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from bp import *
from slcgeo import *
from passo2w_diretto import NOME, R0, C0, HR, HC, QUOTA, CORR, VIETATI, punti, diretto, scrivi
from passo2v_serie import BANDA, CONTROLLO, UM, storia, trasf, spostata

assert NOME not in VIETATI
GAMMA = 1.1824                                   # diretto_2w_regione.log: guadagno di retroproietta(proietta(I / k))
FASCE = {"A": (0, 400), "B": (400, 800), "C": (800, 1200)}
REGIONI = (("B", "B"), ("A+B", "AB"), ("A+B+C", "ABC"))
FREQ = (2.0, 2.3, 2.6, 3.3, 4.7, 7.3)
AMP, PSI = 100.0, np.radians(40.0)
F_SERIE = lambda x: f"{DERIVATI}/serie_piao_{x}.npy"
F_FINTO = lambda x: f"{DERIVATI}/finto_piao_{x}.npy"


def lav_serie(a):
    pts, dati, pesi = a
    return retroproietta_serie(Tassello(NOME, "tile_1004", dati=dati), pts, nb=16, corr=CORR, pesi=pesi)


def serie(pool, nproc, pts, dati=None, pesi=None):
    ordine = np.argsort(ecef_to_rc(pts)[:, 1], kind="stable")       # stessi pezzi contigui in distanza di passo2v_serie
    pezzi = np.array_split(ordine, nproc * 2)
    ris = pool.map(lav_serie, [(pts[i], dati, pesi) for i in pezzi], chunksize=1)
    S = np.zeros((ris[0][0].shape[0], len(pts)), np.complex64)
    for i, r in zip(pezzi, ris):
        S[:, i] = r[0]
    return S, ris[0][1]


def griglia():
    rr, cc = np.meshgrid(np.arange(R0 - HR, R0 + HR), np.arange(C0 - HC, C0 + HC), indexing="ij")
    return punti(rr, cc), (rr - (R0 - HR)).ravel()


def maschera(riga, nomi):
    m = np.zeros(len(riga), bool)
    for x in nomi:
        m |= (riga >= FASCE[x][0]) & (riga < FASCE[x][1])
    return m


if __name__ == "__main__":
    modo = sys.argv[1]; nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    T = Tassello(NOME, "tile_1004"); Nj = T.z.shape[0]; tm = float(T.t.mean()); forma = T.z.shape
    k = json.load(open(f"{DERIVATI}/finto_punto_piao.json")); k = complex(k["k_re"], k["k_im"])
    g, riga = griglia()
    celle = celle_necessarie(T, g, slice(None), 24, CORR)
    beta = AMP / UM
    c64 = lambda x: np.asarray(x, np.complex64)

    if modo == "prepara":
        print(f"== prepara: finestra piao, {len(g)} punti, celle {celle}, k = {k.real:.4f}{k.imag:+.4f}i, GAMMA = {GAMMA}", flush=True)
        with Pool(nproc) as pool:
            t0 = time.time(); S, tb = serie(pool, nproc, g); I = S.sum(axis=0)
            print(f"serie vera: {S.shape[0]} blocchi, {time.time() - t0:.0f} s; intensita' media {np.mean(np.abs(I) ** 2):.4g}", flush=True)
            np.save(F_SERIE("vera"), S); np.save(f"{DERIVATI}/serie_piao_tb.npy", tb); del S
            tot = np.zeros(len(g), np.complex128)
            for x in FASCE:
                m = maschera(riga, x)
                t0 = time.time(); dY = diretto(pool, nproc, g[m], I[m] / k, celle, Nj)
                e = float((np.abs(dY) ** 2).sum()); scrivi(F_FINTO(x), forma, dY, *celle); del dY
                t1 = time.time(); SX, _ = serie(pool, nproc, g, dati=F_FINTO(x)); SX /= GAMMA
                IX = SX.sum(axis=0).astype(np.complex128); tot += IX
                a_, b_ = I[m].astype(np.complex128), IX[m]
                gam = np.vdot(a_, b_) / np.vdot(a_, a_); rho = abs(np.vdot(a_, b_)) / np.sqrt(np.vdot(a_, a_).real * np.vdot(b_, b_).real)
                fuori = float((np.abs(IX[~m]) ** 2).sum()) / float((np.abs(IX) ** 2).sum())
                print(f"fascia {x} (righe {FASCE[x][0]}-{FASCE[x][1] - 1}, {int(m.sum())} punti): proietta {t1 - t0:.0f} s, energia del grezzo finto {e:.4g}; serie {time.time() - t1:.0f} s; "
                      f"dentro la fascia guadagno {gam.real:.4f}{gam.imag:+.4f}i, correlazione {rho:.5f}, residuo {100 * np.linalg.norm(b_ - gam * a_) / np.linalg.norm(gam * a_):.2f}%; "
                      f"energia dell'immagine finta fuori dalla fascia {100 * fuori:.2f}%", flush=True)
                np.save(F_SERIE(x), SX); del SX
            a_ = I.astype(np.complex128); gam = np.vdot(a_, tot) / np.vdot(a_, a_)
            print(f"somma delle tre fasce contro I: guadagno {gam.real:.4f}{gam.imag:+.4f}i, correlazione {abs(np.vdot(a_, tot)) / np.sqrt(np.vdot(a_, a_).real * np.vdot(tot, tot).real):.5f}, "
                  f"residuo {100 * np.linalg.norm(tot - gam * a_) / np.linalg.norm(gam * a_):.2f}%")

    elif modo == "misura":
        t0 = time.time()
        S = np.load(F_SERIE("vera")); SX = {x: np.load(F_SERIE(x)) for x in FASCE}; tb = np.load(f"{DERIVATI}/serie_piao_tb.npy")
        I = S.sum(axis=0); ts = (tb - tm)
        print(f"== misura: serie caricate in {time.time() - t0:.0f} s; {S.shape[0]} blocchi, {S.shape[1]} punti; bersaglio {AMP:g} um (beta {beta:.5f} rad), psi {np.degrees(PSI):.0f} gradi, sui blocchi", flush=True)
        df = 1.0 / (len(tb) * (tb[1] - tb[0]))
        kk = np.arange(1, int(8.0 / df) + 1); f = np.concatenate([-kk[::-1] * df, kk * df])
        lontano = np.all(np.abs(np.abs(f)[:, None] - np.array([2.0, 4.0, 6.0, 8.0])[None]) > 0.06, axis=1)
        sel = lambda a, b: lontano & (np.abs(f) >= a) & (np.abs(f) <= b)
        banda_di = lambda f0: BANDA if f0 < 3.0 else [c for c in CONTROLLO if c[0] <= f0 <= c[1]][0]
        dfa = float(np.abs(np.gradient(T.f_az, T.t)).mean()); Td = float(T.t[-1] - T.t[0]); cella = C * DTAU / 2
        vm = lambda nomi, c: sum(c64(c) @ SX[x] for x in nomi)          # (pesi sui blocchi) -> immagine della regione
        mv = lambda nomi, w: sum(SX[x] @ c64(w) for x in nomi)          # (pesi sui punti) -> storia della regione
        ep = {f0: np.exp(2j * np.pi * f0 * ts) for f0 in FREQ}
        U = {f0: (c64(np.conj(ep[f0])) @ S, c64(ep[f0]) @ S) for f0 in FREQ}        # immagine vera spostata: pesi e^-iwt, e^+iwt
        for etR, R in REGIONI:
            IR = vm(R, np.ones(len(tb)))
            Q = {f0: vm(R, np.conj(ep[f0])) for f0 in FREQ}; P = {f0: vm(R, ep[f0]) for f0 in FREQ}
            Q2 = {f0: vm(R, np.conj(ep[f0]) ** 2) for f0 in FREQ}; P2 = {f0: vm(R, ep[f0] ** 2) for f0 in FREQ}
            LR = sum(FASCE[x][1] - FASCE[x][0] for x in R)
            for etG, G in REGIONI:
                gw = maschera(riga, G).astype(np.float32); N = float((gw * np.abs(I) ** 2).sum())
                v0 = storia(S, I, gw); V0 = trasf(v0, tb, tm, f)
                rms = lambda b: float(np.sqrt(np.mean(np.abs(V0[sel(*b)]) ** 2)))
                a = complex((gw * np.conj(I) * IR).sum()) / N
                print(f"\n-- in moto {etR} ({LR} righe), pesi uniformi su {etG} ({int(gw.sum())} punti): a = {a.real:.4f}{a.imag:+.4f}i; fondo |V0| efficace: banda {rms(BANDA):.3e}; controllo "
                      + "; ".join(f"{c[0]}-{c[1]} {rms(c):.3e}" for c in CONTROLLO), flush=True)
                print("   f0    righe  bordi    |d+|   fase   |d-|   fase   a-rho+  a-rho-  propria+ propria-  incr+  incr-  scarto+ scarto-  rumore um   sinc    vera+   vera-  rumore vero um")
                for f0 in FREQ:
                    m = np.exp(1j * beta * np.sin(2 * np.pi * f0 * ts + PSI))
                    I1 = I + vm(R, m - 1)
                    w = gw * np.conj(I1); N1 = float((gw * np.abs(I1) ** 2).sum())
                    v1 = (S @ c64(w) + (m - 1) * mv(R, w)) / N1
                    d = trasf(v1, tb, tm, [f0, -f0]) - trasf(v0, tb, tm, [f0, -f0])
                    Up, Um = U[f0]
                    s_ = lambda x, y: complex((gw * np.conj(x) * y).sum()) / N
                    rp, rm_ = s_(Q[f0], Up), s_(P[f0], Um)
                    op, om = s_(Q[f0], Q[f0]).real, s_(P[f0], P[f0]).real
                    cp = s_(P[f0], Up) - s_(I, Q2[f0]); cm = s_(I, P2[f0]) - s_(Q[f0], Um)
                    prp = 0.5 * beta * (np.exp(1j * PSI) * (a - rp) + np.exp(-1j * PSI) * cp)
                    prm = 0.5 * beta * (-np.exp(-1j * PSI) * (a - rm_) + np.exp(1j * PSI) * cm)
                    dp, dm = d[0] / (0.5 * beta * np.exp(1j * PSI)), d[1] / (-0.5 * beta * np.exp(-1j * PSI))
                    D = f0 / dfa; h = f0 * Td * LAM_EFF / 8 / cella          # righe di spostamento, media di |scarto| in celle
                    bordi = 1 - (1 - min(D / LR, 1.0)) * (1 - h / (2 * HC)) if R == G else np.nan
                    ris = max(abs(dp), abs(dm))
                    sc = float(np.sinc(f0 * (tb[1] - tb[0])))                # media di exp(i w t) sul blocco di 16 impulsi
                    tp_, tn_ = sc * a - (a - dp) / sc, sc * a - (a - dm) / sc    # risposta col bersaglio impulso per impulso (conto mio, provato in impulsi)
                    risv = max(abs(tp_), abs(tn_))
                    print(f"   {f0:3.1f}  {D:6.1f}  {bordi:6.4f}  {abs(dp):6.4f} {np.degrees(np.angle(dp)):+6.1f}  {abs(dm):6.4f} {np.degrees(np.angle(dm)):+6.1f}  {abs(a - rp):6.4f}  {abs(a - rm_):6.4f}"
                          f"   {a.real - op:+7.4f} {a.real - om:+7.4f}  {abs(cp):6.4f} {abs(cm):6.4f}  {abs(d[0] - prp) / max(abs(prp), 1e-30):7.4f} {abs(d[1] - prm) / max(abs(prm), 1e-30):7.4f}"
                          f"  {2 * rms(banda_di(f0)) * UM / max(ris, 1e-9):8.1f}   {sc:6.4f}  {abs(tp_):6.4f}  {abs(tn_):6.4f}  {2 * rms(banda_di(f0)) * UM / max(risv, 1e-9):8.1f}", flush=True)
        print("\ncolonne: righe = spostamento medio della copia; bordi = 1 - (1 - righe/L)(1 - scarto medio in celle/128), solo se pesi = regione in moto;"
              "\n|d+|, |d-| = risposta misurata divisa per beta/2 (fase rispetto all'atteso); a-rho = primo ordine completo; propria = a meno l'energia della copia della regione sotto i pesi;"
              "\nincr = termine incrociato; scarto = |misurato - primo ordine| / |primo ordine|; rumore = 2 * fondo efficace della banda di f0 * lambda/4pi / risposta migliore dei due lati;"
              "\nvera = sinc * a - (a - d) / sinc: la risposta col bersaglio messo impulso per impulso invece che sui blocchi; rumore vero = lo stesso con la risposta vera.")

    elif modo == "impulsi":
        f0 = float(sys.argv[3]) if len(sys.argv) > 3 else 2.3; R = sys.argv[4] if len(sys.argv) > 4 else "B"
        assert f0 in FREQ and all(x in FASCE for x in R)
        tb = np.load(f"{DERIVATI}/serie_piao_tb.npy"); ts = tb - tm
        theta = beta * np.sin(2 * np.pi * f0 * (T.t - tm) + PSI)
        f_ = f"{DERIVATI}/finto_piao_somma_{R}_{str(f0).replace('.', 'p')}.npy"
        t0 = time.time()
        z = np.lib.format.open_memmap(f_, mode="w+", dtype=np.complex64, shape=forma)
        YR = [np.load(F_FINTO(x), mmap_mode="r") for x in R]
        for a_ in range(0, Nj, 2000):
            blocco = np.array(T.z[a_:a_ + 2000])
            y = sum(np.asarray(Y[a_:a_ + 2000, celle[0]:celle[1]]) for Y in YR)
            blocco[:, celle[0]:celle[1]] += ((np.exp(1j * theta[a_:a_ + 2000]) - 1)[:, None] * y / GAMMA).astype(np.complex64)
            z[a_:a_ + 2000] = blocco
        z.flush(); del z, YR
        print(f"== impulsi: grezzo sommato scritto in {time.time() - t0:.0f} s ({f_}); in moto {R}, {f0} Hz, {AMP:g} um, psi {np.degrees(PSI):.0f} gradi", flush=True)
        with Pool(nproc) as pool:
            t0 = time.time(); S1, _ = serie(pool, nproc, g, dati=f_)
        print(f"serie del grezzo sommato: {time.time() - t0:.0f} s", flush=True)
        S = np.load(F_SERIE("vera")); I = S.sum(axis=0)
        SR = np.load(F_SERIE(R[0]))
        for x in R[1:]:
            SR += np.load(F_SERIE(x))
        m = c64(np.exp(1j * beta * np.sin(2 * np.pi * f0 * ts + PSI)))
        num = den = 0.0                                               # a pezzi, senza tenere in memoria la serie della scorciatoia
        for a_ in range(0, len(tb), 128):
            sl = slice(a_, a_ + 128); bers = (m[sl] - 1)[:, None] * SR[sl]          # bersaglio della scorciatoia sui blocchi
            diff = S1[sl] - S[sl]
            den += float(np.vdot(diff, diff).real); diff -= bers; num += float(np.vdot(diff, diff).real)
        num, den = np.sqrt(num), np.sqrt(den)
        print(f"norma di (serie sommata - serie vera) = {den:.4g}; scarto dalla scorciatoia sui blocchi {num:.4g} ({100 * num / den:.2f}% del bersaglio)")
        Ib = I + (m - 1) @ SR                                         # immagine della scorciatoia
        I1 = S1.sum(axis=0)
        print(f"immagini: |I1 - Ib| / |I1 - I| = {100 * np.linalg.norm(I1 - Ib) / np.linalg.norm(I1 - I):.2f}%")
        for etG, G in REGIONI:
            gw = maschera(riga, G).astype(np.float32)
            V0 = trasf(storia(S, I, gw), tb, tm, [f0, -f0])
            ap, am = trasf(storia(S1, I1, gw), tb, tm, [f0, -f0]) - V0
            w = c64(gw * np.conj(Ib)); vb = (S @ w + (m - 1) * (SR @ w)) / float((gw * np.abs(Ib) ** 2).sum())
            bp_, bm = trasf(vb, tb, tm, [f0, -f0]) - V0
            print(f"   pesi su {etG}: risposta/(beta/2) impulso per impulso {abs(ap) / (0.5 * beta):.4f} / {abs(am) / (0.5 * beta):.4f}; sui blocchi {abs(bp_) / (0.5 * beta):.4f} / {abs(bm) / (0.5 * beta):.4f}; "
                  f"rapporto {abs(ap / bp_):.4f} / {abs(am / bm):.4f}, fase {np.degrees(np.angle(ap / bp_)):+.2f} / {np.degrees(np.angle(am / bm)):+.2f} gradi")
