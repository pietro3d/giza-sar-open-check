"""Passo 3g, ESPLORATIVO: verifica prima del passo 4. A = censimento dei picchi su tutte le strisce, 0,3-31 Hz.
B = spettro sull'asse dell'angolo di vista contro spettro sul tempo. Lettura in PASSO3_RISULTATI.md.
Uso: passo3g_ultime.py prepara|misura"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from bp import *
from passo2v_serie import CONTROLLO, UM
from cieco import finestra
import passo2zd_cheope as zd
from passo3e_fermo import F_FERMO, lav_pro

F_FERMO95 = f"{DERIVATI}/finto_fermo_nord_95.npy"
SP95 = 95

if __name__ == "__main__":
    modo = sys.argv[1]; nproc = 24
    mm = np.load(f"{DERIVATI}/maschere_cheope_ovest.npz"); reg = mm["reg"]
    p, x0, ok, meta = zd.griglia_ovest_larga(0.0); T = Tassello(zd.TILE, "tile_1004"); tm = float(T.t.mean()); Nj = T.z.shape[0]
    if modo == "prepara":
        img = np.load(f"{DERIVATI}/faccia_ovL_r0p00.npz")["img"]
        k = json.load(open(f"{DERIVATI}/finto_punto_piao.json")); k = complex(k["k_re"], k["k_im"])
        r, c = np.nonzero(reg >= 5); rr = r + SP95; assert (rr < reg.shape[0]).all()
        pts = p[rr, c]; val = img[r, c].astype(np.complex128) / k; celle = celle_necessarie(T, pts, slice(None), 24, zd.CORR)
        with Pool(nproc) as pool:
            t0 = time.time(); tagli = np.linspace(0, Nj, nproc * 4 + 1).astype(int)
            dY = np.concatenate(pool.map(lav_pro, [(pts, val, a, b, celle) for a, b in zip(tagli[:-1], tagli[1:])], chunksize=1))
        z = np.lib.format.open_memmap(F_FERMO95, mode="w+", dtype=np.complex64, shape=T.z.shape); z[:, celle[0]:celle[1]] = dY; z.flush()
        print(f"copia ferma a +{SP95} righe: {len(pts)} pixel, {time.time() - t0:.0f} s"); sys.exit(0)

    sel = reg > 0; pts = p[sel]; rk = reg[sel]
    fm = json.load(open(zd.F_META)); gam = complex(fm["regioni"]["corpo"]["g_re"], fm["regioni"]["corpo"]["g_im"])
    with Pool(nproc) as pool:
        S, tb, _ = zd.serie(pool, nproc, pts); SR, _, _ = zd.serie(pool, nproc, pts, dati=zd.F_FINTO)
        SF, _, _ = zd.serie(pool, nproc, pts, dati=F_FERMO); SG, _, _ = zd.serie(pool, nproc, pts, dati=F_FERMO95)
    for X in (SR, SF, SG):
        X /= np.complex64(gam)
    ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean()); df = 1 / (nb * dtb); w = finestra(nb)

    # ---------------- A. censimento
    fl = np.arange(int(0.3 / (df / 4)), int(31.0 / (df / 4)) + 1) * (df / 4); n1 = int(1.0 / (df / 4)); n0 = int(0.1 / (df / 4))
    print(f"== A. censimento dei picchi, 0,3-31 Hz, {len(fl)} punti di griglia (circa {int((31 - 0.3) / df)} indipendenti) per regione e lato; altezza = |V| / fondo locale (efficace entro 1 Hz, esclusi 0,1 Hz intorno)")
    tot = {3.0: 0, 3.3: 0, 3.6: 0}; tutti = []

    def storia0(idx):
        Sk = S[:, idx]; Ik = Sk.sum(axis=0)
        return (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())

    for nome, ks in zd.REGIONI:
        idx = np.flatnonzero(np.isin(rk, ks)); v = storia0(idx)
        for s in (+1, -1):
            A = np.abs(np.exp(-2j * np.pi * s * np.outer(fl, ts)) @ (w * v)); c = np.concatenate([[0], np.cumsum(A ** 2)]); loc = np.empty(len(fl))
            for i in range(len(fl)):
                a, b = max(0, i - n1), min(len(fl), i + n1 + 1); a0, b0 = max(0, i - n0), min(len(fl), i + n0 + 1)
                loc[i] = np.sqrt(((c[b] - c[a]) - (c[b0] - c[a0])) / ((b - a) - (b0 - a0)))
            r = A / loc; pk = [i for i in range(1, len(fl) - 1) if r[i] >= 3.0 and A[i] >= A[i - 1] and A[i] >= A[i + 1]]
            for q in tot:
                tot[q] += sum(r[i] >= q for i in pk)
            tutti += [(float(r[i]), nome, zd.SEGNO[s], float(fl[i])) for i in pk]
            extra = ""
            if nome == "N2" and s == +1:
                extra = " | N2 a 0,977 / 1,953 / 3,906 / 5,859 Hz: " + " ".join(f"{r[int(np.argmin(np.abs(fl - x)))]:.2f}" for x in (0.9766, 1.9532, 3.9064, 5.8596))
            print(f"   {nome:8s} {zd.SEGNO[s]}{'*' if s == zd.LATO(nome) else ' '} massimo {r.max():.2f} a {fl[np.argmax(r)]:.3f} Hz; picchi >= 3,0: " + ("; ".join(f"{fl[i]:.3f} Hz {r[i]:.2f}" for i in pk) if pk else "nessuno") + extra, flush=True)
    print(f"   in tutto, 18 spettri: picchi >= 3,0: {tot[3.0]}; >= 3,3: {tot[3.3]}; >= 3,6: {tot[3.6]}. I 6 piu' alti: " + "; ".join(f"{a:.2f} {n} {sg} {f:.3f} Hz" for a, n, sg, f in sorted(tutti, reverse=True)[:6]))

    # ---------------- B. asse dell'angolo di vista
    fb = np.asarray(T.f_az[:nb * 16]).reshape(nb, 16).mean(axis=1); tt = np.asarray(T.t[:nb * 16]).reshape(nb, 16).mean(axis=1)
    assert np.abs(tt - tb).max() < 2e-3, float(np.abs(tt - tb).max())
    m = np.abs(ts) < 1.5; pend = np.polyfit(ts[m], fb[m], 1)[0]; u = (fb - np.interp(0.0, ts, fb)) / pend
    du = np.gradient(u, ts)
    print(f"\n== B. asse dell'angolo di vista: u(t) in secondi, uguale a t al centro. du/dt ai due bordi {du[0]:.4f} e {du[-1]:.4f}, al centro {du[nb // 2]:.4f}; u - t ai bordi {u[0] - ts[0]:+.3f} s e {u[-1] - ts[-1]:+.3f} s")
    fc = np.concatenate([np.arange(c_[0], c_[1], df / 2) for c_ in CONTROLLO]); passo = df / 16

    def due_assi(v, s, f0, largo=0.08):
        f = np.arange(f0 - largo, f0 + largo, passo); out = []
        for ax in (ts, u):
            A = np.abs(np.exp(-2j * np.pi * s * np.outer(f, ax)) @ (w * v)); sg = np.sqrt(np.mean(np.abs(np.exp(-2j * np.pi * s * np.outer(fc, ax)) @ (w * v)) ** 2))
            i = int(np.argmax(A)); a = i
            while a > 0 and A[a] > A[i] / 2: a -= 1
            b = i
            while b < len(f) - 1 and A[b] > A[i] / 2: b += 1
            out.append((float(A[i]), float(A[i] / sg), float(f[i]), float(f[b] - f[a])))
        return out

    def con(idx, agg):                                   # storia con un'aggiunta: agg(Sk) -> serie modificata
        Sk = agg(S[:, idx]); Ik = Sk.sum(axis=0)
        return (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())

    def vib(idx, f0, amp, psi):
        SRk = SR[:, idx]; dm = (np.exp(1j * amp / UM * np.sin(2 * np.pi * f0 * ts + psi)) - 1).astype(np.complex64)
        return lambda Sk: Sk + dm[:, None] * SRk

    for nome, ks in (("N2", (6,)), ("N tutte", (5, 6, 7, 8))):
        idx = np.flatnonzero(np.isin(rk, ks)); s = zd.LATO(nome); v0 = storia0(idx)
        print(f"\n-- {nome}, lato libero. Per ogni caso: sul tempo (sigma, Hz, larghezza) | sull'angolo (sigma, Hz, larghezza) | R = rapporto delle altezze")
        fmt = lambda o: f"{o[0][1]:5.2f} s {o[0][2]:.4f} Hz {o[0][3]:.3f} | {o[1][1]:5.2f} s {o[1][2]:.4f} Hz {o[1][3]:.3f} | R {o[1][0] / o[0][0]:.3f}"
        o = due_assi(v0, s, 1.9532); print(f"   VERO a 1,953 Hz:                         {fmt(o)}")
        # riferimenti senza rumore (differenza con e senza aggiunta)
        o = due_assi(con(idx, vib(idx, 1.9532, 70.0, 0.0)) - v0, s, 1.9532); print(f"   vibrazione finta 70 um a 1,953, sola aggiunta: {fmt(o)}")
        o = due_assi(con(idx, lambda Sk: Sk + np.complex64(0.024) * SF[:, idx]) - v0, s, 1.9415); print(f"   copia ferma +75 righe, sola aggiunta:          {fmt(o)}")
        o = due_assi(con(idx, vib(idx, 2.44, 70.0, 0.0)) - v0, s, 2.44); print(f"   vibrazione finta 70 um a 2,44, sola aggiunta:  {fmt(o)}")
        o = due_assi(con(idx, lambda Sk: Sk + np.complex64(0.024) * SG[:, idx]) - v0, s, 2.45); f95 = o[0][2]; print(f"   copia ferma +95 righe, sola aggiunta:          {fmt(o)}")
        # riferimenti col rumore vero, 20 fasi, a 2,44 Hz
        Rv, Rf, hv, hf = [], [], [], []
        for q in range(20):
            psi = 2 * np.pi * q / 20
            o = due_assi(con(idx, vib(idx, f95, 70.0, psi)), s, f95); Rv.append(o[1][0] / o[0][0]); hv.append(o[0][1])
            e = np.complex64(0.024 * np.exp(1j * psi)); o = due_assi(con(idx, lambda Sk: Sk + e * SG[:, idx]), s, f95); Rf.append(o[1][0] / o[0][0]); hf.append(o[0][1])
        pc = lambda x: f"mediana {np.median(x):.3f}, 10-90% {np.percentile(x, 10):.3f}-{np.percentile(x, 90):.3f}, estremi {min(x):.3f}-{max(x):.3f}"
        print(f"   col rumore vero a {f95:.3f} Hz, 20 fasi: vibrazione R {pc(Rv)} (altezza mediana {np.median(hv):.2f} s)")
        print(f"                                           copia ferma R {pc(Rf)} (altezza mediana {np.median(hf):.2f} s)")
        o = due_assi(v0, s, f95); print(f"   senza aggiunta a {f95:.3f} Hz: {fmt(o)}", flush=True)
