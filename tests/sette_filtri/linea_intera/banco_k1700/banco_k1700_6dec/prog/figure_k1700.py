"""Figure della prova del 6/12/2026 (scritte dopo il sigillo, usano solo le mappe già calcolate). Uso: figure_k1700.py"""
import sys
sys.path.insert(0, "/home/pietro/giza_sar_per_codex/46_banco_k1700_20261206/prog")
from lib46 import *
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import letture_k1700 as L

MAPPE = Q46 / "mappe"
T = {"it": dict(t1="Mappe con b/a > 0,3, Track 1, F1: nostra linea vera a P=10 e P=5, la SUA figura a P=10 (letta dai colori, quota più 2,5 m), i controlli a P=10",
                x="posizione lungo la linea (m da GCF5)", y="quota apparente (m, nostra)", sua="La sua figura del 4 dicembre, P=10, quota sua più 2,5 m (lettura dai colori)",
                n=lambda s, p: f"{s}, b/a > 0,3, P={p}", rett="riquadro = striscia P131-143",
                t2="Mappa aperta K=1700, W=1300 contro la mappa del 4 dicembre (K=3360, W 1990), F1, 0-100 m", a1="K=1700, W=1300", a2="4 dicembre, K=3360, W=1990", a3="Differenza dei ranghi percentili"),
     "en": dict(t1="Maps with b/a > 0.3, Track 1, F1: our line at P=10 and P=5, HIS figure at P=10 (read from its colours, his depth plus 2.5 m), controls at P=10",
                x="position along the line (m from GCF5)", y="apparent depth (m, ours)", sua="His figure of 4 December, P=10, his depth plus 2.5 m (read from colours)",
                n=lambda s, p: f"{s}, b/a > 0.3, P={p}", rett="box = stretch P131-143",
                t2="Open map K=1700, W=1300 against the 4 December map (K=3360, W 1990), F1, 0-100 m", a1="K=1700, W=1300", a2="4 December, K=3360, W=1990", a3="Difference of percentile ranks")}
NOMI = {"it": {"manu_intera": "linea vera", "c1_intera": "C1, 138 m a nord", "manu_rumore": "rumore", "manu_seconda": "fetta meno 19.750 Hz", "manu_prima": "fetta più 19.750 Hz", "manu_mescolato": "coppie mescolate"},
        "en": {"manu_intera": "his line", "c1_intera": "C1, 138 m north", "manu_rumore": "noise", "manu_seconda": "slice minus 19,750 Hz", "manu_prima": "slice plus 19,750 Hz", "manu_mescolato": "pairs shuffled"}}


def pan(ax, m, titolo, t, zmax, vmax, strip=True):
    n = int(zmax / .5)
    im = ax.imshow(m[:, :n].T, aspect="auto", cmap="magma", extent=[-.5, 148.5, zmax, 0], vmin=0, vmax=vmax, interpolation="nearest")
    if strip:
        ax.add_patch(Rectangle((130.5, 0), 13, 35, fill=False, ec="cyan", lw=1))
    ax.set_title(titolo, fontsize=9); ax.set_xlabel(t["x"], fontsize=8); ax.set_ylabel(t["y"], fontsize=8); ax.set_xlim(-.5, 148.5)
    plt.colorbar(im, ax=ax, fraction=.03, pad=.01)


def carica(n, f="F1"):
    with np.load(MAPPE / f"{n}_{f}_W1300.npz") as d:
        return {k: d[k].astype(float) for k in d.files if k != "coppie"}


(Q46 / "fig").mkdir(exist_ok=True)
vera, c1, rum = carica("manu_intera"), carica("c1_intera"), carica("manu_rumore")
sec, pri = carica("manu_seconda"), carica("manu_prima")
M = L.sua_P10()
sua = np.zeros((149, 300)); k = int(round(L.DZ_PRIMARIO / .5)); sua[:, k:k + 100] = M
vmax = float(np.percentile(vera["0.3_1_10"][vera["0.3_1_10"] > 0], 99.5)) if (vera["0.3_1_10"] > 0).any() else 0.01
for lg, t in T.items():
    nm = NOMI[lg]
    fig, ax = plt.subplots(2, 4, figsize=(26, 9.5))
    pan(ax[0, 0], vera["0.3_1_10"], t["n"](nm["manu_intera"], 10), t, 50, vmax)
    pan(ax[0, 1], vera["0.3_1_5"], t["n"](nm["manu_intera"], 5), t, 50, vmax)
    pan(ax[0, 2], sua, t["sua"], t, 50, 0.0254)
    pan(ax[0, 3], c1["0.3_1_10"], t["n"](nm["c1_intera"], 10), t, 50, vmax)
    pan(ax[1, 0], rum["0.3_1_10"], t["n"](nm["manu_rumore"], 10), t, 50, vmax)
    pan(ax[1, 1], sec["0.3_1_10"], t["n"](nm["manu_seconda"], 10), t, 50, vmax)
    pan(ax[1, 2], pri["0.3_1_10"], t["n"](nm["manu_prima"], 10), t, 50, vmax)
    pan(ax[1, 3], carica("manu_mescolato")["0.3_1_10"], t["n"](nm["manu_mescolato"], 10), t, 50, vmax)
    fig.suptitle(t["t1"] + ".  " + t["rett"] + ".  " + ("Scala nostra (colonne 1, 2, 4 e riga 2): fino al percentile 99,5 della linea vera. Scala sua: fino a 0,0254." if lg == "it" else
                 "Our scale (columns 1, 2, 4 and row 2): up to the 99.5th percentile of his line. His scale: up to 0.0254."), fontsize=10, y=.995)
    fig.tight_layout(); fig.savefig(Q46 / "fig" / f"filtrate_P10_{lg}.png", dpi=70); plt.close(fig)
    # mappa aperta contro 4/12
    with np.load(Q45 / "mappe/K3360_gap2_manu_reale_intera_F1_ar_W1990.npz") as g:
        vecchia = g["aperta"].astype(float)
    nuova = vera["aperta"]
    fig, ax = plt.subplots(1, 3, figsize=(27, 6.2))
    v0, v1 = np.percentile(vecchia[:, :200], [2, 99.5])
    n0, n1 = np.percentile(nuova[:, :200], [2, 99.5])
    pan(ax[0], nuova, t["a1"], t, 100, n1, strip=False); pan(ax[1], vecchia, t["a2"], t, 100, v1, strip=False)
    d = sg.normalizza(nuova) - sg.normalizza(vecchia)
    im = ax[2].imshow(d[:, :200].T, aspect="auto", cmap="RdBu_r", extent=[-.5, 148.5, 100, 0], vmin=-1, vmax=1, interpolation="nearest")
    ax[2].set_title(t["a3"], fontsize=9); ax[2].set_xlabel(t["x"], fontsize=8); plt.colorbar(im, ax=ax[2], fraction=.03, pad=.01)
    fig.suptitle(t["t2"], fontsize=10, y=.995); fig.tight_layout(); fig.savefig(Q46 / "fig" / f"aperta_contro_4dic_{lg}.png", dpi=70); plt.close(fig)
    print("figure", lg, flush=True)
