"""Passo 2a: geometria dal solo PVP. Nessun campione del segnale.
1) dove sta Cheope rispetto al punto di riferimento; 2) da dove guarda il radar; 3) quanto si sfoca un punto
alto se lo si mette a fuoco come se stesse a terra (orbita non piana)."""
import numpy as np
from comune import *

P = PVP()
assert np.allclose(P.srp, SRP_ECF, atol=1e-3) and np.allclose(P.sc0, SC0) and np.allclose(P.scss, SCSS, rtol=1e-12), "PVP diverso dall'atteso"
n0 = int(np.argmin(P.r_srp)); t0 = P.t[n0]; T = P.t[-1] - P.t[0]
print(f"impulsi {len(P.t)}, validi {int(P.valid.sum())}, centro n0={n0} t0={t0:.4f} s, durata {T:.4f} s")
sat = ecef_to_enu(0.5 * (P.tx[n0] + P.rc[n0]))[0]
az = np.degrees(np.arctan2(sat[0], sat[1])) % 360
inc = np.degrees(np.arccos(sat[2] / np.linalg.norm(sat)))
print(f"satellite visto da Cheope al centro: azimut {az:.2f} gradi, incidenza {inc:.3f} gradi, distanza {np.linalg.norm(sat):.1f} m")
srp_enu = ecef_to_enu(SRP_ECF)[0]
print("punto di riferimento nel sistema di Cheope (E,N,U):", np.round(srp_enu, 2))
for name, p in [("centro base", (0, 0, 0)), ("cima 138,5", (0, 0, 138.5)), ("spigolo SO", (-115.175, -115.175, 0)),
                ("spigolo NE", (115.175, 115.175, 0)), ("spigolo NO", (-115.175, 115.175, 0)), ("spigolo SE", (115.175, -115.175, 0))]:
    d = P.dtoa(enu_to_ecef(p)[0])
    dop = np.gradient(d * FC, P.t)[n0]        # Hz, col segno del ritardo crescente
    print(f"  {name:12s} ritardo al centro {d[n0]*1e9:9.2f} ns = {d[n0]*C/2:8.2f} m in distanza; escursione sull'apertura {(d.max()-d.min())*C/2:7.2f} m; d(fase)/dt {dop:8.2f} Hz")
los = -sat / np.linalg.norm(sat)
normals = {"nord": (0, 1), "sud": (0, -1), "est": (1, 0), "ovest": (-1, 0)}
sl = np.arctan2(146.6, 115.175)
for f, (e, n) in normals.items():
    nv = np.array([e * np.sin(sl), n * np.sin(sl), np.cos(sl)])
    print(f"  faccia {f:5s}: incidenza locale {np.degrees(np.arccos(np.clip(-los @ nv, -1, 1))):6.2f} gradi")

# sfocatura per quota: punto vero a quota h, e punto a terra con la stessa distanza e lo stesso Doppler al centro
def hist(p):
    return P.dtoa(enu_to_ecef(p)[0]) * C / 2
tt = P.t - t0
for h in (1.0, 10.0, 50.0, 100.0, 138.5):
    target = hist((0, 0, h))
    g = np.array([0.0, 0.0])
    for _ in range(8):                         # Newton su (E,N) a terra: stessa distanza e stessa velocita' radiale a t0
        def f(g):
            r = hist((g[0], g[1], 0.0)) - target
            return np.array([r[n0], np.gradient(r, P.t)[n0]])
        f0 = f(g); J = np.column_stack([(f(g + dx) - f0) / 0.5 for dx in (np.array([0.5, 0]), np.array([0, 0.5]))])
        g = g - np.linalg.solve(J, f0)
    res = hist((g[0], g[1], 0.0)) - target
    co = np.polyfit(tt, res, 2)
    quad = co[0] * (T / 2) ** 2
    print(f"  quota {h:6.1f} m: gemello a terra a (E,N)=({g[0]:8.2f},{g[1]:8.2f}); errore quadratico ai bordi {quad*1000:8.2f} mm = {4*np.pi*quad/LAM:8.2f} rad; residuo oltre il quadratico {np.abs(res-np.polyval(co,tt)).max()*1000:.3f} mm")
