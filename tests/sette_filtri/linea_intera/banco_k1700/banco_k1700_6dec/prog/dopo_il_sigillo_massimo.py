"""DOPO il sigillo, non previsto: dove cade il punteggio massimo di ogni mappa a b/a 0,3, P=10, F1, e la massa nella finestra P25-37 a 26-42 m (il punto più luminoso della sua figura: P29, 29,75 m + 2,5 m)."""
import sys, json
sys.path.insert(0, "/home/pietro/giza_sar_per_codex/46_banco_k1700_20261206/prog")
from lib46 import *
out = {}
for n in ("manu_intera", "c1_intera", "manu_seconda", "manu_prima", "manu_rumore", "manu_mescolato", "manu_L1700", "c1_L1700"):
    for P in ("10", "5"):
        with np.load(Q46 / "mappe" / f"{n}_F1_W1300.npz") as d:
            m = d[f"0.3_1_{P}"]
        i = np.unravel_index(m.argmax(), m.shape)
        z = (Z >= 26) & (Z <= 42)
        mass = np.convolve(m[:, z].sum(axis=1), np.ones(13), mode="valid")
        out[f"{n}|P{P}"] = {"max": float(m.max()), "P": int(i[0]), "z": float(Z[i[1]]), "massa_P25_37_z26_42": float(mass[25]), "rango_di_P25_37": int((np.delete(mass, 25) >= mass[25]).sum())}
        print(n, P, out[f"{n}|P{P}"])
json.dump(out, open(Q46 / "esiti/DOPO_IL_SIGILLO_massimo.json", "w"), indent=1)
