"""Addendum A: A1 (luminosità in azimut contro tomogramma) e A2 (riflettore piantato). Uso: prova_A.py A1 | A2"""
import json, os, sys
from pathlib import Path
import numpy as np
from scipy import ndimage, stats
import prova
from prova import HERE, ESITI, Z, K, comuni, carica, leggi_w, mappa
import filtri
from scene import Scena

PRF = 105899.339
LINEE = [("osiride_L1",), ("osiride_L2",), ("osiride_L3",), ("piana",), ("piana_sud",)]
KAPPA = np.round(np.arange(0.5, 2.01, 0.1), 2)
out = []
def P(*a):
    out.append(" ".join(str(x) for x in a)); print(out[-1], flush=True)


def luminosita(scena, pixel, max_righe, scarto_colonne=0):
    """I(x, Δn) = somma sulle 32 colonne del riquadro fine di |s(n0+Δn)|² + |s(n0-Δn)|², Δn = 0..max_righe."""
    n0, c0 = pixel[:, 0], pixel[:, 1] + scarto_colonne
    a0, a1 = n0.min() - max_righe, n0.max() + max_righe + 1
    r0, r1 = c0.min() - 16, c0.max() + 16
    s = np.abs(scena.leggi(np.array([a0, r0]), np.array([a1, r1])))**2
    lum = np.empty((len(n0), max_righe + 1))
    d = np.arange(max_righe + 1)
    for i in range(len(n0)):
        fascia = s[:, c0[i]-16-r0:c0[i]+16-r0].sum(axis=1)
        lum[i] = fascia[n0[i]-a0+d] + fascia[n0[i]-a0-d]
    return lum


def a1():
    scena = Scena("X50")
    linee, geo, _ = comuni()
    ris = {}
    for w in (1300, 1990):
        rho = {False: [], True: []}
        for (nome,) in LINEE:
            serie = (nome, "intera", "reale", "nominale")
            arch = np.load(HERE / ESITI / "lineare" / f"{prova.nome_serie(serie)}_W{w}.npz")
            t = mappa(arch, 0.10, 1, "tutto", "aperto", 1, "aperto")
            _, kz = carica(serie, "lineare")
            cicli = filtri.modo(kz, Z, w) / w                              # cicli per coppia (posizioni, nz)
            with np.load(HERE / "tracking" / f"K{K}_intera_{nome}_reale.npz") as f:
                pixel = f["pixel"][0]
            dn_pred = cicli * PRF                                          # righe di azimut attese per ogni cella
            max_righe = int(np.ceil(dn_pred.max() / KAPPA.min())) + 5
            for spostata in (False, True):
                lum = luminosita(scena, pixel, max_righe, -200 if spostata else 0)
                lum = ndimage.uniform_filter1d(lum, max(1, int(round(PRF / w))), axis=1, mode="nearest")
                valide = Z >= 8.
                riga = []
                for kappa in KAPPA:
                    dn = dn_pred / kappa
                    attesa = np.stack([np.interp(dn[i], np.arange(lum.shape[1]), lum[i]) for i in range(len(lum))])
                    riga.append(stats.spearmanr(t[:, valide].ravel(), attesa[:, valide].ravel()).statistic)
                rho[spostata].append(riga)
        m, mc = np.mean(rho[False], axis=0), np.mean(rho[True], axis=0)
        ris[w] = {"kappa": KAPPA.tolist(), "rho_medio": m.tolist(), "rho_controllo": mc.tolist(),
                  "rho_per_linea": {LINEE[i][0]: [float(x) for x in rho[False][i]] for i in range(len(LINEE))}}
        P(f"\n### A1, W={w}: correlazione di Spearman fra tomogramma e luminosità in azimut, media sulle 5 linee")
        P("| κ | " + " | ".join(f"{k:.1f}" for k in KAPPA) + " |"); P("|---|" + "---|" * len(KAPPA))
        P("| stesse colonne | " + " | ".join(f"{x:+.3f}" for x in m) + " |")
        P("| 200 colonne più in qua (controllo) | " + " | ".join(f"{x:+.3f}" for x in mc) + " |")
        i = int(np.argmax(m))
        P(f"Massimo a κ={KAPPA[i]:.1f} (ρ={m[i]:+.3f}); a κ=1,0 ρ={m[5]:+.3f}; controllo a κ=1,0 ρ={mc[5]:+.3f}")
        P("Per linea a κ=1,0:", {n[0]: round(float(rho[False][j][5]), 3) for j, n in enumerate(LINEE)},
          "| κ del massimo per linea:", {n[0]: float(KAPPA[int(np.argmax(rho[False][j]))]) for j, n in enumerate(LINEE)})
    (HERE / ESITI / "A1.json").write_text(json.dumps(ris) + "\n")


