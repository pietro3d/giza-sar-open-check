"""Addendum C: la fila piantata attraverso i 7 filtri in serie (W=1990, modo aperto). Non scrive nulla nel 42."""
import sys, json
from pathlib import Path
import numpy as np
D42 = Path("/home/pietro/giza_sar_per_codex/42_sette_filtri_20261201")
sys.path.insert(0, str(D42)); sys.path.insert(0, str(D42 / "replica"))
import os; os.chdir(D42)
import prova, filtri
from prova import Z, K, carica
QUI = Path("/home/pietro/giza_sar_per_codex/43_manu_20261203")
PRF, W = 105899.339, 1990
out = []
def P(*a):
    out.append(" ".join(str(x) for x in a)); print(out[-1], flush=True)
q0, kz = carica(("piana", "intera", "reale", "nominale"), "lineare")
cicli_per_m = (filtri.modo(kz, Z, W) / W / Z[None, :]).mean()
def mappe_di(q):
    s, b = filtri.linea(q, kz, Z, W)
    return filtri.mappe(s, b, K, W)
M0 = mappe_di(q0)
casi = {}
for fattore, righe in ((30, 330), (10, 330), (30, 927)):
    q = np.load(D42 / "tracking" / f"K{K}_intera_piana_riflettore{fattore}_r{righe}.npz")["q"]
    casi[fattore, righe] = mappe_di(q)
ris = {}
def riga(chiave, fattore, righe):
    za = (righe / PRF) / cicli_per_m
    fascia = np.abs(Z - za) <= 1.5
    con, senza = casi[fattore, righe][chiave], M0[chiave]
    pc, ps = con.mean(axis=0), senza.mean(axis=0)
    zmax = float(Z[Z >= 8.][np.argmax(pc[Z >= 8.])]) if pc[Z >= 8.].max() > 0 else float("nan")
    fc, fs = float((con[:, fascia] > 0).mean()), float((senza[:, fascia] > 0).mean())
    mc, ms = float(pc[fascia].mean()), float(ps[fascia].mean())
    tot_c, tot_s = float((con[:, Z >= 8.] > 0).mean()), float((senza[:, Z >= 8.] > 0).mean())
    return dict(za=za, zmax=zmax, acc_con=fc, acc_senza=fs, med_con=mc, med_senza=ms, tot_con=tot_c, tot_senza=tot_s)
P("### Addendum C. W=1990, modo aperto, linea piana 61 posizioni. Fascia = quota attesa ±1,5 m")
P("| caso | b/a | Track | settore | S | P | attesa m | massimo profilo m | accese in fascia con | senza | media con | media senza | accese z≥8 con | senza |")
P("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
scelte = [(0.10, 1, "tutto", "aperto", 1), (0.10, 10, "tutto", "aperto", 8), (0.10, 10, "tutto", "aperto", 3), (0.10, 10, "tutto", "stesso", 8),
          (0.10, 50, "tutto", "aperto", 8), (0.20, 10, "tutto", "aperto", 8), (0.30, 10, "tutto", "aperto", 8), (0.30, 50, "tutto", "aperto", 8),
          (0.40, 10, "tutto", "aperto", 8), (0.60, 50, "tutto", "stesso", 8), (0.10, 10, "centrale", "aperto", 8), (0.10, 10, "fianchi", "aperto", 8)]
for (fattore, righe) in casi:
    for ch in scelte:
        r = riga(ch, fattore, righe); ris[f"x{fattore}_r{righe}|{ch}"] = r
        P(f"| x{fattore} r{righe} | >{ch[0]:.2f} | {ch[1]} | {ch[2]} | {ch[3]} | {ch[4]} | {r['za']:.1f} | {r['zmax']:.2f} | {100*r['acc_con']:.1f}% | {100*r['acc_senza']:.1f}% | {r['med_con']:.5f} | {r['med_senza']:.5f} | {100*r['tot_con']:.1f}% | {100*r['tot_senza']:.1f}% |")
# conteggio su tutte le combinazioni: in quante la fascia a x30 r330 resta (>=50% e >=2 volte)
tutte = list(M0.keys()); resta = {c: 0 for c in casi}
for c in casi:
    for ch in tutte:
        r = riga(ch, *c)
        if r["acc_con"] >= 0.5 and r["acc_con"] >= 2 * r["acc_senza"]: resta[c] += 1
P(f"\nCombinazioni (b/a, Track, settore, S, P) a W=1990: {len(tutte)}. Fascia presente (>=50% accese e >=2 volte senza riflettore): " + ", ".join(f"x{c[0]} r{c[1]}: {n}" for c, n in resta.items()))
(QUI / "TABELLE_C.md").write_text("\n".join(out) + "\n"); json.dump(ris, open(QUI / "C.json", "w"), indent=1)
