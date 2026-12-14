"""Passo 2w (a): prova che bp.proietta e' l'aggiunto di bp.retroproietta, sul TERRENO (tassello pianoro_ovest).

<B y, v> = <y, B^H v>, con y il grezzo vero, B la retroproiezione senza la divisione per il numero di impulsi,
v valori complessi a caso in 2.000 punti a caso della finestra del paragrafo 13, su 48 impulsi sparsi nell'apertura.
Caso A: stesse celle da tutte e due le parti (quelle che retroproietta sceglie da sola per quell'impulso): l'uguaglianza
        deve tornare alla precisione dei numeri a 32 bit.
Caso B: proietta con le celle dell'apertura intera, retroproietta con le sue: misura quanto pesa la scelta delle celle
        (l'interpolazione per riempimento di zeri e' periodica sulla finestra).
Solo terreno: nessun punto della piramide.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *
from slcgeo import *

rng = np.random.default_rng(20261110)
T = Tassello("pianoro_ovest", "tile_1004")
rr = 71359 + rng.uniform(-600, 600, 2000); cc = 5023 + rng.uniform(-64, 64, 2000)
p = rc_to_ecef(rr, cc, UP, 28.44)
assert np.linalg.norm(ecef_to_enu(p)[:, :2], axis=1).min() > 250.0
v = rng.normal(size=2000) + 1j * rng.normal(size=2000)
Nj = T.z.shape[0]
C0, C1 = celle_necessarie(T, p, slice(None), 24, "tcq")
print(f"impulsi {Nj}, celle dell'apertura intera {C0}..{C1} ({C1 - C0})")
for caso in "AB":
    sin = 0j; des = 0j; larg = []
    for j in np.linspace(0, Nj - 1, 48).astype(int):
        js = slice(j, j + 1)
        By = retroproietta(T, p, js=js, corr="tcq")                   # un impulso: la divisione e' per 1
        dY, a, b = proietta(T, p, v, js=js, celle=None if caso == "A" else (C0, C1), corr="tcq")
        y = np.asarray(T.z[j, a:b]); larg.append(b - a)
        sin += np.vdot(v, By); des += np.vdot(dY[0], y)
    print(f"caso {caso}: celle usate da proietta {min(larg)}..{max(larg)}\n   <v, B y>   = {sin:.8e}\n   <B^H v, y> = {des:.8e}\n   scarto relativo {abs(sin - des) / abs(sin):.2e}")
