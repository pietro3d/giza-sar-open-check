"""Passo 2z, punto singolo: il «punto singolo aggiunto al grezzo» del protocollo, solo sul TERRENO (finestra piao).
Disegno nel paragrafo 21 di PASSO2_CATENA.md, previsione in punto_2z_previsione.txt: scritti prima di questo script.

Mai la piramide: tassello, finestra e guardia sono quelli di passo2w_diretto.py (rifiuta cheope, chefren, micerino,
srp e ogni punto a meno di 250 m dal centro di Cheope). Sul terreno la banda 2,0-2,6 Hz e' permessa dal protocollo.

prepara: per ognuna delle 13 strisce da 90 righe un punto di valore 1 al centro (riga 90k + 45, colonna 64 della
         finestra), messo nel grezzo con proietta in un file a parte, senza il dato vero; poi la sua serie a blocchi P
         sui 11.520 punti della sua striscia. Per la striscia centrale anche la serie col moto messo impulso per
         impulso (2,3 Hz, 100 e 4.570 um, psi 40 gradi).
misura:  non legge campioni del grezzo, solo le serie a blocchi su disco. S' = S + A m_b P, A dal rapporto fra punto e
         terreno (SCR = |A k|^2 / 3.643, da 10 a 60 dB), m_b = exp(i beta d(t_b)). Due stimatori: striscia 90 x 128 a
         pesi uniformi, riquadro 5 x 5 attorno al punto. Media tolta, P e M nella banda primaria, sigma dalle bande di
         controllo col bersaglio dentro, soglie gaussiane pG e kG ricalcolate (stesso seme di passo2z_stretta.py).
         Bersagli: sinusoide a 2,3 e 2,6 Hz in 20 fasi; rumore a banda stretta a 2,3 2,6 2,0 Hz, Q 20 10 5, le stesse
         20 realizzazioni di passo2z_stretta.py. Controllo senza moto (punto fermo) a ogni SCR.
Uso: passo2z_punto.py prepara [processi, default 24]   oppure   passo2z_punto.py misura [processi, default 13]
"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from bp import *
from slcgeo import *
from passo2w_diretto import NOME, R0, C0, HR, HC, CORR, VIETATI, punti, scrivi
from passo2x_regione import F_SERIE, griglia, serie
from passo2v_serie import CONTROLLO, UM

assert NOME not in VIETATI
LS, NSTR = 90, 13
NRF, NCF = 2 * HR, 2 * HC
PRIMARIA = (2.06, 2.60)
AMPIEZZE = (5000.0, 3000.0, 2000.0, 1000.0, 700.0, 500.0, 400.0, 300.0, 250.0, 200.0, 150.0, 100.0, 30.0, 10.0, 3.0, 1.0, 0.3, 0.1, 0.03)
SCR_DB = (10, 20, 30, 40, 50, 60)
IMEDIA = 3643.0                                   # intensita' media della finestra, regione_2x_prepara.log
FASI = np.radians(np.arange(0, 360, 18))
FREQ_S = (2.3, 2.6); FREQ_B = (2.3, 2.6, 2.0); QS = (20, 10, 5); NREAL = 20
PSI = np.radians(40.0)
IMPULSI = (100.0, 4570.0); F_IMP = 2.3; K_IMP = 6
STIM = ("striscia", "riquadro")
F_PUNTO = lambda k: f"{DERIVATI}/finto_punto_piao_s{k:02d}.npy"
F_SP = f"{DERIVATI}/serie_piao_punto.npy"
F_SI = lambda a: f"{DERIVATI}/serie_piao_punto_imp_{a:g}.npy"
fetta = lambda r0: slice(r0 * NCF, (r0 + LS) * NCF)
RPT, CPT = LS // 2, HC                            # riga e colonna del punto dentro la striscia: 45, 64
RIQ = np.array([r * NCF + c for r in range(RPT - 2, RPT + 3) for c in range(CPT - 2, CPT + 3)])
c64 = lambda x: np.asarray(x, np.complex64)
c128 = lambda x: np.asarray(x, np.complex128)


def spettri(v):
    """v: (blocchi, n) gia' senza media. Per lato +1 e -1: (sigma, M, P), ognuno lungo n."""
    out = {}
    for s in (+1, -1):
        A = np.abs(E_[s] @ v); s2 = np.mean(A[ctrl] ** 2, axis=0)
        out[s] = (np.sqrt(s2), A[prim].max(axis=0) / np.sqrt(s2), np.mean(A[prim] ** 2, axis=0) / s2)
    return out


