"""Figure del banco con scarto di 2 Hz (PROTOCOLLO.md, punto 5). Scala di colore: quella del 3 dicembre
(percentili 2 e 99,5 della mappa della linea vera del 3 dicembre)."""
import os, sys
os.environ["SAR_K"] = "3360"
sys.path.insert(0, "/home/pietro/giza_sar_per_codex/44_linea_manu_20261203/prog")
from comune import *
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import analisi as an
import sagome as sg
import analisi_gap as ag

NZ, W = 200, 1990
T = {
 "it": dict(nuova="La mia mappa sulla tua linea, filtri aperti, coppie a 2 Hz e passo 1 Hz (3.359 coppie, finestra 1.990)",
            vecchia="3 dicembre: coppie a 1 Hz e passo 1 Hz (3.360 coppie, finestra 1.990)", lum="Solo ampiezza dell'immagine: luminosità di lato prevista",
            sua="La tua figura X50 del 25 novembre, riletta dai colori", c1="Linea di controllo C1 (138 m a nord), coppie a 2 Hz",
            diff="Differenza: mappa a 2 Hz meno mappa a 1 Hz", x="posizione lungo la linea (m da GCF5)", y="quota apparente (m)",
            sag="riquadri = i 3 livelli del pozzo come li hai disegnati sulla figura X50. Stessa scala di colore del 3 dicembre"),
 "en": dict(nuova="My map on your line, all gates open, pairs cut at 2 Hz and moved by 1 Hz (3,359 pairs, window 1990)",
            vecchia="3 December: pairs cut at 1 Hz and moved by 1 Hz (3,360 pairs, window 1990)", lum="Image amplitude only: predicted side brightness",
            sua="Your X50 figure of 25 November, read back from its colours", c1="Control line C1 (138 m north), pairs cut at 2 Hz",
            diff="Difference: 2 Hz map minus 1 Hz map", x="position along the line (m from GCF5)", y="apparent depth (m)",
            sag="boxes = the 3 levels of the shaft as drawn on your X50 figure. Same colour scale as on 3 December"),
}


def sagoma(ax, colore="cyan"):
    for (p0, p1), (z0, z1) in sg.SAGOME["A"]:
        ax.plot([p0 - .5, p1 + .5, p1 + .5, p0 - .5, p0 - .5], [z0, z0, z1, z1, z0], color=colore, lw=1.1)


def pannello(ax, m, titolo, t, vmin=None, vmax=None, n=NPOS, cmap="magma"):
    im = ax.imshow(m[:, :NZ].T, aspect="auto", cmap=cmap, extent=[-0.5, n - .5, 100, 0], vmin=vmin, vmax=vmax, interpolation="nearest")
    sagoma(ax, "cyan" if cmap == "magma" else "black"); ax.set_xlim(-0.5, 148.5)
    ax.set_title(titolo, fontsize=11); ax.set_xlabel(t["x"]); ax.set_ylabel(t["y"])
    plt.colorbar(im, ax=ax, fraction=.03, pad=.01)


(ag.QUI45 / "fig").mkdir(exist_ok=True)
vecchia = an.carica_mappa("manu_reale_intera")
nuova = ag.nuova("manu_reale_intera")
v0, v1 = np.percentile(vecchia[:, :NZ], [2, 99.5])
l, m7 = an.carica_L("manu"), an.fig07()
for lingua, t in T.items():
    fig, ax = plt.subplots(2, 2, figsize=(19, 11))
    pannello(ax[0, 0], nuova, t["nuova"], t, v0, v1)
    pannello(ax[0, 1], np.log10(l), t["lum"], t, *np.percentile(np.log10(l[:, :NZ]), [2, 99.5]))
    pannello(ax[1, 0], m7, t["sua"], t, 0, np.percentile(m7, 99.5), n=m7.shape[0])
    pannello(ax[1, 1], ag.nuova("c1_reale_intera"), t["c1"], t, v0, v1)
    fig.suptitle(t["sag"], fontsize=10, y=0.995)
    fig.tight_layout(); fig.savefig(ag.QUI45 / "fig" / f"linea_manu_2hz_{lingua}.png", dpi=80); plt.close(fig)
    fig, ax = plt.subplots(1, 3, figsize=(27, 6.2))
    pannello(ax[0], vecchia, t["vecchia"], t, v0, v1)
    pannello(ax[1], nuova, t["nuova"], t, v0, v1)
    d = nuova - vecchia
    lim = float(np.percentile(abs(d[:, :NZ]), 99.5))
    pannello(ax[2], d, t["diff"], t, -lim, lim, cmap="RdBu_r")
    fig.suptitle(t["sag"], fontsize=10, y=0.995)
    fig.tight_layout(); fig.savefig(ag.QUI45 / "fig" / f"confronto_1hz_2hz_{lingua}.png", dpi=75); plt.close(fig)
    print("figure", lingua, "fatte")
