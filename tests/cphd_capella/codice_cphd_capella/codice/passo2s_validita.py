"""Passo 2s (c): condizioni di validita' per le immagini delle facce, calcolate. Solo tempi e posizioni degli impulsi
e la geometria sigillata l'11/10. Nessun campione del segnale.

1. Il tassello 'cheope' (centro a terra, 2048 celle, media di 4 ms con finestra di Hann) regge i punti delle facce fino
   a 138,5 m? Per angoli, spigoli e cima: scarto Doppler rispetto al centro del tassello lungo la ripresa, perdita della
   media di 4 ms, e celle di distanza occupate (devono stare entro +-1000 dal centro).
2. Quanto separa la curvatura dell'apertura lungo la normale al piano obliquo? Risposta in un punto P a un bersaglio
   fermo in Q = P + s * normale: |media_t sinc(du) exp(j 2 pi fc dtau)|, larghezza a meta' potenza in s.
   Sulla faccia sud la normale giace nella faccia (0,2 gradi): e' la risoluzione lungo la striscia.
   Sulla faccia ovest esce dalla faccia di 5,5 gradi: moltiplicata per |nu . n| e' la profondita' di fuoco verso l'interno.
3. Faccia sud, griglia (riga, quota) di passo2s_facce.py: risposta a un bersaglio spostato di (righe, quota).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import DTAU, FC_EFF, LAM_EFF
from comune import *
from slcgeo import *

H, APEX, TOP = 230.35 / 2, 146.6, 138.5
K = APEX / H; NN = np.hypot(K, 1.0)
NU = {"ovest": np.array([-K, 0, 1]) / NN, "sud": np.array([0, -K, 1]) / NN}
TW = 0.004
P = PVP()
t = np.arange(P.t[0] + 0.002, P.t[-1] - 0.002, 0.01)
tx = np.column_stack([np.interp(t, P.t, P.tx[:, i]) for i in range(3)])
rc = np.column_stack([np.interp(t, P.t, P.rc[:, i]) for i in range(3)])
c = enu_to_ecef([0, 0, 0])[0]


def tau(p):
    """(Np, Nt) ritardo andata e ritorno in secondi."""
    p = np.atleast_2d(p)
    return (np.linalg.norm(tx[None] - p[:, None], axis=2) + np.linalg.norm(rc[None] - p[:, None], axis=2)) / C


def hann_db(f):
    x = np.abs(f) * TW
    return 20 * np.log10(np.abs(np.sinc(x) / (1 - x ** 2)))


print("== 1. Punti delle facce contro il tassello 'cheope'")
ht = H * (1 - TOP / APEX); hm = H * 0.5
pts = {"angolo SO base": (-H, -H, 0), "angolo NO base": (-H, H, 0), "angolo SE base": (H, -H, 0),
       "ovest, cima sud": (-ht, -ht, TOP), "ovest, cima nord": (-ht, ht, TOP), "sud, cima est": (ht, -ht, TOP),
       "ovest, meta' spigolo NO": (-hm, hm, APEX / 2), "sud, meta' spigolo SE": (hm, -hm, APEX / 2),
       "ovest, centro": (-hm, 0, APEX / 2), "sud, centro": (0, -hm, APEX / 2)}
tc = tau(c)[0]
for nome, x in pts.items():
    d = tau(enu_to_ecef(x))[0] - tc
    fd = FC_EFF * np.gradient(d, t)                       # Hz, scarto Doppler rispetto al centro del tassello
    u = d / DTAU
    print(f"{nome:26s} Doppler {fd.min():+7.1f}..{fd.max():+7.1f} Hz, perdita peggiore {hann_db(np.abs(fd).max()):+.2f} dB;"
          f" celle {u.min():+7.1f}..{u.max():+7.1f}")

print("\n== 2. Separazione lungo la normale al piano obliquo (curvatura dell'apertura)")
n_enu = BASIS @ NORMAL; n_enu = n_enu if n_enu[2] > 0 else -n_enu
S = np.arange(-60, 60.01, 0.25)
for f, x in (("sud", (0, -hm, APEX / 2)), ("sud", (-60, -H + 20 / K, 20)), ("sud", (30, -H + 110 / K, 110)),
             ("ovest", (-hm, 0, APEX / 2)), ("ovest", (-H + 20 / K, 60, 20)), ("ovest", (-H + 110 / K, -10, 110))):
    x = np.array(x, float)
    q = x[None] + S[:, None] * n_enu[None]
    d = tau(enu_to_ecef(q)) - tau(enu_to_ecef(x))
    I = np.abs((np.sinc(d / DTAU) * np.exp(2j * np.pi * FC_EFF * d)).mean(1))
    db = 20 * np.log10(I / I.max())
    ok = S[db >= -3.0]
    lontano = db[np.abs(S) >= 40].max()
    print(f"{f:5s} P = ({x[0]:+7.1f}, {x[1]:+7.1f}, {x[2]:5.1f}): larghezza a -3 dB {ok.max() - ok.min():.2f} m lungo la normale"
          f" ({(ok.max() - ok.min()) * n_enu[2]:.2f} m in quota, {(ok.max() - ok.min()) * abs(NU[f] @ n_enu):.2f} m perpendicolare alla faccia);"
          f" a 10 m {db[np.argmin(np.abs(S - 10))]:.1f} dB, a 20 m {db[np.argmin(np.abs(S - 20))]:.1f} dB, oltre 40 m al massimo {lontano:.1f} dB")

print("\n== 3. Faccia sud, griglia (riga, quota): risposta a un bersaglio spostato")
g = (BASIS @ AX[0]) / SP[0]
A = SCP_RC[0] + ((ORIGIN - SCP) @ AX[0]) / SP[0]
def sud(riga, z):
    n = z / K - H
    e = (riga - A - n * g[1] - z * g[2]) / g[0]
    return np.stack([e, n, z], axis=-1)
DR = np.arange(-120, 121, 1.0); DZ = np.arange(-30, 30.01, 0.5)
for z0, e0 in ((20.0, -60.0), (APEX / 2, 0.0), (110.0, 15.0)):
    r0 = float(enu_to_rc([e0, z0 / K - H, z0])[0, 0])
    x0 = sud(r0, z0)
    tp = tau(enu_to_ecef(x0))
    R = np.zeros((len(DR), len(DZ)))
    for j, dz in enumerate(DZ):
        q = sud(r0 + DR, np.full(len(DR), z0 + dz))
        d = tau(enu_to_ecef(q)) - tp
        R[:, j] = np.abs((np.sinc(d / DTAU) * np.exp(2j * np.pi * FC_EFF * d)).mean(1))
    R /= R.max()
    cresta = R.max(0); dove = DR[R.argmax(0)]
    db = 20 * np.log10(cresta)
    ok = DZ[db >= -3.0]
    riga0 = 20 * np.log10(R[:, len(DZ) // 2]); okr = DR[riga0 >= -3.0]
    print(f"P = ({x0[0]:+7.1f}, {x0[1]:+7.1f}, {x0[2]:5.1f}) riga {r0:.0f}: lungo la quota -3 dB su {ok.max() - ok.min():.1f} m; cresta a +-10 m di quota "
          f"{db[np.argmin(np.abs(DZ + 10))]:.1f} / {db[np.argmin(np.abs(DZ - 10))]:.1f} dB (righe {dove[np.argmin(np.abs(DZ + 10))]:+.0f} / {dove[np.argmin(np.abs(DZ - 10))]:+.0f}),"
          f" a +-30 m {db[0]:.1f} / {db[-1]:.1f} dB (righe {dove[0]:+.0f} / {dove[-1]:+.0f}); lungo le righe -3 dB su {okr.max() - okr.min():.0f} righe")