def a2():
    linee, geo, _ = comuni()
    w = 1990
    serie = ("piana", "intera", "reale", "nominale")
    q0, kz = carica(serie, "lineare")
    attesa = 300 * (filtri.modo(kz, Z, w) / w / (300 / PRF)).mean(axis=0)   # quota attesa per 300 righe, per cella... usata solo per la scala
    cicli_per_m = (filtri.modo(kz, Z, w) / w / Z[None, :]).mean()
    z_atteso = (300 / PRF) / cicli_per_m
    P(f"\n### A2, riflettore piantato a 300 righe (quota attesa {z_atteso:.2f} m), W={w}, b/a>0,10, Track 1")
    profili = {}
    for nome, f in [("senza", None)] + [(f"x{a}", HERE / "tracking" / f"K{K}_intera_piana_riflettore{a}.npz") for a in (3, 10, 30)]:
        if f is None:
            q = q0
        elif f.exists():
            q = np.load(f)["q"]
        else:
            continue
        s, b = filtri.linea(q, kz, Z, w)
        m = filtri.mappe(s, b, K, w)
        profili[nome] = {"p1": m[0.10, 1, "tutto", "aperto", 1].mean(axis=0), "p8": m[0.10, 1, "tutto", "aperto", 8].mean(axis=0),
                         "acc1": (m[0.10, 1, "tutto", "aperto", 1] > 0).mean(axis=0), "acc8": (m[0.10, 1, "tutto", "aperto", 8] > 0).mean(axis=0),
                         "grezzo": np.where(s > 0, s, 0).max(axis=2).mean(axis=0)}
    fascia = np.abs(Z - z_atteso) <= 3.
    fuori = (np.abs(Z - z_atteso) > 8.) & (Z >= 8.)
    P("| Riflettore | punteggio medio nella fascia ±3 m (P=1) | fuori fascia | rapporto con «senza» nella fascia | quota del massimo del profilo (z≥8 m) | celle accese nella fascia P=1 / P=8 (%) |")
    P("|---|---|---|---|---|---|")
    for nome, pr in profili.items():
        zmax = Z[Z >= 8.][np.argmax(pr["p1"][Z >= 8.])]
        P(f"| {nome} | {pr['p1'][fascia].mean():.5f} | {pr['p1'][fuori].mean():.5f} | {pr['p1'][fascia].mean()/profili['senza']['p1'][fascia].mean():.2f} | {zmax:.2f} m | "
          f"{100*pr['acc1'][fascia].mean():.1f} / {100*pr['acc8'][fascia].mean():.1f} |")
    np.savez_compressed(HERE / ESITI / "A2_profili.npz", z=Z, **{f"{n}_{k}": v for n, pr in profili.items() for k, v in pr.items()})
    (HERE / ESITI / "A2.json").write_text(json.dumps({"z_atteso_m": float(z_atteso)}) + "\n")


if __name__ == "__main__":
    {"A1": a1, "A2": a2}[sys.argv[1]]()
    with open(HERE / ESITI / f"TABELLE_{sys.argv[1]}.md", "w") as f:
        f.write("\n".join(out) + "\n")
