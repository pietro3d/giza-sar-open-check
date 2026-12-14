"""Passo 2za: prova del cieco sul TERRENO (finestra piao). Paragrafo 22 di PASSO2_CATENA.md; le previsioni stanno in
log/cieco_2za_previsione.txt e sono state scritte prima di questo script.

Mai la piramide: finestra, tassello e guardia sono quelli di passo2w_diretto.py e passo2x_regione.py.
Non legge campioni del grezzo: usa le serie a blocchi gia' su disco (passo2x_regione.py prepara).

Uso: prlimit --as=21474836480 python -I passo2za_cieco.py
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.special import jv
from bp import *
from slcgeo import *
from passo2w_diretto import NOME, HR, HC, VIETATI
from passo2x_regione import F_SERIE, griglia
from passo2v_serie import CONTROLLO, UM
from passo2z_stretta import PRIMARIA
from cieco import finestra, celle_tolte, acceca, trasf_cieca, CELLE

assert NOME not in VIETATI
LS, NSTR = 90, 13

if __name__ == "__main__":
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
    nw = int(in_b(fo, PRIMARIA).sum())
    Eo = {s: np.exp(-2j * np.pi * s * np.outer(fo, ts)) for s in (+1, -1)}
    sig = lambda A, m: float(np.sqrt(np.mean(A[m] ** 2)))
    fetta = lambda r0: slice(r0 * NC, (r0 + LS) * NC)
    print(f"== cieco sul terreno: serie caricate in {time.time() - t0:.0f} s; {nb} blocchi da {dtb * 1e3:.4f} ms, passo naturale {df:.5f} Hz; "
          f"celle tolte {CELLE[0]}..{CELLE[1]} ({CELLE[0] * df:.4f}..{CELLE[1] * df:.4f} Hz), {int(via.sum())} su {nb}; "
          f"media di w^2 {np.mean(w ** 2):.4f}, radice {np.sqrt(np.mean(w ** 2)):.4f}; {UM:.2f} um per radiante; "
          f"controllo {int(ctrl_c.sum())} punti, finestra che scorre {nw} punti", flush=True)

    def scorre(A, f):
        s2 = float(np.mean(A[ctrl_c if len(f) == len(fc) else ctrl_o] ** 2)); m, p = [], []
        for c in CONTROLLO:
            x = A[in_b(f, c)]
            m.append(sliding_window_view(x, nw).max(axis=1) / np.sqrt(s2)); p.append(sliding_window_view(x ** 2, nw).mean(axis=1) / s2)
        return np.concatenate(m), np.concatenate(p)

    # 0. la matematica del filtro, rifatta qui perche' resti nel log
    fin = np.arange(1.7, 2.9 + 1e-9, 0.001)
    X = w[:, None] * np.exp(2j * np.pi * np.outer(ts, fin)); ZX = acceca(np.exp(2j * np.pi * np.outer(ts, fin)), dtb)
    R = np.linalg.norm(ZX, axis=0) / np.linalg.norm(X, axis=0); Pm = np.abs(np.fft.fft(ZX, axis=0)).max(axis=0) / nb
    print(f"\n-- 0. matematica: di un tono fra 1,7 e 2,9 Hz resta al massimo {R.max():.2e} in norma (a {fin[R.argmax()]:.3f} Hz), mediana {np.median(R):.2e}; cella piu' alta che resta {Pm.max():.2e}")
    for nome, g in (("3,10-3,90", np.arange(3.10, 3.90 + 1e-9, 0.005)), ("4,1-7,9", np.arange(4.1, 7.9 + 1e-9, 0.01))):
        G = np.exp(2j * np.pi * np.outer(ts, g)); WG = w[:, None] * G; ZG = acceca(G, dtb)
        r = np.abs(1 - np.einsum('tg,tg->g', np.conj(G), ZG) / np.einsum('tg,tg->g', np.conj(G), WG))
        print(f"   riga fra {nome} Hz: cambia al massimo di {r.max():.1e} (a {g[r.argmax()]:.3f} Hz)")
    del X, ZX

    # profilo di potenza dei blocchi lungo la ripresa
    Pb = np.concatenate([(np.abs(S[i:i + 128]) ** 2).mean(axis=1, dtype=np.float64) for i in range(0, nb, 128)]); Pb /= Pb.mean()
    print(f"\n-- profilo di potenza dei blocchi (media 1): minimo {Pb.min():.3f}, massimo {Pb.max():.3f}; primi 100 blocchi {Pb[:100].mean():.3f}, centrali 100 {Pb[nb // 2 - 50:nb // 2 + 50].mean():.3f}, "
          f"ultimi 100 {Pb[-100:].mean():.3f}. Se rumore e parte ferma seguono il profilo: rumore x {np.sqrt(np.mean(w ** 2 * Pb)):.3f}, riga x {np.mean(w * Pb):.3f}, "
          f"riga/rumore x {np.mean(w * Pb) / np.sqrt(np.mean(w ** 2 * Pb)):.3f}", flush=True)

    def storia(Sk, SRk, Ik, phi=None):
        """Conto alla lettera di `prova` (passo2z_stretta.py): storia intera, in doppia precisione, senza togliere niente."""
        if phi is None:
            return (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())
        m = np.exp(1j * phi).astype(np.complex64); dm = m - 1
        I1 = Ik + dm @ SRk; wg = np.conj(I1); N1 = float((np.abs(I1) ** 2).sum())
        return (Sk @ wg + dm * (SRk @ wg)).astype(np.complex128) / N1

    # A. scambio fra accecare e sommare
    Sk = np.ascontiguousarray(S[:, fetta(0)]); Ik = Sk.sum(axis=0); wg = np.conj(Ik) / float((np.abs(Ik) ** 2).sum())
    v = storia(Sk, None, Ik); va = acceca(v, dtb); vb = (acceca(Sk, dtb) @ wg).astype(np.complex128)
    F = np.fft.fft(va)
    print(f"\n-- A. striscia 0-89: parte ferma della storia {abs(v.sum()):.6f}; accecare prima o dopo la somma: differenza massima {np.abs(va - vb).max() * nb:.2e} della parte ferma "
          f"(per blocco, per {nb}), in norma {np.linalg.norm(va - vb) / np.linalg.norm(va):.2e}; celle tolte della storia cieca: massimo {np.abs(F[via]).max() / abs(F[0]):.2e} della cella a 0 Hz", flush=True)

    # B. senza bersaglio
    print("\n-- B. senza bersaglio, 13 strisce, 2 lati (sigma nelle bande di controllo)")
    print("   striscia     lato   rettangolare   Blackman/rett.   cieco/Blackman - 1   max|dM|    max|dP|   Blackman media tolta - 1")
    rb, rc, dM, dP, rm = [], [], [], [], []
    for k in range(NSTR):
        Sk = np.ascontiguousarray(S[:, fetta(k * LS)]); Ik = Sk.sum(axis=0); v = storia(Sk, None, Ik)
        vr = v - v.mean(); vbk = w * v; vbm = w * (v - v.mean()); vc = acceca(v, dtb)
        for s in (+1, -1):
            sr = sig(np.abs(Eo[s] @ vr), ctrl_o)
            Ab = np.abs(np.exp(-2j * np.pi * s * np.outer(fc, ts)) @ vbk); Abm = np.abs(np.exp(-2j * np.pi * s * np.outer(fc, ts)) @ vbm)
            Ac = np.abs(trasf_cieca(vc, ts, s * fc))
            sb, sc, sbm = sig(Ab, ctrl_c), sig(Ac, ctrl_c), sig(Abm, ctrl_c)
            mb, pb = scorre(Ab, fc); mc, pc_ = scorre(Ac, fc)
            rb.append(sb / sr); rc.append(sc / sb - 1); dM.append(np.abs(mc - mb).max()); dP.append(np.abs(pc_ - pb).max()); rm.append(sbm / sb - 1)
            print(f"   {k * LS:5d}-{k * LS + LS - 1:<5d}   {'+' if s > 0 else '-'}     {sr:.3e}       {rb[-1]:.3f}           {rc[-1]:+.1e}        {dM[-1]:.1e}   {dP[-1]:.1e}       {rm[-1]:+.1e}")
    rb = np.array(rb)
    print(f"   Blackman/rettangolare: mediana {np.median(rb):.3f}, minimo {rb.min():.3f}, massimo {rb.max():.3f}. cieco/Blackman - 1: massimo {np.abs(rc).max():.1e}. "
          f"M: {max(dM):.1e}, P: {max(dP):.1e}. media tolta: {np.abs(rm).max():.1e}", flush=True)

    # C e D. bersaglio finto (regione intera che si muove)
    for nome_s, r0, lato in (("prime 90 righe (0-89)", 0, -1), (f"ultime 90 righe ({NR - LS}-{NR - 1})", NR - LS, +1)):
        Sk = np.ascontiguousarray(S[:, fetta(r0)]); SRk = np.ascontiguousarray(SR[:, fetta(r0)]); Ik = Sk.sum(axis=0)
        v0 = storia(Sk, SRk, Ik); vr0 = v0 - v0.mean(); vb0 = w * v0; vc0 = acceca(v0, dtb)
        sr = sig(np.abs(Eo[lato] @ vr0), ctrl_o); A0 = np.abs(trasf_cieca(vc0, ts, lato * fc)); sc = sig(A0, ctrl_c)
        sb = sig(np.abs(np.exp(-2j * np.pi * lato * np.outer(fc, ts)) @ vb0), ctrl_c)
        m0, p0 = scorre(A0, fc)
        print(f"\n-- striscia {nome_s}, lato libero {'+' if lato > 0 else '-'}: sigma rettangolare {sr:.3e}, Blackman {sb:.3e}, cieco {sc:.3e}; senza bersaglio, finestre di controllo: M massimo {m0.max():.2f}, P massimo {p0.max():.3f}")
        print("   C. fuori banda, 100 um.   Hz   fase   riga/J1: rettangolare  Blackman   cieco    cieco/Blackman - 1   Blackman/rett.   (riga/sigma) Blackman/rett.")
        riga_di = lambda x, f: abs(np.exp(-2j * np.pi * lato * f * ts) @ x)
        for f0 in (3.3, 4.7, 7.3):
            for psi in (0.0, np.pi / 2):
                amp = 100.0; b = amp / UM
                v1 = storia(Sk, SRk, Ik, b * np.sin(2 * np.pi * f0 * ts + psi)); d = v1 - v0
                Lr = riga_di(d - d.mean(), f0) / jv(1, b); Lb = riga_di(w * d, f0) / jv(1, b)
                Lc = abs(trasf_cieca(acceca(v1, dtb) - vc0, ts, lato * f0)[0]) / jv(1, b)
                print(f"                            {f0:.1f}   {np.degrees(psi):3.0f}        {Lr:.4f}         {Lb:.4f}    {Lc:.4f}       {Lc / Lb - 1:+.1e}          {Lb / Lr:.3f}          {(Lb / sb) / (Lr / sr):.3f}")
        print("   D. IN banda a 2,3 Hz, guardato solo fra 3,1 e 7,9 Hz sulla storia cieca.")
        print("       um   fase   celle tolte   |V| cambia (sigma): efficace  massimo   sigma1/sigma0 - 1   M massimo   P massimo   riga 4,6 Hz: altezza  (sigma)  attesa J2   riga 6,9 Hz: altezza  (sigma)  attesa J3")
        guarda = fc <= 7.9 + 1e-9
        for amp in (100.0, 1000.0, 5000.0):
            for psi in (0.0, np.pi / 2):
                b = amp / UM
                vc1 = acceca(storia(Sk, SRk, Ik, b * np.sin(2 * np.pi * 2.3 * ts + psi)), dtb); F = np.fft.fft(vc1)
                A1 = np.abs(trasf_cieca(vc1, ts, lato * fc)); dd = (A1 - A0)[guarda] / sc; m1, p1 = scorre(A1, fc)
                l2 = abs(trasf_cieca(vc1 - vc0, ts, lato * 4.6)[0]); l3 = abs(trasf_cieca(vc1 - vc0, ts, lato * 6.9)[0])
                print(f"   {amp:6.0f}   {np.degrees(psi):3.0f}     {np.abs(F[via]).max() / abs(F[0]):.1e}                       {np.sqrt(np.mean(dd ** 2)):.3f}    {np.abs(dd).max():.3f}       {sig(A1, ctrl_c) / sc - 1:+.1e}        {m1.max():5.2f}      {p1.max():.3f}          "
                      f"{l2:.2e}  {l2 / sc:6.2f}   {jv(2, b):.2e}          {l3:.2e}  {l3 / sc:6.2f}   {jv(3, b):.2e}", flush=True)
    print(f"\nfatto in {time.time() - t0:.0f} s")
