"""Figura dell'addendum 3 (3 dicembre 2026, sera): il banco a meno 19.750 Hz sulla linea vera, sulle 2 linee di controllo e sul rumore,
con i fianchi F3 e con i fianchi F1, e i 3 livelli come li ha disegnati lui. Sotto ogni titolo i conti della sagoma A ricalcolati qui.
Uso: SAR_K=3360 figura_addendum3.py -> fig/addendum3_K{K}_it.png e _en.png"""
from comune import *
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import analisi as an
import sagome as sg

K, W1 = an.K, an.W1
NZ = 100                                                  # fino a 50 m
A = sg.SAGOME["A"]
SERIE = [("manu_reale_seconda", {"it": "linea vera", "en": "true line"}),
         ("c2_reale_seconda", {"it": "controllo C2, 85 m a nord", "en": "control C2, 85 m north"}),
         ("c1_reale_seconda", {"it": "controllo C1, 138 m a nord", "en": "control C1, 138 m north"}),
         ("manu_rumore_seconda", {"it": "rumore sulla linea vera", "en": "noise on the true line"})]
FIANCHI = [("F3", {"it": "fianchi F3 (i miei del 1 dicembre)", "en": "flanks F3 (mine of 1 December)"}),
           ("F1", {"it": "fianchi F1 (la mia lettura dei suoi)", "en": "flanks F1 (my reading of yours)"})]
T = {"it": dict(x="posizione lungo la linea (m dal primo punto)", y="quota apparente (m)", q="quota {a} su {b}", l="livelli {v}",
                tit="Addendum 3. Banco a meno 19.750 Hz, K = {k}, finestra {w}, filtri aperti, mappe normalizzate per quota (0,50 = media della linea). "
                    "Riquadri = i 3 livelli come disegnati sulla figura X50, alla stessa posizione su ogni linea. \"quota\" = traslazioni in quota che fanno uguale o meglio (soglia 5 su 230)."),
     "en": dict(x="position along the line (m from the first point)", y="apparent depth (m)", q="depth {a} of {b}", l="levels {v}",
                tit="Addendum 3. Bank at minus 19,750 Hz, K = {k}, window {w}, gates open, maps rank-normalised per depth (0.50 = average of the line). "
                    "Boxes = the 3 levels as drawn on the X50 figure, at the same position on every line. \"depth\" = depth shifts that do as well or better (threshold 5 of 230).")}


def livelli(n):
    return [float(n[p0:p1 + 1][:, (sg.Z >= z0 - 1e-9) & (sg.Z <= z1 + 1e-9)].mean()) for (p0, p1), (z0, z1) in A]


for lingua, t in T.items():
    fig, ax = plt.subplots(2, 4, figsize=(30, 11))
    for i, (f, nf) in enumerate(FIANCHI):
        for j, (lav, nb) in enumerate(SERIE):
            n = sg.normalizza(an.carica_mappa(lav, "nominale", f))
            q = sg.quota(n, A)
            v = " ".join(f"{x:.2f}" for x in livelli(n))
            if lingua == "it":
                v = v.replace(".", ",")
            a = ax[i, j]
            im = a.imshow(n[:, :NZ].T, aspect="auto", cmap="magma", extent=[-0.5, NPOS - .5, 50, 0], vmin=0, vmax=1, interpolation="nearest")
            for (p0, p1), (z0, z1) in A:
                a.plot([p0 - .5, p1 + .5, p1 + .5, p0 - .5, p0 - .5], [z0, z0, z1, z1, z0], color="cyan", lw=1.3)
            a.set_xlim(-0.5, 148.5)
            a.set_title(f"{nb[lingua]}, {nf[lingua]}\n" + t["q"].format(a=q["uguali_o_meglio"], b=q["su"]) + ", " + t["l"].format(v=v), fontsize=11)
            a.set_xlabel(t["x"]); a.set_ylabel(t["y"])
            plt.colorbar(im, ax=a, fraction=.03, pad=.01)
            print(lingua, f, lav, q["uguali_o_meglio"], q["su"], v)
    fig.suptitle(t["tit"].format(k=f"{K:,}".replace(",", "." if lingua == "it" else ","), w=f"{W1:,}".replace(",", "." if lingua == "it" else ",")), fontsize=10, y=0.995)
    fig.tight_layout(); fig.savefig(QUI / "fig" / f"addendum3_K{K}_{lingua}.png", dpi=75); plt.close(fig)
