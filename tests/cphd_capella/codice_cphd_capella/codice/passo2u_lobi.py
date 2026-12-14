"""Passo 2u (a): dove cadono nell'immagine le copie di un punto che vibra. Solo geometria e tempi degli impulsi,
nessun campione del segnale (il tassello viene aperto ma si usano solo tempi e posizioni).

Un punto con fase beta*sin(2 pi f t) lascia due copie di ampiezza beta/2 spostate lungo le righe di f / (d f_az / dt).
Stampa: 1. righe di scarto per Hz lungo l'apertura; 2. sulla faccia sud (griglia riga, quota, rientro d) a quale d cade
la copia di un punto della linea a d = 0,6 m; 3. quanto si sposta d se la quota del pavimento o il centro sono sbagliati.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *
from slcgeo import *

H, APEX = 230.35 / 2, 146.6
K = APEX / H; NN = np.hypot(K, 1.0)
T = Tassello("cheope", "tile_1004")
g = np.gradient(T.f_az, T.t)                      # cicli per riga al secondo = Hz per riga di scarto
print(f"1. Hz per riga: inizio {g[50]:.5f}, meta' {g[len(g)//2]:.5f}, fine {g[-50]:.5f}; media {g.mean():.5f}; "
      f"in Hz per metro {g.min()/PASSO_RIGA_M:.4f}..{g.max()/PASSO_RIGA_M:.4f} (media {g.mean()/PASSO_RIGA_M:.4f})")
gm = abs(g.mean())
for f in (1.7, 2.0, 2.3, 2.6, 2.9, 3.3, 4.7, 7.3):
    print(f"   {f:.1f} Hz: {f/gm:6.1f} righe ({f/gm*PASSO_RIGA_M:.2f} m); sbavatura per la variazione lungo l'apertura {f/abs(g).min()-f/abs(g).max():.1f} righe")


def punto(e, z, d):
    """Punto della faccia sud a est e, quota z, profondita' d sotto il piano di Petrie (lungo la normale)."""
    n = z / K - H + d / (K / NN)
    return np.array([e, n, z])


print("2. faccia sud: (riga, colonna) della SLC di un punto a est e, quota z, profondita' d")
for e, z in ((0, 30), (-60, 30), (60, 30), (0, 90)):
    p0 = enu_to_rc(punto(e, z, 0.6))[0]
    dd = (enu_to_rc(punto(e, z, 1.6))[0] - p0)
    de = (enu_to_rc(punto(e + 1, z, 0.6))[0] - p0)
    dz = (enu_to_rc(punto(e, z + 1, 0.6))[0] - p0)
    # a riga + L e stessa colonna: d' = d + x, est spostato di y: L = y*de0 + x*dd0, 0 = y*de1 + x*dd1
    A = np.array([[de[0], dd[0]], [de[1], dd[1]]])
    y, x = np.linalg.solve(A, [1.0, 0.0])
    print(f"   e {e:+4d} z {z:3d}: per 1 m di d: {dd[0]:+7.2f} righe {dd[1]:+6.3f} colonne; per 1 m a est: {de[0]:+7.2f} righe {de[1]:+6.3f} col;"
          f" per 1 m di quota sul piano: {dz[0]:+6.2f} righe {dz[1]:+6.3f} col; una riga di scarto a colonna costante = {x*1000:+.3f} mm di d")
    for f in (1.7, 2.9, 3.3, 4.7, 7.3):
        print(f"      {f:.1f} Hz ({f/gm:5.1f} righe): la copia cade a d = 0,6 {x*f/gm:+.2f} e 0,6 {-x*f/gm:+.2f} m")
print(f"3. 1/NN = {1/NN:.4f}: un pavimento piu' basso di 1 m equivale a d piu' grande di {1/NN:.3f} m; K/NN = {K/NN:.4f}: un centro piu' a nord di 1 m equivale a d piu' piccolo di {K/NN:.3f} m")
