"""Ingrandimento dell'ampiezza SLC attorno alle traslazioni candidate del controllo."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from comune import *
S = Scena("X50")
A0, A1, R0, R1 = int(sys.argv[1]), int(sys.argv[2]), 13200, 14336
amp = np.abs(S.leggi(np.array([A0, R0]), np.array([A1, R1])))**2
fa, fr = 3, 2
p = amp[:amp.shape[0]//fa*fa, :amp.shape[1]//fr*fr].reshape(amp.shape[0]//fa, fa, amp.shape[1]//fr, fr).mean(axis=(1, 3))
db = 10*np.log10(p + 1e-9)
fig, ax = plt.subplots(figsize=(20, 11))
ax.imshow(db.T, cmap="gray", vmin=np.percentile(db, 2), vmax=np.percentile(db, 99.7), extent=[A0, A0+p.shape[0]*fa, R0+p.shape[1]*fr, R0], aspect="auto", interpolation="nearest")
L = pixel_linea(np.arange(NPOS, dtype=float))
for d in [int(x) for x in sys.argv[4:]]:
    ax.plot(L[:, 0] - d, L[:, 1], color="#ffee00" if d else "#ff00ff", lw=1.0, ls="--")
    for s in (-76, 76):
        ax.plot(L[:, 0] - d + s, L[:, 1], color="#ffee00" if d else "#ff00ff", lw=0.5, ls=":")
    ax.annotate(f"-{d}", (L[0, 0]-d, L[0, 1]), color="#ffee00", fontsize=9, xytext=(3, 10), textcoords="offset points")
ax.set_xlim(A0, A1); ax.set_ylim(R1, R0)
ax.set_xlabel("azimut (colonna del TIFF)"); ax.set_ylabel("range (riga del TIFF)")
fig.savefig(QUI / f"fig/{sys.argv[3]}.png", dpi=80, bbox_inches="tight"); print("ok")
