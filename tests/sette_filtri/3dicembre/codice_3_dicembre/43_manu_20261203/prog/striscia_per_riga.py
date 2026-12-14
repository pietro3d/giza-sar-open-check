"""Controllo mio (3/12/2026): quanti pixel forti stanno sulla stessa linea di azimut nella striscia vera (colonne di range 13755-14240).
Sola lettura."""
import sys, os
sys.dont_write_bytecode = True
R = '/home/pietro/giza_sar_per_codex/42_sette_filtri_20261201/replica'
os.chdir(R); sys.path.insert(0, R)
import numpy as np, scene
S = scene.Scena('X50')
a = np.abs(S.leggi(np.array([0, 13755]), np.array([76182, 14240])))
print('forma (azimut, range):', a.shape)
rms = np.sqrt((a**2).mean()); print('rms', rms)
for f in (10, 30):
    m = a > f * rms
    per = m.sum(axis=1)
    print(f'sopra {f} x rms: {int(m.sum())} pixel su {a.size}; linee di azimut con almeno 1: {(per>0).sum()} su {len(per)}; massimo sulla stessa linea di azimut: {per.max()} su {a.shape[1]} (linea {per.argmax()}); linee con almeno 5: {(per>=5).sum()}, con almeno 20: {(per>=20).sum()}, con almeno 50: {(per>=50).sum()}')
# energia per linea di azimut rispetto alla fila piantata: somma dei moduli quadri
e = (a**2).sum(axis=1)
print(f'energia per linea di azimut (somma di |s|^2 su 485 colonne): mediana {np.median(e)/rms**2:.0f} rms^2, massimo {e.max()/rms**2:.0f} rms^2 alla linea {e.argmax()}')
print(f'fila piantata: 485 punti a 30 x rms = {485*900} rms^2; a 10 x rms = {485*100} rms^2 (ampiezza di picco, dalla definizione in traccia_riflettore.py)')
for f, en in ((30, 485*900), (10, 485*100)):
    print(f'  linee di azimut vere con energia almeno pari alla fila x{f}: {(e/rms**2 >= en).sum()}; almeno 1/10: {(e/rms**2 >= en/10).sum()}')
