"""Cosa prevede la sola luminosità di lato (ampiezza SLC) per la mappa della linea GCF5-GCF6 e dei 2 controlli.
Si lancia dopo il sigillo 1 e prima del tracking. Scrive esiti/PREVISIONE_L_K{K}.json e la figura fig/L_K{K}.png."""
import json, sys
os_environ_K = None
from comune import *
from scipy import ndimage
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import analisi as an
import sagome as sg

K, W1, Z = an.K, an.W1, sg.Z
out = {"K": K, "W": W1, "linee": {}}
fig, assi = plt.subplots(2, 3, figsize=(21, 11))
for j, linea in enumerate(an.LINEE_L):
    l = an.carica_L(linea)
    n = sg.normalizza(l)
    r = {"sagoma": {s: sg.tutte(l, liv) for s, liv in sg.SAGOME.items()}}
    # finestre da 13 posizioni piu' luminose fra 0 e 35 m, sulla mappa normalizzata
    col = n[:, Z <= 35].mean(axis=1)
    fin = np.convolve(col, np.ones(13) / 13, mode="valid")
    ordine = np.argsort(fin)[::-1]
    r["finestre_13_piu_luminose_0_35m"] = [{"P_inizio": int(i), "valore": float(fin[i])} for i in ordine[:5]]
    r["valore_P131_143"] = float(fin[131])
    # macchie: celle nel 5% piu' luminoso della propria quota, componenti connesse di almeno 30 celle, da 0 a 100 m
    alta = (n >= 0.95) & (Z[None, :] <= 100)
    lab, nlab = ndimage.label(alta)
    macchie = []
    for i in range(1, nlab + 1):
        m = lab == i
        if m.sum() < 30:
            continue
        pp, zz = np.nonzero(m)
        macchie.append({"celle": int(m.sum()), "P_da": int(pp.min()), "P_a": int(pp.max()), "z_da": float(Z[zz.min()]), "z_a": float(Z[zz.max()]),
                        "P_centro": float(pp.mean()), "z_centro": float(Z[zz].mean())})
    macchie.sort(key=lambda x: -x["celle"])
    r["macchie_5pct"] = macchie[:15]
    # il 5% di celle piu' luminose da 8 m in giu' (maschera salvata per la verifica dopo il tracking)
    v = Z >= 8.0
    soglia = np.quantile(n[:, v], 0.95)
    r["soglia_top5"] = float(soglia)
    np.save(RADICE / "esiti" / f"L_top5_{linea}_K{K}.npy", (n >= soglia) & v[None, :])
    # correlazione fra L e la stessa L spostata di 200 colonne (quanto il controllo a colonne spostate e' indipendente)
    r["rho_L_contro_L_scarto200"] = sg.spearman(l, an.carica_L(linea, None, -200, 1.0))
    out["linee"][linea] = r
    for riga, (mappa, tit) in enumerate(((n, "normalizzata per quota"), (np.log10(l + 1e-12), "log10 della potenza"))):
        ax = assi[riga, j]
        im = ax.imshow(mappa[:, :200].T, aspect="auto", cmap="magma", extent=[-0.5, 148.5, 100, 0],
                       vmin=None if riga == 0 else np.percentile(mappa[:, :200], 2), vmax=None if riga == 0 else np.percentile(mappa[:, :200], 99.5))
        for (p0, p1), (z0, z1) in sg.SAGOME["A"]:
            ax.plot([p0 - .5, p1 + .5, p1 + .5, p0 - .5, p0 - .5], [z0, z0, z1, z1, z0], color="cyan", lw=1)
        ax.set_title(f"Luminosità di lato, linea {linea}, K={K} W={W1}, {tit}"); ax.set_xlabel("posizione P (m da GCF5)"); ax.set_ylabel("quota apparente (m)")
        plt.colorbar(im, ax=ax, fraction=.03)
(RADICE / "esiti" / f"PREVISIONE_L_K{K}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
fig.tight_layout(); fig.savefig(QUI / "fig" / f"L_K{K}.png", dpi=70)
for linea, r in out["linee"].items():
    print("==", linea)
    for s in sg.SAGOME:
        t = r["sagoma"][s]
        print(f"  sagoma {s}: posizione {t['posizione']['uguali_o_meglio']}/{t['posizione']['su']}, quota {t['quota']['uguali_o_meglio']}/{t['quota']['su']} (valore {t['quota']['valore']:.3f}), "
              f"quota libera {t['quota_libera']['uguali_o_meglio']}/{t['quota_libera']['su']} (dp {t['quota_libera']['dp_del_massimo']}), 2D {t['due_d']['uguali_o_meglio']}/{t['due_d']['su']}, riconosciuta {t['riconosciuta']}")
    print("  finestre da 13 piu' luminose 0-35 m:", [(x["P_inizio"], round(x["valore"], 3)) for x in r["finestre_13_piu_luminose_0_35m"]], "| P131-143:", round(r["valore_P131_143"], 3))
    print("  rho fra L e L a 200 colonne:", round(r["rho_L_contro_L_scarto200"], 3))
    for m in r["macchie_5pct"][:10]:
        print(f"  macchia {m['celle']:4d} celle  P{m['P_da']}-{m['P_a']}  z {m['z_da']:.1f}-{m['z_a']:.1f} m")
