"""Figura dell'esito: riflettore piantato (mappa e profilo) e prova A1. Uso: figura.py it|en"""
import json, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import prova
from prova import HERE, ESITI, Z, K, carica
import filtri

L = sys.argv[1] if len(sys.argv) > 1 else "it"
T = {"it": dict(
        t0="Terreno aperto, scena vera", t1="Stessa linea, muro finto in superficie\na 21,7 m di lato", t2="Stessa linea, muro finto in superficie\na 60,8 m di lato",
        x="posizione lungo la linea (m)", y="«profondità» del tomogramma (m)", a1="atteso 33,1 m", a2="atteso 93,0 m",
        l0="senza muro", l1="muro a 21,7 m", l2="muro a 60,8 m", px="punteggio medio (x1000)", pt="Profilo medio in profondità",
        k1="W={w}, stesse colonne di range", k2="W={w}, altre colonne (controllo)",
        kx="fattore di scala κ (1 = scala calcolata prima: 0,1003 m di «profondità» per riga di azimut)", ky="correlazione di Spearman",
        kt="Scena vera: il tomogramma somiglia alla luminosità dell'immagine «di lato»,\ne il massimo cade sulla scala prevista",
        testo=("ICEYE X50 (2/6/2025), banco di Seyfzadeh: 3.360 coppie a 1 Hz,\nmaschere rettangolari.\n\n"
               "• Con i suoi 7 filtri, 6.480 combinazioni: 0 esiti positivi sui 3 livelli\n   del pozzo di Osiride.\n"
               "• Un'oscillazione piantata apposta, ampia 1/4 del rumore, passa subito:\n   la prova vede un segnale, se c'è.\n"
               "• Un muro finto in superficie, messo di lato alla linea, compare nel\n   tomogramma come una fascia in profondità: 1 m di lato vale 1,53 m\n   di «profondità».\n"
               "• Previsto 33,1 m, trovato 32,75. Previsto 93,0 m, trovato 95,25.\n\n"
               "Replica di Pietro Canini del banco descritto in pubblico, 1/12/2026.\nProtocollo sigillato prima dei calcoli, riletto da un revisore indipendente."),
        tit="Radar a Giza: un riflettore in superficie, di lato, compare come una struttura in profondità"),
     "en": dict(
        t0="Open ground, real scene", t1="Same line, fake wall on the surface\n21.7 m to the side", t2="Same line, fake wall on the surface\n60.8 m to the side",
        x="position along the line (m)", y="tomogram \"depth\" (m)", a1="predicted 33.1 m", a2="predicted 93.0 m",
        l0="no wall", l1="wall at 21.7 m", l2="wall at 60.8 m", px="mean score (x1000)", pt="Mean depth profile",
        k1="W={w}, same range columns", k2="W={w}, other columns (control)",
        kx="scale factor κ (1 = scale computed beforehand: 0.1003 m of \"depth\" per azimuth row)", ky="Spearman correlation",
        kt="Real scene: the tomogram resembles the image brightness \"to the side\",\nand the peak falls on the predicted scale",
        testo=("ICEYE X50 (2 June 2025), Seyfzadeh's bank: 3,360 pairs at 1 Hz,\nrectangular masks.\n\n"
               "• With his 7 gates, 6,480 combinations: 0 positives on the 3 levels\n   of the Osiris Shaft.\n"
               "• A planted oscillation, 1/4 of the noise, passes at once:\n   the test sees a signal when there is one.\n"
               "• A fake wall on the surface, beside the line, shows up in the\n   tomogram as a band at depth: 1 m to the side reads as 1.53 m\n   of \"depth\".\n"
               "• Predicted 33.1 m, found 32.75. Predicted 93.0 m, found 95.25.\n\n"
               "Pietro Canini's replica of the bank as publicly described, 1 Dec 2026.\nProtocol sealed before the runs, read by an independent reviewer."),
        tit="Radar at Giza: a reflector on the surface, to the side, shows up as a structure at depth")}[L]
