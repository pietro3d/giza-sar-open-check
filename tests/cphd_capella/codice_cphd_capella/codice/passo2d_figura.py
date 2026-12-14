"""Figura del quadro d'insieme: ampiezza in dB, contorno di Cheope, assi in metri dal centro di Cheope."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from comune import *
from passo2d_quadro import enu_to_rc, LUOGHI, SPIGOLI, SP, HB

q = json.load(open(f"{DERIVATI}/slc_1004_quadro.json"))
med = np.load(f"{DERIVATI}/slc_1004_quadro_media.npy")
cc = enu_to_rc(LUOGHI["Cheope centro"])[0]
# coordinate in metri dal centro di Cheope: azimut (lungo le righe, verso NO) e distanza obliqua (verso NE, lontano dal radar)
az = ((q["r_lo"] + (np.arange(med.shape[0]) + 0.5) * q["BR"]) - cc[0]) * SP[0]
rg = ((q["c_lo"] + (np.arange(med.shape[1]) + 0.5) * q["BC"]) - cc[1]) * SP[1]
db = 10 * np.log10(med + 1e-3)
v0, v1 = np.percentile(db, [5, 99.7])


def disegna(nome, xlim, ylim, size=(16, 16), extra=None):
    fig, ax = plt.subplots(figsize=size, dpi=110)
    ax.imshow(db, origin="lower", extent=[rg[0], rg[-1], az[0], az[-1]], cmap="gray", vmin=v0, vmax=v1, aspect="equal", interpolation="nearest")
    for nomep, base in (("Cheope", np.zeros(3)),):
        s = enu_to_rc(SPIGOLI + base); a = enu_to_rc(base + np.array([0, 0, 138.5]))[0]
        sx, sy = (s[:, 1] - cc[1]) * SP[1], (s[:, 0] - cc[0]) * SP[0]
        ax.plot(sx, sy, "-", color="yellow", lw=0.8)
        apx, apy = (a[1] - cc[1]) * SP[1], (a[0] - cc[0]) * SP[0]
        for i in range(4):
            ax.plot([sx[i], apx], [sy[i], apy], "-", color="yellow", lw=0.5)
        for i, n in enumerate(["SO", "SE", "NE", "NO"]):
            ax.text(sx[i], sy[i], n, color="yellow", fontsize=8)
    for k, v in LUOGHI.items():
        rc = enu_to_rc(v)[0]
        x, y = (rc[1] - cc[1]) * SP[1], (rc[0] - cc[0]) * SP[0]
        if xlim[0] < x < xlim[1] and ylim[0] < y < ylim[1]:
            ax.plot(x, y, "+", color="cyan", ms=8); ax.text(x + 5, y + 5, k, color="cyan", fontsize=8)
    if extra:
        extra(ax)
    ax.set_xlim(xlim); ax.set_ylim(ylim)
    ax.set_xlabel("distanza obliqua dal centro di Cheope, m (a destra = lontano dal radar, verso NE)")
    ax.set_ylabel("azimut dal centro di Cheope, m (in alto = verso NO)")
    ax.grid(color="red", alpha=0.25, lw=0.4)
    ax.set_xticks(np.arange(np.ceil(xlim[0] / 100) * 100, xlim[1], 100)); ax.set_yticks(np.arange(np.ceil(ylim[0] / 100) * 100, ylim[1], 100))
    fig.tight_layout(); fig.savefig(nome); plt.close(fig)


if __name__ == "__main__":
    out = f"{DERIVATI}/fig"
    disegna(f"{out}/quadro_tutto.png", (rg[0], rg[-1]), (az[0], az[-1]))
    disegna(f"{out}/quadro_cheope.png", (-320, 320), (-320, 320), size=(14, 14))
    disegna(f"{out}/quadro_fascia.png", (-200, 250), (-1050, 1050), size=(7, 22))
    print(rg[0], rg[-1], az[0], az[-1], v0, v1)
