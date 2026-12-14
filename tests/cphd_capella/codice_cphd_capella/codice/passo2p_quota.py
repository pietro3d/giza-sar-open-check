"""Passo 2p: quanto pesa un errore di quota sulla messa a fuoco e sulla deriva fra sotto-aperture, con le posizioni vere.
Bersaglio X a h metri sopra il piano su cui si retroproietta. Per ogni apertura si cerca il punto p del piano che ha lo
stesso ritardo e la stessa derivata del ritardo di X al centro dell'apertura (li' cade il bersaglio nell'immagine),
poi si guarda cosa resta: parabola sull'apertura intera, differenza di posizione fra inizio e fine."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *
from slcgeo import *

P = pvp()
sl = slice(None, None, 50)
t = P.t[sl]; tx = P.tx[sl]; rc = P.rc[sl]
R0, C0 = 59452, 6214
K = 2 * np.pi / LAM_EFF
e_az = AX[0] - (AX[0] @ UP) * UP; e_az /= np.linalg.norm(e_az)
e_gr = AX[1] - (AX[1] @ UP) * UP; e_gr /= np.linalg.norm(e_gr)


def geom(p):
    return np.linalg.norm(tx - p, axis=1) + np.linalg.norm(rc - p, axis=1)


p0 = rc_to_ecef(R0, C0, UP, 0.0)
ic = int(np.argmin(geom(p0)))
p_r = rc_to_ecef(R0 + 1, C0, UP, 0.0)
f = -(geom(p_r) - geom(p0)) / LAM_EFF; f = f - f[ic]


def cade(X, tc, mezzo):
    """Punto del piano con lo stesso ritardo medio e la stessa pendenza di X nell'apertura centrata in tc."""
    ok = np.abs(t - tc) <= mezzo
    gX = geom(X)[ok]; tt = t[ok] - tc
    ag = np.zeros(2)
    for _ in range(8):
        def res(v):
            d = gX - (np.linalg.norm(tx[ok] - (p0 + v[0] * e_az + v[1] * e_gr), axis=1) + np.linalg.norm(rc[ok] - (p0 + v[0] * e_az + v[1] * e_gr), axis=1))
            co = np.polyfit(tt, d, 2 if mezzo > 5 else 1)
            return np.array([co[-1], co[-2]])
        r0 = res(ag); J = np.zeros((2, 2))
        for i in range(2):
            dv = np.zeros(2); dv[i] = 0.01
            J[:, i] = (res(ag + dv) - r0) / 0.01
        ag = ag - np.linalg.solve(J, r0)
    return ag


for h in (1.0, 10.0, 138.0):
    X = p0 + h * UP
    ag = cade(X, t[ic], 100.0)
    pst = p0 + ag[0] * e_az + ag[1] * e_gr
    d = geom(X) - geom(pst); ph = K * (d - d[ic])
    co = np.polyfit(f, ph, 2)
    co4 = np.polyfit(f, ph, 4)
    agA = cade(X, 2.504, 1.5); agB = cade(X, 30.369, 1.5)
    print(f"h = {h:6.1f} m: cade a az {ag[0]:+.3f} m, distanza al suolo {ag[1]:+.3f} m ({ag[1] / h:+.4f} h); parabola {co[0]:+.2f} f^2 rad ({co[0] / h:+.3f} per metro), "
          f"al bordo {ph[0]:+.2f} / {ph[-1]:+.2f} rad; quarto ordine {co4[0]:+.1f} f^4")
    print(f"            inizio: az {agA[0]:+.4f} gr {agA[1]:+.4f}; fine: az {agB[0]:+.4f} gr {agB[1]:+.4f}; deriva fine - inizio: az {agB[0] - agA[0]:+.4f} m ({(agB[0] - agA[0]) / h:+.4f} h), gr {agB[1] - agA[1]:+.4f} m")

# dove sta il punto di riferimento del grezzo nella griglia della SLC, e in distanza dal radar
rc_srp = ecef_to_rc(SRP_ECF)[0]
print(f"\nSRP nella griglia SLC: riga {rc_srp[0]:.2f}, colonna {rc_srp[1]:.2f} (SCP {R0}, {C0}); SRP fuori dal piano obliquo di {(SRP_ECF - SCP) @ NORMAL:+.3f} m; SCP - SRP lungo la verticale {(SCP - SRP_ECF) @ UP:+.3f} m")
g_scp = geom(SCP) / 2; g_srp = geom(SRP_ECF) / 2
i1 = int(np.argmin(g_scp)); i2 = int(np.argmin(g_srp))
print(f"distanza minima: SCP {g_scp[i1]:.3f} m a t = {t[i1]:.3f}; SRP {g_srp[i2]:.3f} m a t = {t[i2]:.3f}; differenza {g_scp[i1] - g_srp[i2]:+.3f} m = {(g_scp[i1] - g_srp[i2]) / SP[1]:+.2f} colonne")
d = g_scp - g_srp
co = np.polyfit(t - t[ic], d, 2)
print(f"SCP meno SRP lungo l'apertura: costante {co[2]:+.3f} m, pendenza {co[1]:+.5f} m/s, curvatura {co[0]:+.3e} m/s^2; escursione {d.min():+.3f}..{d.max():+.3f} m")
print(f"confronto: (TDTropo + 2 x 0,45 m)/2 = {(1.861515e-8 * C + 0.9) / 2:.3f} m = {(1.861515e-8 * C + 0.9) / 2 / SP[1]:.2f} colonne; 0,45 m = {0.45 / SP[1]:.2f} colonne; TxTime1 * c = {P.tx_t[0] * C:.6f} m")
