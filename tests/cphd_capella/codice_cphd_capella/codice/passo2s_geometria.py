"""Passo 2s (a): geometria delle facce di Cheope viste dal radar. Solo metadati orbitali e la geometria sigillata
l'11/10 (piani di Petrie: semi-lato 115,175 m, apice 146,6 m, tronco a 138,5 m, facce ai punti cardinali, pavimento a
75,0 m sull'ellissoide). Nessun campione del segnale.

Per ogni faccia: incidenza locale a inizio, meta' e fine ripresa; illuminata secondo la regola sigillata (<= 60 gradi);
quanto la faccia si schiaccia nell'immagine (area nel piano obliquo per unita' di area della faccia = |nu . n_ob|, con
n_ob la normale al piano obliquo a meta' ripresa); se e' rovesciata (la cima piu' vicina al radar della base);
riquadro di righe e colonne della SLC che occupa.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from comune import *
from slcgeo import *

H, APEX, TOP = 230.35 / 2, 146.6, 138.5
K = APEX / H
NORMALI = {"nord": (0, K, 1), "sud": (0, -K, 1), "est": (K, 0, 1), "ovest": (-K, 0, 1)}
P = PVP()
ok = P.valid
tm = 0.5 * (P.t[0] + P.t[-1])
c = enu_to_ecef([0, 0, 0])[0]


def vista(t, p=c):
    s = np.array([np.interp(t, P.t, 0.5 * (P.tx[:, i] + P.rc[:, i])) for i in range(3)]) - p
    return BASIS @ (s / np.linalg.norm(s)), np.linalg.norm(s)


print(f"tempi {P.t[0]:.3f} .. {P.t[-1]:.3f} s, meta' {tm:.3f}")
for nome, t in (("inizio", P.t[0]), ("meta'", tm), ("fine", P.t[-1])):
    l, r = vista(t)
    print(f"{nome:7s} verso il satellite (E,N,U) = {l[0]:+.4f} {l[1]:+.4f} {l[2]:+.4f}; incidenza {np.degrees(np.arccos(l[2])):.3f} gradi;"
          f" azimut del satellite {np.degrees(np.arctan2(l[0], l[1])) % 360:.2f} gradi da Nord; distanza {r:.1f} m")
l0, _ = vista(tm)
l1, _ = vista(tm + 0.5); lm1, _ = vista(tm - 0.5)
dl = l1 - lm1; e_az = dl - (dl @ l0) * l0; e_az /= np.linalg.norm(e_az)       # direzione del moto apparente, perpendicolare alla vista
n_ob = np.cross(l0, e_az); n_ob = n_ob if n_ob[2] > 0 else -n_ob               # normale al piano obliquo, verso l'alto
print(f"normale al piano obliquo a meta' (E,N,U) = {n_ob[0]:+.4f} {n_ob[1]:+.4f} {n_ob[2]:+.4f}; dai metadati della SLC = "
      + " ".join(f"{v:+.4f}" for v in BASIS @ (NORMAL if (BASIS @ NORMAL)[2] > 0 else -NORMAL)))
print(f"asse delle righe della SLC (E,N,U) = " + " ".join(f"{v:+.4f}" for v in BASIS @ AX[0]) + "; asse delle colonne = "
      + " ".join(f"{v:+.4f}" for v in BASIS @ AX[1]))

print("\nfaccia  incidenza locale (inizio, meta', fine)  illuminata  |nu.n_ob|  area immagine/area in pianta  rovesciata  righe SLC      colonne SLC")
for f, v in NORMALI.items():
    nu = np.array(v, float); nu /= np.linalg.norm(nu)
    inc = [np.degrees(np.arccos(vista(t)[0] @ nu)) for t in (P.t[0], tm, P.t[-1])]
    # vertici della faccia: due angoli di base e i due angoli della piattaforma
    sx = {"nord": [(-H, H, 0), (H, H, 0)], "sud": [(-H, -H, 0), (H, -H, 0)], "est": [(H, -H, 0), (H, H, 0)], "ovest": [(-H, -H, 0), (-H, H, 0)]}[f]
    ht = H * (1 - TOP / APEX)
    tp = {"nord": [(-ht, ht, TOP), (ht, ht, TOP)], "sud": [(-ht, -ht, TOP), (ht, -ht, TOP)], "est": [(ht, -ht, TOP), (ht, ht, TOP)], "ovest": [(-ht, -ht, TOP), (-ht, ht, TOP)]}[f]
    vv = np.array(sx + tp, float)
    rc = enu_to_rc(vv)
    # distanza obliqua relativa (lungo -l0): la cima e' piu' vicina della base?
    d_base = -(np.array(sx, float) @ l0).mean(); d_cima = -(np.array(tp, float) @ l0).mean()
    print(f"{f:6s}  {inc[0]:6.2f} {inc[1]:6.2f} {inc[2]:6.2f}                 {'si' if inc[1] <= 60 else 'no':3s}        {abs(nu @ n_ob):.4f}     {abs(nu @ n_ob) / nu[2]:.4f}"
          f"                       {'si' if d_cima < d_base else 'no':3s}       {rc[:, 0].min():8.0f}..{rc[:, 0].max():8.0f}  {rc[:, 1].min():6.0f}..{rc[:, 1].max():6.0f}")
    print("        vertici (riga, colonna): " + "; ".join(f"({a:.0f}, {b:.0f})" for a, b in rc))
rc0 = enu_to_rc([[0, 0, 0], [0, 0, TOP]])
print(f"\ncentro a terra: riga {rc0[0, 0]:.1f} colonna {rc0[0, 1]:.1f}; centro della piattaforma: riga {rc0[1, 0]:.1f} colonna {rc0[1, 1]:.1f}")
print(f"passi della SLC: righe {SP[0]:.6f} m, colonne {SP[1]:.6f} m; SCP riga {SCP_RC[0]:.1f} colonna {SCP_RC[1]:.1f}")