def lavora(k):
    """Una striscia: fondo senza punto, controllo senza moto, conteggi per bersaglio, ampiezza, SCR, stimatore e lato."""
    t0 = time.time()
    Sk = np.ascontiguousarray(S_[:, fetta(k * LS)]); Pk = np.ascontiguousarray(PP_[k]); PkH = np.ascontiguousarray(Pk.conj().T)
    I = Sk.sum(axis=0); IP = c128(Pk.sum(axis=0))
    r = dict(k=k, guadagno=complex(IP[RPT * NCF + CPT]), massimo=int(np.abs(IP).argmax()), e_striscia=float((np.abs(IP) ** 2).sum()),
             e_riquadro=float((np.abs(IP[RIQ]) ** 2).sum()), i_striscia=float(np.mean(np.abs(c128(I)) ** 2)), i_riquadro=float(np.mean(np.abs(c128(I[RIQ])) ** 2)))
    v0 = c128((Sk @ np.conj(I)) / float((np.abs(I) ** 2).sum())); v0 -= v0.mean()        # come passo2z_stretta.py media
    sp = spettri(v0[:, None]); r["base"] = np.array([[x[0] for x in sp[s]] for s in (+1, -1)])
    est = []
    for idx in (None, RIQ):
        Sx, Px, Ix = (Sk, Pk, I) if idx is None else (np.ascontiguousarray(Sk[:, idx]), np.ascontiguousarray(Pk[:, idx]), np.ascontiguousarray(I[idx]))
        Ic = np.conj(Ix)
        est.append(dict(S=Sx, P=Px, I=c128(Ix), SI=c128(Sx @ Ic), PI=c128(Px @ Ic), nI=float((np.abs(c128(Ix)) ** 2).sum()), idx=idx))

    def lotto(Mm):
        """Mm (blocchi, n): moto sui blocchi. v senza media per stimatore e per SCR, dalla formula riordinata:
        num = S conj(I) + A S Qc + A m (P conj(I)) + A^2 m (P Qc), den = |I|^2 + 2 A Re(I Qc) + A^2 |Qc|^2, Qc = conj(m P)."""
        Qc = PkH @ c64(np.conj(Mm)); out = {}
        for ie, e in enumerate(est):
            q = Qc if e["idx"] is None else np.ascontiguousarray(Qc[e["idx"]])
            SQ = c128(e["S"] @ q); PQ = c128(e["P"] @ q); q2 = c128(q)
            IQ = e["I"] @ q2; nQ = (np.abs(q2) ** 2).sum(axis=0)
            for i, A in enumerate(ASCR):
                v = (e["SI"][:, None] + A * SQ + A * Mm * e["PI"][:, None] + A * A * Mm * PQ) / (e["nI"] + 2 * A * IQ.real + A * A * nQ)
                out[ie, i] = v - v.mean(axis=0)
        return out

    nS = len(ASCR)
    # controllo senza moto
    fer = lotto(np.ones((nb, 1), np.complex128)); ferma = np.zeros((nS, 2, 2, 3))
    for (ie, i), v in fer.items():
        sp = spettri(v)
        for il, s in enumerate((+1, -1)):
            ferma[i, ie, il] = [x[0] for x in sp[s]]
    r["ferma"] = ferma
    # risposta a 100 um, 2,3 Hz, psi 40 gradi: riga a +f0 e -f0 meno quella del punto fermo, divisa per l'attesa a risposta 1
    beta = 100.0 / UM; ef = {+1: np.exp(-2j * np.pi * 2.3 * ts), -1: np.exp(+2j * np.pi * 2.3 * ts)}
    att = {+1: 0.5 * beta * np.exp(1j * PSI), -1: -0.5 * beta * np.exp(-1j * PSI)}
    mo = lotto(np.exp(1j * beta * np.sin(2 * np.pi * 2.3 * ts + PSI))[:, None]); risp = np.zeros((nS, 2, 2), np.complex128)
    for (ie, i), v in mo.items():
        for il, s in enumerate((+1, -1)):
            risp[i, ie, il] = (ef[s] @ (v[:, 0] - fer[ie, i][:, 0])) / att[s]
    r["risposta"] = risp
    # bersagli
    nT, nA = len(FORME), len(AMPIEZZE)
    conta = np.zeros((nT, nA, nS, 2, 2, 2), np.int16); medP = np.zeros((nT, nA, nS, 2, 2)); medM = np.zeros_like(medP); sig = np.zeros_like(medP)
    for it, (_, Gt, scala) in enumerate(FORME):
        for ia, amp in enumerate(AMPIEZZE):
            for (ie, i), v in lotto(np.exp(1j * (amp * scala / UM) * Gt)).items():
                sp = spettri(v)
                for il, s in enumerate((+1, -1)):
                    sg, M, P_ = sp[s]
                    conta[it, ia, i, ie, il] = (int((P_ > pG).sum()), int((M > kG).sum()))
                    medP[it, ia, i, ie, il] = np.median(P_); medM[it, ia, i, ie, il] = np.median(M); sig[it, ia, i, ie, il] = sg.mean()
    r.update(conta=conta, medP=medP, medM=medM, sig=sig)

    def lettera(B, A):
        """Conto alla lettera in doppia precisione: S' = S + A B costruita per intero. v senza media, striscia e riquadro."""
        X = c128(B); X *= A; X += Sk
        I1 = X.sum(axis=0); vs = X @ np.conj(I1) / float((np.abs(I1) ** 2).sum())
        Xr = X[:, RIQ]; I1r = I1[RIQ]; vr = Xr @ np.conj(I1r) / float((np.abs(I1r) ** 2).sum())
        return vs - vs.mean(), vr - vr.mean()

    # formula riordinata contro il conto alla lettera: sinusoide 2,3 Hz, fase 54 gradi, 300 um, a 30 e 60 dB
    m = np.exp(1j * (300.0 / UM) * FORME[0][1][:, 3]); vf = lotto(m[:, None]); let = np.zeros((2, 2))
    for n_, i in enumerate((2, 5)):
        vl = lettera(c64(m)[:, None] * Pk, ASCR[i])
        for ie in (0, 1):
            d = vl[ie] - vf[ie, i][:, 0]; sp = spettri(vf[ie, i])
            let[n_, ie] = max(float(np.abs(E_[s] @ d).max() / sp[s][0][0]) for s in (+1, -1))
    r["lettera"] = let
    # moto impulso per impulso contro moto sui blocchi (solo la striscia centrale)
    if k == K_IMP:
        imp = {}
        ef = {+1: np.exp(-2j * np.pi * F_IMP * ts), -1: np.exp(+2j * np.pi * F_IMP * ts)}
        for a in IMPULSI:
            Pi = np.load(F_SI(a)); m = np.exp(1j * (a / UM) * np.sin(2 * np.pi * F_IMP * ts + PSI)); Pb = c64(m)[:, None] * Pk
            d = dict(norma=float(np.linalg.norm(Pi - Pb) / np.linalg.norm(Pi - Pk)))
            Ii = c128(Pi.sum(axis=0)); vi = c128(Pi @ c64(np.conj(Ii))) / float((np.abs(Ii) ** 2).sum())
            Ib = c128(Pb.sum(axis=0)); vb = c128(Pb @ c64(np.conj(Ib))) / float((np.abs(Ib) ** 2).sum())
            d["solo"] = [complex((ef[s] @ vi) / (ef[s] @ vb)) for s in (+1, -1)]
            for i in (3, 5):
                vi_, vb_, vs_ = lettera(Pi, ASCR[i]), lettera(Pb, ASCR[i]), lettera(Pk, ASCR[i])
                d[i] = [[complex((ef[s] @ (vi_[ie] - vs_[ie])) / (ef[s] @ (vb_[ie] - vs_[ie]))) for s in (+1, -1)] for ie in (0, 1)]
            imp[a] = d
        r["impulsi"] = imp
    r["tempo"] = time.time() - t0
    return r


