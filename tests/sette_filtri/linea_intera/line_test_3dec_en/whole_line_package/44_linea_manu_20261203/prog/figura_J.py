"""Figura aggiunta dopo l'addendum 3 (non sigillata): la misura J dell'addendum 3 in ognuna delle 137 partenze lungo la linea,
sulle 9 serie. Legge esiti/ADDENDUM_DOPO9_K{K}.json (prog/addendum_dopo9.py).
Uso: SAR_K=3360 figura_J.py -> fig/J_lungo_la_linea_K{K}_it.png e _en.png"""
import json
from comune import *
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import analisi as an

K = an.K
D = json.loads((an.ESITI / f"ADDENDUM_DOPO9_K{K}.json").read_text(encoding="utf-8"))
VERA, CONTROLLO, RUMORE = "#1f4e79", "#c8641e", "#7a7a7a"
RIGHE = [("manu_reale_seconda", VERA, {"it": "Linea vera, banco a meno 19.750 Hz", "en": "True line, bank at minus 19,750 Hz"}),
         ("c1_reale_seconda", CONTROLLO, {"it": "Controllo C1 (138 m a nord), banco a meno 19.750 Hz", "en": "Control C1 (138 m north), bank at minus 19,750 Hz"}),
         ("c2_reale_seconda", CONTROLLO, {"it": "Controllo C2 (85 m a nord), banco a meno 19.750 Hz", "en": "Control C2 (85 m north), bank at minus 19,750 Hz"}),
         ("manu_rumore_seconda", RUMORE, {"it": "Rumore sulla linea vera, banco a meno 19.750 Hz", "en": "Noise on the true line, bank at minus 19,750 Hz"}),
         ("manu_reale_intera", VERA, {"it": "Linea vera, banco centrale", "en": "True line, central bank"}),
         ("c1_reale_intera", CONTROLLO, {"it": "Controllo C1, banco centrale", "en": "Control C1, central bank"}),
         ("c2_reale_intera", CONTROLLO, {"it": "Controllo C2, banco centrale", "en": "Control C2, central bank"}),
         ("manu_rumore_intera", RUMORE, {"it": "Rumore sulla linea vera, banco centrale", "en": "Noise on the true line, central bank"}),
         ("manu_reale_prima", VERA, {"it": "Linea vera, banco a più 19.750 Hz", "en": "True line, bank at plus 19,750 Hz"})]
T = {"it": dict(x="posizione di partenza del livello 3 lungo la linea (P131 = dove lui disegna il pozzo)", y="J",
                r="J a P131 = {a}. J almeno 1 in {b} partenze su 137, massimo {c}", p="P131",
                tit="La misura J dell'addendum 3 in ogni punto della linea (conto aggiunto dopo, non sigillato). K = 3.360, filtri aperti.\n"
                    "J = quante delle 40 varianti passano la statistica della quota con tutti e 3 i livelli ad almeno 0,60.\nLa regola sigillata valutava J a P131 e la sola quota con F3 lungo i 2 controlli."),
     "en": dict(x="starting position of level 3 along the line (P131 = where he draws the shaft)", y="J",
                r="J at P131 = {a}. J at least 1 at {b} starts of 137, maximum {c}", p="P131",
                tit="The measure J of addendum 3 at every point of the line (count added afterwards, not sealed). K = 3,360, gates open.\n"
                    "J = how many of the 40 variants pass the depth statistic with all 3 levels at 0.60 or more.\nThe sealed rule evaluated J at P131 and depth alone with F3 along the 2 controls.")}
YMAX = max(d["J_massimo"] for k, d in D.items() if k != "controlli_e_rumore") + 2

for lingua, t in T.items():
    fig, ax = plt.subplots(len(RIGHE), 1, figsize=(13, 15), sharex=True)
    for a, (lav, col, nome) in zip(ax, RIGHE):
        d = D[lav]
        j = {int(p): v for p, v in d["J_per_partenza"].items()}
        a.bar(list(j), list(j.values()), width=0.9, color=col)
        a.axvline(131, color="black", lw=0.9, ls="--")
        a.set_ylim(0, YMAX); a.set_xlim(-1, 137); a.set_ylabel(t["y"])
        a.set_yticks([0, 6, 12, 18])
        a.grid(axis="y", color="#dddddd", lw=0.6); a.set_axisbelow(True)
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
        a.set_title(nome[lingua] + ".  " + t["r"].format(a=d["J_alla_posizione_fissata"], b=d["n_partenze_con_J_almeno_1"], c=d["J_massimo"]),
                    loc="left", fontsize=10.5, color=col, fontweight="bold", pad=3)
        print(lingua, lav, d["J_alla_posizione_fissata"], d["n_partenze_con_J_almeno_1"], d["J_massimo"])
    ax[0].text(131.6, YMAX * 0.95, t["p"], fontsize=9, va="top")
    ax[-1].set_xlabel(t["x"])
    ax[-1].set_xticks(range(0, 137, 10))
    fig.suptitle(t["tit"], fontsize=11, x=0.01, ha="left", y=0.995)
    fig.tight_layout(rect=(0, 0, 1, 0.975))
    fig.savefig(QUI / "fig" / f"J_lungo_la_linea_K{K}_{lingua}.png", dpi=90); plt.close(fig)
