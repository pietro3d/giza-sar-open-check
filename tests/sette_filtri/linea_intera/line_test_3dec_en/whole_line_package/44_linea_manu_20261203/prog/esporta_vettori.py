"""Esporta in CSV gli spostamenti grezzi di alcune posizioni della linea GCF5-GCF6 e la correzione dei fianchi F1,
per il confronto modulo per modulo che propone Seyfzadeh (registrazione, correzione dei fianchi, fuoco). K = 3360."""
import os
os.environ["SAR_K"] = "3360"
from comune import *
import analisi as an
from biondistyle_20260923.chain import geometric_median
S = Scena("X50")
d = np.load(QUI / "tracking" / "K3360_manu_reale_intera.npz")
k = np.arange(3360)
centro_R = k - 3360 / 2                                   # Hz, centro della maschera R della coppia k (O sta 1 Hz più su)
rif = d["y_f1"][..., :2]
c = geometric_median(rif, iterations=100).mean(axis=1)    # C(k) in pixel (azimut, range)
(QUI / "vettori").mkdir(exist_ok=True)
for p in (0, 74, 131, 137, 142, 148):
    y = d["y_centro"][:, p]
    q = (y[:, :2] - c) * S.passo
    tab = np.column_stack([k + 1, centro_R, centro_R + 1, y[:, 0], y[:, 1], y[:, 2], c[:, 0], c[:, 1], q[:, 0], q[:, 1]])
    np.savetxt(QUI / "vettori" / f"vectors_P{p:03d}_K3360.csv", tab, delimiter=",", fmt=["%d", "%.1f", "%.1f", "%.6f", "%.6f", "%.6f", "%.6f", "%.6f", "%.9f", "%.9f"],
               header="pair,R_centre_Hz,O_centre_Hz,Y_azimuth_px,Y_range_px,match_quality,C_azimuth_px,C_range_px,q_azimuth_m,q_range_m", comments="")
px = np.column_stack([np.arange(NPOS), d["pixel_centro"]])
np.savetxt(QUI / "vettori" / "placement_pixels.csv", px, delimiter=",", fmt="%d", header="P,azimuth_column,range_row", comments="")
f1 = np.concatenate([np.column_stack([np.full(10, s), np.arange(10), d["pixel_f1"][s]]) for s in (0, 1)])
np.savetxt(QUI / "vettori" / "flank_patches_pixels.csv", f1, delimiter=",", fmt="%d", header="side(0=north 1=south),patch,azimuth_column,range_row", comments="")
print("rms di Y in pixel a P142 (azimut, range):", np.sqrt((d["y_centro"][:, 142, :2] ** 2).mean(axis=0)), "| rms di C:", np.sqrt((c ** 2).mean(axis=0)),
      "| rms di q in micron:", 1e6 * np.sqrt((((d["y_centro"][:, 142, :2] - c) * S.passo) ** 2).mean(axis=0)))
print(sorted(os.listdir(QUI / "vettori")))
