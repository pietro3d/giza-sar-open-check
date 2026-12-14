"""Prova del codice PRIMA del sigillo, su dati che non sono quelli di questa prova: la mappa «ba10» del 3 dicembre (banco a 1 Hz, K=3360, W=1990, F1,
2 componenti), ricalcolata qui con varianti() con b/a > 0,10, Track 1, P 1, deve essere uguale a quella salvata dal 44."""
import sys
sys.path.insert(0, "/home/pietro/giza_sar_per_codex/46_banco_k1700_20261206/prog")
import os; os.environ["SAR_K"] = "3360"
from lib46 import *
scena, _, _ = an.comuni()
with np.load(Q44 / "tracking" / "K3360_manu_reale_intera.npz") as d:
    q = an.correggi(d, "F1", scena.passo)
kz = an.numeri_onda("intera")
s, b = filtri.linea(q, kz, Z, 1990)
v = varianti(s, b)
vecchia = an.carica_mappa("manu_reale_intera", "nominale", "F1", "ar", 1990, "ba10")
aperta = an.carica_mappa("manu_reale_intera", "nominale", "F1", "ar", 1990, "aperta")
print("ba10 nuova contro salvata, differenza massima:", float(np.abs(v[(0.10, 1, 1)] - vecchia).max()), "scala", float(vecchia.max()))
print("aperta nuova contro salvata, differenza massima:", float(np.abs(v[("aperta",)] - aperta).max()), "scala", float(aperta.max()))
