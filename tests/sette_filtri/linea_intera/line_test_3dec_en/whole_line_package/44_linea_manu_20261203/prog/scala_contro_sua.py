"""Esplorativa (dopo il calcolo, non nel protocollo): con quale fattore di scala in quota la nostra mappa somiglia di più alla sua figura 07,
e di quante posizioni va spostata lungo la linea. Serve a capire se il suo fuoco e il nostro danno le stesse quote."""
import os, sys
os.environ.setdefault("SAR_K", "3360")
from comune import *
import analisi as an, sagome as sg
from scipy import stats
m7 = an.fig07(); n7, nz = m7.shape
Z = sg.Z[:nz]
v = Z >= 8.0
for fianco, comp in (("F1", "ar"), ("F1", "r")):
    t = an.carica_mappa("manu_reale_intera", "nominale", fianco, comp, an.W1)
    ris = []
    for g in np.round(np.arange(0.80, 1.251, 0.01), 2):
        # valore della nostra mappa alla quota g*z, messo alla quota z della sua
        tt = np.stack([np.interp(Z * g, sg.Z, t[i]) for i in range(n7)])
        ris.append((g, stats.spearmanr(tt[:, v].ravel(), m7[:, v].ravel()).statistic))
    g0, r0 = max(ris, key=lambda x: x[1])
    print(fianco, comp, "| fattore migliore", g0, "rho %.3f" % r0, "| a 1,00: %.3f" % dict(ris)[1.0], "| a 0,95: %.3f, a 1,05: %.3f, a 0,90: %.3f, a 1,10: %.3f" % tuple(dict(ris)[x] for x in (0.95, 1.05, 0.9, 1.1)))
    sp = [(s, stats.spearmanr(np.roll(t[:n7, :nz], s, axis=0)[:, v].ravel(), m7[:, v].ravel()).statistic) for s in range(-6, 7)]
    print("   spostamento lungo la linea (posizioni, rho):", [(s, round(r, 3)) for s, r in sp])
    dz = [(d, stats.spearmanr(np.stack([np.interp(Z + d, sg.Z, t[i]) for i in range(n7)])[:, v].ravel(), m7[:, v].ravel()).statistic) for d in np.arange(-3, 3.01, 0.5)]
    print("   spostamento in quota (m, rho):", [(float(d), round(r, 3)) for d, r in dz])
