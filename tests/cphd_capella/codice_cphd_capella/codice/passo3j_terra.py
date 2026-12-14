"""Passo 3j, ESPLORATIVO: c'e' un oggetto a terra che cade nella stessa cella radar delle colonne 336-353 della
striscia nord? E vibra a 1,95 Hz? Lettura in PASSO3_RISULTATI.md."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from scipy.optimize import fsolve
from bp import *
from passo2v_serie import CONTROLLO, UM
from cieco import finestra
import passo2zd_cheope as zd

CORR = zd.CORR


def lav_bp(pts):
    return retroproietta(Tassello(zd.TILE, "tile_1004"), pts, corr=CORR)


def lav_ser(pts):
    return retroproietta_serie(Tassello(zd.TILE, "tile_1004"), pts, nb=16, corr=CORR)


def a_enu(x):
    return (np.atleast_2d(x) - ORIGIN) @ BASIS.T


def da_enu(e):
    return ORIGIN + np.atleast_2d(e) @ BASIS


if __name__ == "__main__":
    mm = np.load(f"{DERIVATI}/maschere_cheope_ovest.npz"); reg = mm["reg"]
    p, x0, ok, meta = zd.griglia_ovest_larga(0.0); T = Tassello(zd.TILE, "tile_1004"); tm = float(T.t.mean())
    img = np.load(f"{DERIVATI}/faccia_ovL_r0p00.npz")["img"]
    rr, cc = np.nonzero(reg >= 5); caldo = (cc >= 336) & (cc <= 353)
    Pc = p[rr[caldo], cc[caldo]].mean(axis=0); ec = a_enu(Pc)[0]
    j0 = int(np.argmin(np.abs(T.t - tm))); Sx = 0.5 * (T.tx[j0] + T.rc[j0]); Vx = (0.5 * (T.tx[j0 + 50] + T.rc[j0 + 50]) - 0.5 * (T.tx[j0 - 50] + T.rc[j0 - 50])) / (T.t[j0 + 50] - T.t[j0 - 50])
    rP = np.linalg.norm(Sx - Pc); dP = (Sx - Pc) @ Vx / rP
    print(f"zona calda: {int(caldo.sum())} pixel, centro ENU ({ec[0]:.1f}, {ec[1]:.1f}, {ec[2]:.1f}) m; luminosita' media / media della striscia nord {np.mean(np.abs(img[rr[caldo], cc[caldo]]) ** 2) / np.mean(np.abs(img[rr, cc]) ** 2):.2f}")
    ev = (Vx @ BASIS.T); ev[2] = 0; ev /= np.linalg.norm(ev)                       # asse lungo la traccia, orizzontale
    eg = np.array([-ev[1], ev[0], 0.0])                                             # asse di distanza a terra
    terra = {}
    for z0 in (0.0, 2.0, 4.0, 6.0, 8.0):
        def eq(xy):
            G = da_enu([xy[0], xy[1], z0])[0]; r = np.linalg.norm(Sx - G)
            return [r - rP, (Sx - G) @ Vx / r - dP]
        sol = fsolve(eq, [ec[0] - 50.0, ec[1] - 40.0]); terra[z0] = sol
        print(f"   stessa distanza e stesso Doppler a meta' ripresa, a quota {z0:.0f} m: ENU ({sol[0]:.1f}, {sol[1]:.1f}); residui {np.abs(eq(sol)).max():.1e}")
    print(f"   base ovest della piramide a E = -115,2 m; asse lungo la traccia ({ev[0]:+.3f}, {ev[1]:+.3f}), asse di distanza a terra ({eg[0]:+.3f}, {eg[1]:+.3f})", flush=True)

    az = np.arange(-12.0, 12.0, 0.03); gr = np.arange(-8.0, 8.0, 0.2); AZ, GR = np.meshgrid(az, gr, indexing="ij")
    best = None
    with Pool(24) as pool:
        for z0 in (0.0, 2.0, 4.0, 6.0, 8.0):
            c = terra[z0]; e = np.column_stack([c[0] + AZ.ravel() * ev[0] + GR.ravel() * eg[0], c[1] + AZ.ravel() * ev[1] + GR.ravel() * eg[1], np.full(AZ.size, z0)])
            pts = da_enu(e); t0 = time.time()
            I = np.concatenate(pool.map(lav_bp, np.array_split(pts, 48), chunksize=1)).reshape(AZ.shape); P2 = np.abs(I) ** 2
            i, j = np.unravel_index(np.argmax(P2), P2.shape); med = float(np.median(P2)); col = P2[:, j]; a = i
            while a > 0 and col[a] > col[i] / 2: a -= 1
            b = i
            while b < len(col) - 1 and col[b] > col[i] / 2: b += 1
            k = i * AZ.shape[1] + j
            print(f"quota {z0:.0f} m ({time.time() - t0:.0f} s): massimo / mediana {P2[i, j] / med:8.1f}, media / mediana {P2.mean() / med:.2f}; massimo a ENU ({e[k, 0]:.1f}, {e[k, 1]:.1f}), scarto dal centro {az[i]:+.2f} m lungo la traccia e {gr[j]:+.1f} m in distanza; larghezza a meta' altezza lungo la traccia {0.03 * (b - a):.2f} m; "
                  f"i 5 massimi locali / mediana: " + " ".join(f"{x:.0f}" for x in np.sort(P2.ravel())[-5:][::-1] / med), flush=True)
            if best is None or P2[i, j] / med > best[0]:
                best = (P2[i, j] / med, z0, I, e, (i, j), med)
        rap, z0, I, e, (i, j), med = best; P2 = np.abs(I) ** 2
        print(f"\nmiglior fuoco: quota {z0:.0f} m, massimo / mediana {rap:.1f}")
        for nome, soglia in (("bersaglio entro 6 dB dal massimo, nel riquadro di 1 m x 1 m attorno", 0.25), ("riquadro intero di 2 m lungo la traccia x 1 m in distanza attorno al massimo", 0.0)):
            m = np.zeros(P2.shape, bool); m[max(0, i - 33):i + 34, max(0, j - 2):j + 3] = True
            if soglia:
                m &= P2 >= soglia * P2[i, j]; m2 = np.zeros(P2.shape, bool); m2[max(0, i - 17):i + 18, max(0, j - 2):j + 3] = True; m &= m2
            idx = np.flatnonzero(m.ravel()); pts = da_enu(e[idx])
            ris = pool.map(lav_ser, np.array_split(pts, min(24, len(idx))), chunksize=1)
            Sk = np.concatenate([r[0] for r in ris], axis=1); tb = ris[0][1]; ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean()); df = 1 / (nb * dtb); w = finestra(nb)
            Ik = Sk.sum(axis=0); v = (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())
            f = np.arange(0.3, 8.0, df / 8); fc = np.concatenate([np.arange(c_[0], c_[1], df / 2) for c_ in CONTROLLO]); V = {}; sg = {}
            for s in (+1, -1):
                V[s] = np.exp(-2j * np.pi * s * np.outer(f, ts)) @ (w * v); sg[s] = float(np.sqrt(np.mean(np.abs(np.exp(-2j * np.pi * s * np.outer(fc, ts)) @ (w * v)) ** 2)))
            z = (f >= 1.85) & (f <= 2.05); ip = np.flatnonzero(z)[np.argmax(np.abs(V[+1][z]) / sg[+1] + np.abs(V[-1][z]) / sg[-1])]
            print(f"\n-- {nome}: {len(idx)} punti. Fondo (um): lato + {2 * sg[+1] * UM:.1f}, lato - {2 * sg[-1] * UM:.1f}")
            print(f"   fra 1,85 e 2,05 Hz, dove la somma dei due lati e' massima ({f[ip]:.4f} Hz): lato + {abs(V[+1][ip]) / sg[+1]:.2f} sigma ({2 * abs(V[+1][ip]) * UM:.0f} um), lato - {abs(V[-1][ip]) / sg[-1]:.2f} sigma ({2 * abs(V[-1][ip]) * UM:.0f} um); "
                  f"somma delle fasi {np.degrees(np.angle(V[+1][ip] * V[-1][ip])):+.0f} gradi (vibrazione: 180)")
            for s in (+1, -1):
                r = np.abs(V[s]) / sg[s]; o = [k for k in range(1, len(f) - 1) if r[k] >= r[k - 1] and r[k] >= r[k + 1]]; o = sorted(o, key=lambda k: -r[k])[:6]
                print(f"   lato {zd.SEGNO[s]}: i 6 picchi piu' alti fra 0,3 e 8 Hz: " + "; ".join(f"{f[k]:.3f} Hz {r[k]:.2f}" for k in o), flush=True)
