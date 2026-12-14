"""Passo 3e, ESPLORATIVO: come appare nelle prove 3c e 3d un riflettore FERMO a fianco? Copia ferma delle strisce nord
spostata di SPOST righe, aggiunta al dato vero con ampiezza relativa EPS. Lettura in PASSO3_RISULTATI.md.
Uso: passo3e_fermo.py prepara|misura"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from bp import *
from passo2v_serie import CONTROLLO, UM
from cieco import finestra
import passo2zd_cheope as zd
from passo3c_sottobande import dividi, SB, VERO

SPOST = 75
F_FERMO = f"{DERIVATI}/finto_fermo_nord.npy"


def lav_pro(a):
    pts, val, ja, jb, celle = a
    return proietta(Tassello(zd.TILE, "tile_1004"), pts, val, js=slice(ja, jb), celle=celle, corr=zd.CORR)[0]


if __name__ == "__main__":
    modo = sys.argv[1]; nproc = 24
    mm = np.load(f"{DERIVATI}/maschere_cheope_ovest.npz"); reg = mm["reg"]
    p, x0, ok, meta = zd.griglia_ovest_larga(0.0); T = Tassello(zd.TILE, "tile_1004"); tm = float(T.t.mean()); Nj = T.z.shape[0]
    if modo == "prepara":
        img = np.load(f"{DERIVATI}/faccia_ovL_r0p00.npz")["img"]
        k = json.load(open(f"{DERIVATI}/finto_punto_piao.json")); k = complex(k["k_re"], k["k_im"])
        r, c = np.nonzero(reg >= 5)
        for segno in (+1, -1):
            rr = r + segno * SPOST; dentro = (rr >= 0) & (rr < reg.shape[0])
            print(f"spostamento {segno * SPOST:+d} righe: {int(dentro.sum())} pixel su {len(r)} dentro la griglia, di cui validi {int(ok[rr[dentro], c[dentro]].sum())}")
        rr = r + SPOST; assert (rr < reg.shape[0]).all()
        pts = p[rr, c]; val = img[r, c].astype(np.complex128) / k
        celle = celle_necessarie(T, pts, slice(None), 24, zd.CORR)
        with Pool(nproc) as pool:
            t0 = time.time(); tagli = np.linspace(0, Nj, nproc * 4 + 1).astype(int)
            dY = np.concatenate(pool.map(lav_pro, [(pts, val, a, b, celle) for a, b in zip(tagli[:-1], tagli[1:])], chunksize=1))
        z = np.lib.format.open_memmap(F_FERMO, mode="w+", dtype=np.complex64, shape=T.z.shape); z[:, celle[0]:celle[1]] = dY; z.flush(); del z
        print(f"copia ferma di {len(pts)} pixel a +{SPOST} righe: proietta {time.time() - t0:.0f} s, celle {celle}", flush=True)
        dividi(F_FERMO); sys.exit(0)

    sel = reg > 0; pts = p[sel]; rk = reg[sel]
    fm = json.load(open(zd.F_META)); gam = complex(fm["regioni"]["corpo"]["g_re"], fm["regioni"]["corpo"]["g_im"])
    S, SF = {}, {}
    with Pool(nproc) as pool:
        for x, dv, dfe in (("T", None, F_FERMO), ("A", SB(VERO, "A"), SB(F_FERMO, "A")), ("B", SB(VERO, "B"), SB(F_FERMO, "B"))):
            S[x], tb, _ = zd.serie(pool, nproc, pts, dati=dv); SF[x], _, _ = zd.serie(pool, nproc, pts, dati=dfe); SF[x] /= np.complex64(gam)
    ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean()); df = 1 / (nb * dtb); passo = df / 16; w = finestra(nb)
    fc = np.concatenate([np.arange(c[0], c[1], df / 2) for c in CONTROLLO])
    spet = lambda v, s, f: np.exp(-2j * np.pi * s * np.outer(f, ts)) @ (w * v)

    def storia(x, idx, eps):
        Sk = S[x][:, idx] + np.complex64(eps) * SF[x][:, idx]; Ik = Sk.sum(axis=0)
        return (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())

    f = np.arange(1.70, 2.20, passo)
    print(f"griglia {passo:.5f} Hz. Per ogni caso: differenza fra la storia con la copia ferma e quella senza (cosi' si vede la sola copia), poi la storia intera")
    for nome, ks in (("N2", (6,)), ("N tutte", (5, 6, 7, 8)), ("N3", (7,)), ("N4", (8,))):
        idx = np.flatnonzero(np.isin(rk, ks))
        for eps in (0.02, 0.04):
            for s in (+1, -1):
                V = {x: spet(storia(x, idx, eps), s, f) for x in "TAB"}; V0 = {x: spet(storia(x, idx, 0.0), s, f) for x in "TAB"}
                sg = {x: float(np.sqrt(np.mean(np.abs(spet(storia(x, idx, 0.0), s, fc)) ** 2))) for x in "TAB"}
                D = {x: V[x] - V0[x] for x in "TAB"}; ip = {x: int(np.argmax(np.abs(D[x]))) for x in "TAB"}; i = ip["T"]
                a = i
                while a > 0 and abs(D["T"][a]) > abs(D["T"][i]) / 2: a -= 1
                b = i
                while b < len(f) - 1 and abs(D["T"][b]) > abs(D["T"][i]) / 2: b += 1
                v1, v0 = storia("T", idx, eps), storia("T", idx, 0.0); q = []
                for kq in range(4):
                    sl = slice(kq * nb // 4, (kq + 1) * nb // 4); q.append(np.mean((v1[sl] - v0[sl]) * np.exp(-2j * np.pi * s * f[i] * ts[sl])))
                e = np.abs(np.array(q)) ** 2; e /= e.sum()
                print(f"   {nome:8s} eps {eps:.2f} lato {zd.SEGNO[s]}: sola copia: picco {f[i]:.4f} Hz, {abs(D['T'][i]) / sg['T']:5.2f} sigma, largo {f[b] - f[a]:.3f} Hz; quarti: energia " + " ".join(f"{x:.2f}" for x in e)
                      + " fase " + " ".join(f"{np.degrees(np.angle(x)):+6.0f}" for x in q)
                      + f" | sottobande: A {f[ip['A']]:.4f} Hz {abs(D['A'][ip['A']]) / sg['A']:.2f} s, B {f[ip['B']]:.4f} Hz {abs(D['B'][ip['B']]) / sg['B']:.2f} s, spostamento B-A {f[ip['B']] - f[ip['A']]:+.4f} Hz, fase A-B al picco di T {np.degrees(np.angle(D['A'][i] * np.conj(D['B'][i]))):+.0f} gradi"
                      + f" | storia intera: massimo fra 1,85 e 2,05 Hz {np.abs(V['T'][(f >= 1.85) & (f <= 2.05)]).max() / sg['T']:.2f} sigma", flush=True)
