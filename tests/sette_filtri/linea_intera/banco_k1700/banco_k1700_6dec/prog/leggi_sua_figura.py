"""Rilegge dai colori la figura di Seyfzadeh (commento YouTube del 4/12/2026, link https://flic.kr/p/2sR66ZL): «Osiris GCF5-GCF6, X50 2 Hz B-shift,
W=1300, P=10, b/a>0.3», profondità nominale 0-50 m, mappa magma di matplotlib, barra fino a 0,0254 (tacche a 0,000 ... 0,025 ogni 0,005).
Assi letti dai segni sull'immagine (1024x545): x 0 m a px 58, 140 m a px 824 (5,4667 px/m); y 0 m a px 128, 50 m a px 439 (6,21 px/m).
Valori ricavati dai colori: lettura approssimata, non i dati originali. Uscita sua_figura/matrice_P10.npz: (149 posizioni, 100 quote da 0,5 m)."""
import numpy as np
from PIL import Image
from matplotlib import colormaps
Q = "/home/pietro/giza_sar_per_codex/46_banco_k1700_20261206/"
im = np.asarray(Image.open(Q + "sua_figura/flickr_2sR66ZL_55689472546_b.jpg").convert("RGB")).astype(float)
LUT = colormaps["magma"](np.linspace(0, 1, 256))[:, :3] * 255
VMAX = 0.025 + 5 / 61 * 0.005          # la barra parte dalla tacca 0,025 a y=134 e arriva a y=129
PXM, X0, PYM, Y0 = (824 - 58) / 140, 58.0, (439 - 128) / 50, 128.0
def val(P):
    d = ((P[..., None, :] - LUT) ** 2).sum(-1)
    return d.argmin(-1) / 255.0 * VMAX
M = np.zeros((149, 100))
for j in range(149):
    a, b = int(round(X0 + (j - .5) * PXM)), int(round(X0 + (j + .5) * PXM))
    a, b = max(a, 57), min(b, 867)
    for i in range(100):
        ya, yb = int(round(Y0 + i * .5 * PYM)), int(round(Y0 + (i + 1) * .5 * PYM))
        yb = max(yb, ya + 1)
        M[j, i] = val(im[ya:yb, a:b].reshape(-1, 3)).mean()
np.savez_compressed(Q + "sua_figura/matrice_P10.npz", M=M, vmax=VMAX)
print("max letto", M.max(), "celle > 0,0005:", int((M > 5e-4).sum()), "su", M.size)
ij = np.unravel_index(M.argmax(), M.shape); print("massimo a P", ij[0], "quota", (ij[1] + .5) * .5)