W = 1990
q0, kz = carica(("piana", "intera", "reale", "nominale"), "lineare")
def mappa_p1(q):
    s, b = filtri.linea(q, kz, Z, W)
    return filtri.mappe(s, b, K, W)[0.10, 1, "tutto", "aperto", 1]
m0 = mappa_p1(q0)
m330 = mappa_p1(np.load(HERE / "tracking" / f"K{K}_intera_piana_riflettore30_r330.npz")["q"])
m927 = mappa_p1(np.load(HERE / "tracking" / f"K{K}_intera_piana_riflettore30_r927.npz")["q"])
a1 = json.loads((HERE / ESITI / "A1.json").read_text())
plt.rcParams.update({"font.size": 11, "font.family": "DejaVu Sans"})
fig = plt.figure(figsize=(15, 9.2), facecolor="white")
gs = fig.add_gridspec(2, 4, height_ratios=[1.25, 1], hspace=0.38, wspace=0.32, left=0.06, right=0.98, top=0.90, bottom=0.08)
x = np.arange(-30, 31)
for i, (m, t) in enumerate(((m0, T["t0"]), (m330, T["t1"]), (m927, T["t2"]))):
    ax = fig.add_subplot(gs[0, i])
    ax.imshow(m.T, origin="upper", aspect="auto", extent=[x[0] - .5, x[-1] + .5, Z[-1] + .25, Z[0] - .25], cmap="magma", vmin=0, vmax=0.02)
    ax.set_title(t, fontsize=11.5); ax.set_xlabel(T["x"]); ax.set_ylim(130, 0)
    if i == 0: ax.set_ylabel(T["y"])
    if i == 1: ax.annotate(T["a1"], xy=(29, 33.1), xytext=(-6, 14), color="white", arrowprops=dict(arrowstyle="->", color="white"), fontsize=10.5)
    if i == 2: ax.annotate(T["a2"], xy=(29, 93.0), xytext=(-8, 74), color="white", arrowprops=dict(arrowstyle="->", color="white"), fontsize=10.5)
ax = fig.add_subplot(gs[0, 3])
ax.plot(1e3 * m0.mean(axis=0), Z, color="0.45", lw=1.6, label=T["l0"])
ax.plot(1e3 * m330.mean(axis=0), Z, color="#d1495b", lw=1.8, label=T["l1"])
ax.plot(1e3 * m927.mean(axis=0), Z, color="#2e86ab", lw=1.8, label=T["l2"])
ax.axhline(33.1, color="#d1495b", ls=":", lw=1); ax.axhline(93.0, color="#2e86ab", ls=":", lw=1)
ax.set_ylim(130, 0); ax.set_xlabel(T["px"]); ax.set_title(T["pt"], fontsize=11.5); ax.legend(fontsize=9.5, loc="lower right")
ax = fig.add_subplot(gs[1, :2])
for w, c in ((1300, "#2e86ab"), (1990, "#d1495b")):
    d = a1[str(w)]
    ax.plot(d["kappa"], d["rho_medio"], "o-", color=c, lw=1.8, label=T["k1"].format(w=w))
    ax.plot(d["kappa"], d["rho_controllo"], "s--", color=c, lw=1, alpha=.55, ms=4, label=T["k2"].format(w=w))
ax.axvline(1.0, color="k", ls=":", lw=1); ax.axhline(0, color="0.6", lw=.8)
ax.set_xlabel(T["kx"]); ax.set_ylabel(T["ky"]); ax.set_title(T["kt"], fontsize=11.5); ax.legend(fontsize=9.5)
ax = fig.add_subplot(gs[1, 2:]); ax.axis("off")
ax.text(0, 0.98, T["testo"], va="top", fontsize=11.5, linespacing=1.45)
fig.suptitle(T["tit"], fontsize=15, fontweight="bold")
fig.savefig(HERE / ESITI / ("figura_riflettore.png" if L == "it" else "figura_riflettore_en.png"), dpi=130)
print("fatto", L)
