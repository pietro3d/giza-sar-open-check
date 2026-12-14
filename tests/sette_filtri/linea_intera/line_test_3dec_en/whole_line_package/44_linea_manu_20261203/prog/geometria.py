"""Geometria della prova: 149 posizioni, riquadri dei fianchi (3 disposizioni), scala del fuoco. Sola lettura dei dati SAR."""
import json
import numpy as np
from comune import *
from focalizzazione import FuocoGeometrico
import banco

S = Scena("X50")
t = np.arange(NPOS, dtype=float)
enu = punti_enu(t)
pix_suo = pixel_linea(t)
pix_nostro = S.proietta(enu)
print("passo (azimut, range) m:", S.passo.tolist(), "| PRF", S.prf, "| banda", S.banda, "| T", S.T)
print("scarto fra i suoi pixel interpolati e la nostra proiezione dei punti ENU: max |d azimut| %.2f px, max |d range| %.2f px"
      % tuple(np.abs(pix_suo - pix_nostro).max(axis=0)))
centri = np.rint(pix_suo).astype(int)
print("P0", centri[0], "P74", centri[74], "P131", centri[131], "P142", centri[142], "P148", centri[148], "| centri distinti:", len(np.unique(centri, axis=0)))
print("passo medio fra posizioni: azimut %.3f px, range %.3f px" % tuple(np.diff(pix_suo, axis=0).mean(axis=0)))

# perpendicolare orizzontale alla linea (a sinistra andando da GCF5 a GCF6 = verso nord-nordest)
d = enu[-1] - enu[0]; d[2] = 0; d /= np.linalg.norm(d)
perp = np.array([-d[1], d[0], 0.])
print("direzione della linea (E, N):", d[:2].round(4).tolist(), "azimut geografico %.1f gradi" % np.degrees(np.arctan2(d[0], d[1])))
tf = np.linspace(0, NPOS - 1, 10)
ef = punti_enu(tf)
for dist in (5.0,):
    for segno in (+1, -1):
        p = S.proietta(ef + segno * dist * perp)
        print("fianco a %+.0f m (perpendicolare al suolo): scarto dal centro in pixel (azimut, range), media" % (segno * dist),
              (p - pixel_linea(tf)).mean(axis=0).round(2).tolist())

geo = FuocoGeometrico(S, json.loads((R42 / "replica/ice/ice_slc.json").read_text())["properties"])
kz, g = geo.numeri_onda(enu, 0, 0)
passo = np.abs(np.diff(kz["lineare"], axis=1)).mean(axis=1)       # rad/m per coppia
cicli_per_m = passo / (2 * np.pi)
print("K del banco:", banco.K, "| s al look centrale: min %.5f max %.5f m s" % (g["s_centro_mediana_m_s"], g["s_centro_mediana_m_s"]))
print("metri di profondita' per pixel di azimut (1/(cicli per coppia per metro * PRF)): min %.5f max %.5f"
      % ((1 / (cicli_per_m * S.prf)).min(), (1 / (cicli_per_m * S.prf)).max()))
print("geometria:", {k: v for k, v in g.items()})
