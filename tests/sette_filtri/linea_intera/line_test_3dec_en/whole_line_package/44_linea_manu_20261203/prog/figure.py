"""Figure della prova sulla linea GCF5-GCF6. Uso: SAR_K=3360 figure.py   (scala di colore fissata nel protocollo:
percentili 2 e 99,5 della mappa della linea vera, la stessa per i controlli)."""
import sys
from comune import *
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import analisi as an
import sagome as sg

K, W1, Z = an.K, an.W1, sg.Z
NZ = 200                                                  # fino a 100 m
EST = [-0.5, 148.5, 100, 0]
TESTI = {
 "it": dict(nostra="La nostra mappa sulla sua linea, filtri aperti (K={k}, finestra {w})", lum="Solo ampiezza dell'immagine: luminosità di lato prevista",
            sua="La sua figura X50 del 25 novembre, riletta dai colori", c1="Linea di controllo C1 (138 m a nord), stessi filtri",
            c2="Linea di controllo C2 (85 m a nord), stessi filtri", mesc="Linea vera, coppie mescolate", rum="Linea vera, rumore con gli stessi moduli",
            x="posizione lungo la linea (m da GCF5)", y="quota apparente (m)", norm=" (normalizzata per quota)",
            sag="riquadri = i 3 livelli del pozzo come li ha disegnati sulla figura X50"),
 "en": dict(nostra="My map on your line, all gates open (K={k}, window {w})", lum="Image amplitude only: predicted side brightness",
            sua="Your X50 figure of 25 November, read back from its colours", c1="Control line C1 (138 m north), same gates",
            c2="Control line C2 (85 m north), same gates", mesc="Your line, shuffled pairs", rum="Your line, noise with the same moduli",
            x="position along the line (m from GCF5)", y="apparent depth (m)", norm=" (rank-normalised per depth)",
            sag="boxes = the 3 levels of the shaft as drawn on your X50 figure"),
}


def sagoma(ax, colore="cyan"):
    for (p0, p1), (z0, z1) in sg.SAGOME["A"]:
        ax.plot([p0 - .5, p1 + .5, p1 + .5, p0 - .5, p0 - .5], [z0, z0, z1, z1, z0], color=colore, lw=1.1)


def pannello(ax, m, titolo, t, vmin=None, vmax=None, n=NPOS):
    im = ax.imshow(m[:, :NZ].T, aspect="auto", cmap="magma", extent=[-0.5, n - .5, 100, 0], vmin=vmin, vmax=vmax, interpolation="nearest")
    sagoma(ax); ax.set_xlim(-0.5, 148.5)
    ax.set_title(titolo, fontsize=11); ax.set_xlabel(t["x"]); ax.set_ylabel(t["y"])
    plt.colorbar(im, ax=ax, fraction=.03, pad=.01)


def presente(lavoro, ordine="nominale"):
    return an.nome_mappa(lavoro, ordine, "F1", "ar", W1).exists()


for lingua, t in TESTI.items():
    vera = an.carica_mappa("manu_reale_intera")
    v0, v1 = np.percentile(vera[:, :NZ], [2, 99.5])
    l = an.carica_L("manu")
    m7 = an.fig07()
    # figura 1: mappa, previsione dalla sola ampiezza, sua figura, controllo
    fig, ax = plt.subplots(2, 2, figsize=(19, 11))
    pannello(ax[0, 0], vera, t["nostra"].format(k=K, w=W1), t, v0, v1)
    pannello(ax[0, 1], np.log10(l), t["lum"], t, *np.percentile(np.log10(l[:, :NZ]), [2, 99.5]))
    pannello(ax[1, 0], m7, t["sua"], t, 0, np.percentile(m7, 99.5), n=m7.shape[0])
    if presente("c1_reale_intera"):
        pannello(ax[1, 1], an.carica_mappa("c1_reale_intera"), t["c1"], t, v0, v1)
    fig.suptitle(t["sag"], fontsize=10, y=0.995)
    fig.tight_layout(); fig.savefig(QUI / "fig" / f"linea_manu_K{K}_{lingua}.png", dpi=80); plt.close(fig)
    # figura 2: normalizzate, mappa contro luminosità per le 3 linee
    linee = [x for x in an.LINEE_L if presente(f"{x}_reale_intera")]
    fig, ax = plt.subplots(2, len(linee), figsize=(8 * len(linee), 11), squeeze=False)
    for j, x in enumerate(linee):
        nome = {"manu": t["nostra"].format(k=K, w=W1), "c1": t["c1"], "c2": t["c2"]}[x]
        pannello(ax[0, j], sg.normalizza(an.carica_mappa(f"{x}_reale_intera")), nome + t["norm"], t, 0, 1)
        pannello(ax[1, j], sg.normalizza(an.carica_L(x)), t["lum"] + t["norm"], t, 0, 1)
    fig.tight_layout(); fig.savefig(QUI / "fig" / f"normalizzate_K{K}_{lingua}.png", dpi=70); plt.close(fig)
    # figura 3: controlli senza segnale
    fig, ax = plt.subplots(1, 3, figsize=(24, 6))
    pannello(ax[0], vera, t["nostra"].format(k=K, w=W1), t, v0, v1)
    if presente("manu_reale_intera", "mescolato"):
        pannello(ax[1], an.carica_mappa("manu_reale_intera", "mescolato"), t["mesc"], t, v0, v1)
    if presente("manu_rumore_intera"):
        pannello(ax[2], an.carica_mappa("manu_rumore_intera"), t["rum"], t, v0, v1)
    fig.tight_layout(); fig.savefig(QUI / "fig" / f"controlli_K{K}_{lingua}.png", dpi=70); plt.close(fig)
    print("figure", lingua, "fatte")
