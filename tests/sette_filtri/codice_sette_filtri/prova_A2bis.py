"""Addendum B, A2-bis: riflettore piantato a 330 e 927 righe (stesso metodo di prova_A.a2)."""
import json, sys
import numpy as np
import prova
from prova import HERE, ESITI, Z, K, carica
import filtri

PRF, W = 105899.339, 1990
out = []
def P(*a):
    out.append(" ".join(str(x) for x in a)); print(out[-1], flush=True)

q0, kz = carica(("piana", "intera", "reale", "nominale"), "lineare")
cicli_per_m = (filtri.modo(kz, Z, W) / W / Z[None, :]).mean()
base = np.load(HERE / ESITI / "A2_profili.npz")["senza_p1"]
P("### A2-bis, W=1990, b/a>0,10, Track 1, P=1. Profilo medio del punteggio sulle 61 posizioni della linea piana")
P("| Riflettore | quota attesa | quota del massimo del profilo (z≥8 m) | media nella fascia attesa ±1,5 m | senza riflettore | rapporto | previsione |")
P("|---|---|---|---|---|---|---|")
profili = {}
for fattore, righe, minimo in ((30, 330, 2.0), (10, 330, 1.3), (30, 927, 2.0)):
    f = HERE / "tracking" / f"K{K}_intera_piana_riflettore{fattore}_r{righe}.npz"
    q = np.load(f)["q"]
    s, b = filtri.linea(q, kz, Z, W)
    pr = filtri.mappe(s, b, K, W)[0.10, 1, "tutto", "aperto", 1].mean(axis=0)
    profili[f"x{fattore}_r{righe}"] = pr
    za = (righe / PRF) / cicli_per_m
    fascia = np.abs(Z - za) <= 1.5
    zmax = Z[Z >= 8.][np.argmax(pr[Z >= 8.])]
    rapporto = pr[fascia].mean() / base[fascia].mean()
    esito = []
    if fattore == 30:
        esito.append("massimo entro ±2 m: " + ("SÌ" if abs(zmax - za) <= 2 else "NO"))
    esito.append(f"rapporto ≥ {minimo}: " + ("SÌ" if rapporto >= minimo else "NO"))
    P(f"| x{fattore} a {righe} righe ({righe*0.065632:.1f} m di lato) | {za:.2f} m | {zmax:.2f} m | {pr[fascia].mean():.5f} | {base[fascia].mean():.5f} | {rapporto:.2f} | {'; '.join(esito)} |")
np.savez_compressed(HERE / ESITI / "A2bis_profili.npz", z=Z, senza=base, **profili)
for nome, pr in profili.items():
    righe = int(nome.split("_r")[1]); za = (righe / PRF) / cicli_per_m
    P(f"\nProfilo x1000 attorno alla quota attesa, {nome} (attesa {za:.1f} m; copie dei fianchi attese a {za-4.01:.1f} e {za+4.01:.1f} m):")
    P("  z:      " + " ".join(f"{z:6.1f}" for z in Z[(Z > za - 9) & (Z < za + 9)][::2]))
    P("  con:    " + " ".join(f"{1e3*v:6.2f}" for v in pr[(Z > za - 9) & (Z < za + 9)][::2]))
    P("  senza:  " + " ".join(f"{1e3*v:6.2f}" for v in base[(Z > za - 9) & (Z < za + 9)][::2]))
(HERE / ESITI / "TABELLE_A2bis.md").write_text("\n".join(out) + "\n")