def soglia(c):
    """c: conteggi su 20 per le ampiezze dalla piu' grande in giu'. L'ampiezza piu' piccola finche' regge 19 su 20."""
    ok = None
    for amp, x in zip(AMPIEZZE, c):
        if x >= 19:
            ok = amp
        else:
            break
    return ok


if __name__ == "__main__":
    modo = sys.argv[1]
    T = Tassello(NOME, "tile_1004"); Nj = T.z.shape[0]; tm = float(T.t.mean()); forma = T.z.shape
    kj = json.load(open(f"{DERIVATI}/finto_punto_piao.json")); k0 = complex(kj["k_re"], kj["k_im"])
    tb = np.load(f"{DERIVATI}/serie_piao_tb.npy"); ts = tb - tm; nb = len(tb)
    ASCR = [float(np.sqrt(10 ** (x / 10) * IMEDIA) / abs(k0)) for x in SCR_DB]

    if modo == "prepara":
        nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 24
        g, riga = griglia()
        assert np.array_equal(riga, np.repeat(np.arange(NRF), NCF)), "i punti non sono in ordine di riga"
        celle = celle_necessarie(T, g, slice(None), 24, CORR)
        print(f"== prepara: 13 punti finti di valore 1, uno per striscia (riga 90k + {RPT}, colonna {CPT} della finestra piao); celle {celle}; "
              f"k di riferimento {abs(k0):.4f} (finto_punto_piao.json)", flush=True)
        out = np.lib.format.open_memmap(F_SP, mode="w+", dtype=np.complex64, shape=(NSTR, nb, LS * NCF))
        print("   k   riga del tassello   proietta s   scrive s   serie s   guadagno (modulo, fase gradi)   massimo a riga, colonna dal punto   energia striscia / |k|^2   riquadro 5x5 / |k|^2")
        with Pool(nproc) as pool:
            for k in range(NSTR):
                rk = R0 - HR + k * LS + RPT; p = punti([rk], [C0]); pts = g[fetta(k * LS)]
                assert np.allclose(pts[RPT * NCF + CPT], p[0]), "il punto non cade sul nodo previsto della striscia"
                t0 = time.time(); dY, c0, c1 = proietta(T, p, [1.0], celle=celle, corr=CORR); t1 = time.time()
                scrivi(F_PUNTO(k), forma, dY, c0, c1); del dY; t2 = time.time()
                Pk, tbk = serie(pool, nproc, pts, dati=F_PUNTO(k)); t3 = time.time()
                assert Pk.shape == (nb, LS * NCF) and np.allclose(tbk, tb), "blocchi diversi dalla serie vera"
                out[k] = Pk
                IP = c128(Pk.sum(axis=0)); gk = IP[RPT * NCF + CPT]; im = divmod(int(np.abs(IP).argmax()), NCF)
                print(f"  {k:2d}        {rk}            {t1 - t0:5.1f}      {t2 - t1:5.1f}     {t3 - t2:5.1f}       {abs(gk):.4f}  {np.degrees(np.angle(gk)):+.3f}                    {im[0] - RPT:+d}, {im[1] - CPT:+d}"
                      f"                         {(np.abs(IP) ** 2).sum() / abs(k0) ** 2:.4f}                {(np.abs(IP[RIQ]) ** 2).sum() / abs(k0) ** 2:.4f}", flush=True)
                if k == K_IMP:
                    for a in IMPULSI:
                        t0 = time.time()
                        W = np.exp(1j * (a / UM) * np.sin(2 * np.pi * F_IMP * (T.t - tm) + PSI))
                        Pi, _ = serie(pool, nproc, pts, dati=F_PUNTO(k), pesi=W); np.save(F_SI(a), Pi)
                        print(f"      striscia {k}: serie col moto impulso per impulso, {F_IMP} Hz, {a:g} um, psi {np.degrees(PSI):.0f} gradi: {time.time() - t0:.0f} s", flush=True)
        out.flush(); del out
        print("fatto")

    elif modo == "misura":
        nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 13
        NSIM = 16000
        t0 = time.time()
        _, riga = griglia()
        assert np.array_equal(riga, np.repeat(np.arange(NRF), NCF)), "i punti non sono in ordine di riga"
        dtb = float(np.diff(tb).mean()); irr = float(np.abs(np.diff(tb) / dtb - 1).max())
        assert irr < 1e-4, "blocchi non equispaziati"
        df = 1.0 / (nb * dtb); passo = df / 4
        fp = np.arange(int(np.ceil(1.90 / passo)), int(8.0 / passo) + 1) * passo
        E_ = {+1: np.exp(-2j * np.pi * np.outer(fp, ts)), -1: np.exp(+2j * np.pi * np.outer(fp, ts))}
        in_b = lambda b: (fp >= b[0] - 1e-9) & (fp <= b[1] + 1e-9)
        ctrl = np.zeros(len(fp), bool)
        for c in CONTROLLO:
            ctrl |= in_b(c)
        prim = in_b(PRIMARIA)
        print(f"== punto singolo sul terreno (finestra piao), media tolta: {nb} blocchi, T = {nb * dtb:.3f} s, passo naturale {df:.5f} Hz, griglia {passo:.5f} Hz; "
              f"banda primaria {int(prim.sum())} punti, controllo {int(ctrl.sum())}", flush=True)
        print("   SCR dB e ampiezza A del punto: " + ", ".join(f"{x} dB {a:.3f}" for x, a in zip(SCR_DB, ASCR)) + f"   (|k| = {abs(k0):.4f}, intensita' media dichiarata {IMEDIA:g})")

        # fondo gaussiano, stesso seme e stesso ordine di passo2z_stretta.py con media tolta
        rng = np.random.default_rng(20261112); gM, gP = [], []
        for _ in range(NSIM // 400):
            v = (rng.standard_normal((nb, 200)) + 1j * rng.standard_normal((nb, 200))) / np.sqrt(2); v = v - v.mean(axis=0)
            sp = spettri(v)
            for s in (+1, -1):
                gM.append(sp[s][1]); gP.append(sp[s][2])
        gM = np.concatenate(gM); gP = np.concatenate(gP)
        kG, pG = float(np.percentile(gM, 99)), float(np.percentile(gP, 99))
        print(f"fondo gaussiano ({len(gM)} spettri): kG = {kG:.3f}, pG = {pG:.3f}   (stretta_2z_media.log: 2.947 e 1.680)", flush=True)
        assert abs(kG - 2.947) < 2e-3 and abs(pG - 1.680) < 2e-3, "le soglie gaussiane non tornano"

        # forme del moto: sinusoidi (picco 1) e rumore a banda stretta (efficace 1, scala 1/radice di 2), come passo2z_stretta.py
        fk = np.arange(0.05, 12.0, df / 8); EK = np.exp(2j * np.pi * np.outer(ts, fk))
        FORME = [(f"sinusoide {f0}", np.stack([np.sin(2 * np.pi * f0 * ts + psi) for psi in FASI], axis=1), 1.0) for f0 in FREQ_S]
        for f0 in FREQ_B:
            for Q in QS:
                rr = np.random.default_rng(int(round(f0 * 1000)) * 100 + Q); H = 1.0 / (f0 ** 2 - fk ** 2 + 1j * f0 * fk / Q); out = []
                for _ in range(NREAL):
                    c = (rr.standard_normal(len(fk)) + 1j * rr.standard_normal(len(fk)))
                    d = (EK @ (c * H)).real; d -= d.mean(); d /= np.sqrt(np.mean(d ** 2)); out.append(d)
                FORME.append((f"rumore {f0} Q{Q}", np.array(out).T.copy(), 1.0 / np.sqrt(2)))
        del EK
        S_ = np.load(F_SERIE("vera")); PP_ = np.load(F_SP, mmap_mode="r")
        assert S_.shape == (nb, NRF * NCF) and PP_.shape == (NSTR, nb, LS * NCF)
        im_ = float(np.mean(np.abs(c128(S_.sum(axis=0))) ** 2))
        print(f"serie caricate in {time.time() - t0:.0f} s; intensita' media della finestra ricalcolata {im_:.1f}", flush=True)
        with Pool(nproc) as pool:
            ris = pool.map(lavora, range(NSTR), chunksize=1)
        print(f"13 strisce in {time.time() - t0:.0f} s (per striscia fra {min(r['tempo'] for r in ris):.0f} e {max(r['tempo'] for r in ris):.0f} s)", flush=True)

        print("\n-- i 13 punti:   k   guadagno/|k|   fase gradi   massimo (riga, colonna dal punto)   energia striscia/|k|^2   riquadro/|k|^2   terreno: intensita' striscia   riquadro   sigma senza punto (+, -)")
        for r in ris:
            im = divmod(r["massimo"], NCF)
            print(f"                {r['k']:2d}     {abs(r['guadagno']) / abs(k0):.5f}      {np.degrees(np.angle(r['guadagno'])):+.3f}            {im[0] - RPT:+d}, {im[1] - CPT:+d}                         {r['e_striscia'] / abs(k0) ** 2:.4f}               {r['e_riquadro'] / abs(k0) ** 2:.4f}"
                  f"               {r['i_striscia']:8.1f}        {r['i_riquadro']:8.1f}      {r['base'][0, 0]:.3e}  {r['base'][1, 0]:.3e}")
        base = np.array([r["base"] for r in ris])                    # striscia, lato, (sigma, M, P)
        print(f"senza punto, 26 coppie: sigma medio {base[..., 0].mean():.3e}; P minimo {base[..., 2].min():.3f}, mediana {np.median(base[..., 2]):.3f}, massimo {base[..., 2].max():.3f}, sopra pG {int((base[..., 2] > pG).sum())}; "
              f"M sopra kG {int((base[..., 1] > kG).sum())}")

        ferma = np.array([r["ferma"] for r in ris])                  # striscia, SCR, stimatore, lato, (sigma, M, P)
        risp = np.abs(np.array([r["risposta"] for r in ris]))        # striscia, SCR, stimatore, lato
        print("\n-- punto fermo (controllo senza moto) e risposta a 100 um, 2,3 Hz: 26 coppie posizione/lato per ogni SCR")
        print("   stimatore   SCR dB   sigma mediano   P: minimo mediana massimo  sopra pG   M: massimo  sopra kG    risposta: minimo mediana massimo    rumore um per passo (2 sigma lambda/4pi / risposta): minimo mediana massimo")
        for ie, ne in enumerate(STIM):
            for i, x in enumerate(SCR_DB):
                f_ = ferma[:, i, ie].reshape(-1, 3); rs = risp[:, i, ie].ravel(); ru = 2 * f_[:, 0] * UM / np.maximum(rs, 1e-9)
                print(f"   {ne:9s}     {x:2d}      {np.median(f_[:, 0]):.3e}      {f_[:, 2].min():6.3f} {np.median(f_[:, 2]):6.3f} {f_[:, 2].max():7.3f}    {int((f_[:, 2] > pG).sum()):2d}/26      {f_[:, 1].max():6.2f}     {int((f_[:, 1] > kG).sum()):2d}/26"
                      f"         {rs.min():.4f} {np.median(rs):.4f} {rs.max():.4f}                {ru.min():9.1f} {np.median(ru):9.1f} {ru.max():9.1f}")

        conta = np.array([r["conta"] for r in ris])                  # striscia, bersaglio, ampiezza, SCR, stimatore, lato, (P, M)
        nT = len(FORME)
        sog = np.full((nT, len(SCR_DB), 2, 2, 2 * NSTR), np.inf)     # bersaglio, SCR, stimatore, (P, M), coppia
        for it in range(nT):
            for i in range(len(SCR_DB)):
                for ie in (0, 1):
                    for q in (0, 1):
                        for kk in range(NSTR):
                            for il in (0, 1):
                                x = soglia(conta[kk, it, :, i, ie, il, q])
                                if x is not None:
                                    sog[it, i, ie, q, 2 * kk + il] = x
        fmt = lambda x: "    mai" if not np.isfinite(x) else f"{x:7g}"
        print("\n-- soglia 19 su 20 scendendo dalla piu' grande (um di ampiezza della sinusoide equivalente; efficace = ampiezza / 1,414), sulle 26 coppie: mediana (minimo-massimo) non ritrovato")
        print("   prima P > pG, poi M > kG. «mai» = non ritrovato nemmeno a 5.000 um")
        for ie, ne in enumerate(STIM):
            for i, x in enumerate(SCR_DB):
                print(f"   {ne}, SCR {x} dB")
                for it, (nome_t, _, _) in enumerate(FORME):
                    riga_ = f"      {nome_t:16s}"
                    for q in (0, 1):
                        s_ = sog[it, i, ie, q]; ok = np.isfinite(s_)
                        riga_ += f"   {fmt(np.median(s_))} ({fmt(s_[ok].min()) if ok.any() else '    mai'}-{fmt(s_[ok].max()) if ok.any() else '    mai'}) {int((~ok).sum()):2d}/26"
                    print(riga_)
        for it in (0, 1):
            print(f"\n-- {FORME[it][0]} Hz: coppie su 26 con almeno 19 fasi su 20 ritrovate (P > pG), per ampiezza e SCR")
            print("      um      " + "   ".join(f"striscia {x}" for x in SCR_DB) + "      " + "   ".join(f"riquadro {x}" for x in SCR_DB))
            for ia, amp in enumerate(AMPIEZZE):
                n_ = lambda ie, i: int((conta[:, it, ia, i, ie, :, 0] >= 19).sum())
                print(f"   {amp:8.2f}    " + "   ".join(f"{n_(0, i):11d}" for i in range(len(SCR_DB))) + "      " + "   ".join(f"{n_(1, i):11d}" for i in range(len(SCR_DB))))

        let = np.array([r["lettera"] for r in ris])
        print(f"\nformula riordinata contro il conto alla lettera (300 um, 2,3 Hz, fase 54 gradi), massimo sulle 13 strisce di |differenza| / sigma: "
              f"30 dB striscia {let[:, 0, 0].max():.2e}, riquadro {let[:, 0, 1].max():.2e}; 60 dB striscia {let[:, 1, 0].max():.2e}, riquadro {let[:, 1, 1].max():.2e}")
        imp = ris[K_IMP]["impulsi"]
        print(f"\n-- moto impulso per impulso contro moto sui blocchi, striscia {K_IMP}, {F_IMP} Hz (attesa: rapporto {np.sinc(F_IMP * dtb):.4f} sulla riga)")
        for a in IMPULSI:
            d = imp[a]
            print(f"   {a:g} um: |serie a impulsi - serie a blocchi| / |bersaglio| = {100 * d['norma']:.2f}%; punto da solo, riga a +f0 / -f0: rapporto {abs(d['solo'][0]):.4f} / {abs(d['solo'][1]):.4f}, "
                  f"fase {np.degrees(np.angle(d['solo'][0])):+.2f} / {np.degrees(np.angle(d['solo'][1])):+.2f} gradi")
            for i in (3, 5):
                print(f"      col terreno, {SCR_DB[i]} dB: " + "; ".join(f"{ne} {abs(d[i][ie][0]):.4f} / {abs(d[i][ie][1]):.4f}" for ie, ne in enumerate(STIM)))
        np.savez(f"{DERIVATI}/punto_2z_conteggi.npz", conta=conta, medP=np.array([r["medP"] for r in ris]), medM=np.array([r["medM"] for r in ris]), sig=np.array([r["sig"] for r in ris]),
                 ferma=ferma, risposta=np.array([r["risposta"] for r in ris]), base=base, soglie=sog, ampiezze=np.array(AMPIEZZE), scr_db=np.array(SCR_DB), a_scr=np.array(ASCR),
                 bersagli=np.array([f[0] for f in FORME]), kG=kG, pG=pG, guadagno=np.array([r["guadagno"] for r in ris]))
        print(f"\ntempo totale {time.time() - t0:.0f} s")
