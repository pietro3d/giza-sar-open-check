"""Taratura PRIMA del sigillo, sulla sua figura (P=10, b/a>0,3, W=1300) riletta dai colori, 0-50 m: cosa dicono le mie statistiche sulla SUA mappa.
Non tocca nessun dato nostro. La figura arriva a 50 m: per le statistiche con zmax maggiore di 50 la mappa è riempita di zeri."""
import sys, json
sys.path.insert(0, "/home/pietro/giza_sar_per_codex/46_banco_k1700_20261206/prog")
from lib46 import *
M = np.load(Q46 / "sua_figura/matrice_P10.npz")["M"]
M = np.where(M >= 0.02 * 0.0254, M, 0.)      # sotto il 2% della scala è rumore JPEG (come nella lettura del 26/11), diventa 0
m = np.zeros((149, len(Z))); m[:, :M.shape[1]] = M
r = {}
for p0, nome in ((131, "P131-143"), (134, "P134-146")):
    for zmax in (35., 50.):
        r[f"{nome}|z<={zmax:g}"] = striscia(m, p0, zmax)
r["componenti"] = componenti(m, 50.)
r["componente_su_P134-146"] = componente_su(m, 134, 146, 50.)
r["posizione_normalizzata_sg"] = sg.posizione(sg.normalizza(m))
r["celle_accese_%"] = float(100 * (M > 0).mean())
(Q46 / "esiti").mkdir(exist_ok=True)
(Q46 / "esiti" / "TARATURA_sua_figura_prima_del_sigillo.json").write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n")
print(json.dumps(r, indent=1, ensure_ascii=False))
