"""Tabelle dell'esito dai JSON di prova.py (nessun calcolo nuovo, salvo il datum stradale alla regolazione primaria)."""
import collections, json, os, sys
from pathlib import Path
import numpy as np
import prova
from prova import HERE, ESITI, PRIMARIA, LIVELLI, SERIE, leggi_w, mappa, valuta, comuni

E = HERE / ESITI
v = json.loads((E / "VALUTAZIONE.json").read_text())
chiave = lambda r: (r["w"], r["ba"], r["t"], r["settore"], r["s"], r["p"], r["modo"])
prim = next(r for r in v if chiave(r) == tuple(PRIMARIA[k] for k in ("w", "ba", "t", "settore", "s", "p", "modo")))
out = []
def P(*a): out.append(" ".join(str(x) for x in a))
fmt = lambda x: "n.d." if x is None else f"{x:+.5f}"

P(f"## 1. Regolazione primaria (W={PRIMARIA['w']}, b/a>{PRIMARIA['ba']}, Track {PRIMARIA['t']}, P={PRIMARIA['p']}, S {PRIMARIA['s']}, modo {PRIMARIA['modo']}, settore {PRIMARIA['settore']})")
P("| Livello | D pozzo | D mescolato | D rumore | D piana / piana sud | D metà 1 / 2 | posto fra le 24 traslazioni | criteri passati | esito |")
P("|---|---|---|---|---|---|---|---|---|")
for n in LIVELLI:
    r = prim["veri"][n]; c = r["criteri"]
    P(f"| {n[-2:]} | {fmt(r['D'])} | {fmt(r['D_mescolato'])} | {fmt(r['D_rumore'])} | {fmt(r['D_piane'][0])} / {fmt(r['D_piane'][1])} | {fmt(r['D_meta'][0])} / {fmt(r['D_meta'][1])} | "
      f"{'n.d.' if r['rango_locale'] is None else str(r['rango_locale'][0]) + ' su ' + str(r['rango_locale'][1])} | {sum(x is True for x in c.values())} su 7 ({', '.join(k for k, x in c.items() if x is not True)} no) | {r['esito']} |")
P("Celle accese alla primaria (%):", {k: round(a, 2) for k, a in prim["accese"].items()})
linee, _, fonti = comuni()
arch = leggi_w("lineare", PRIMARIA["w"])
mp = {s: mappa(a, *(PRIMARIA[k] for k in ("ba", "t", "settore", "s", "p", "modo"))) for s, a in arch.items()}
P("Datum stradale (sensibilità):", {n[-2:]: (lambda r: (round(r["D"], 5), r["esito"]))(valuta(mp, n, linee[n]["bersagli"][0], linee)) for n in LIVELLI})
P("Punteggio massimo nelle mappe alla primaria:", {"_".join(s[:1] + s[2:]): round(float(m.max()), 4) for s, m in mp.items() if s[1] == "intera"})

P("\n## 2. Le", len(v), "combinazioni")
nv = collections.Counter(); nf = collections.Counter(); tot_v = tot_f = 0; tutti3 = []
for r in v:
    for n, t in r["veri"].items(): nv[n, t["esito"]] += 1
    for n, t in r["finti"].items(): nf[n, t["esito"]] += 1
    pv = sum(t["esito"] == "POSITIVO" for t in r["veri"].values()); pf = sum(t["esito"] == "POSITIVO" for t in r["finti"].values())
    tot_v += pv; tot_f += pf
    if pv == 3: tutti3.append((chiave(r), pf))
P("| Bersaglio | POSITIVO | NEGATIVO | non valutabile |"); P("|---|---|---|---|")
for n in LIVELLI: P(f"| {n[-2:]} vero | {nv[n, 'POSITIVO']} | {nv[n, 'NEGATIVO']} | {nv[n, 'NON VALUTABILE']} |")
for n in sorted({k[0] for k in nf}): P(f"| finto {n[8:]} m | {nf[n, 'POSITIVO']} | {nf[n, 'NEGATIVO']} | {nf[n, 'NON VALUTABILE']} |")
fv, ff = tot_v / (3 * len(v)), tot_f / (12 * len(v))
P(f"Frazione di POSITIVI: livelli veri {tot_v} su {3*len(v)} = {100*fv:.3f}% | bersagli finti {tot_f} su {12*len(v)} = {100*ff:.3f}% | rapporto {'n.d.' if ff == 0 else round(fv/ff, 2)}")
P("Combinazioni con i 3 livelli tutti POSITIVI:", len(tutti3), "| di cui con al massimo 1 finto POSITIVO:", sum(pf <= 1 for _, pf in tutti3))
for c, pf in tutti3[:15]: P("   ", c, "finti positivi", pf)
per = collections.Counter()
for r in v:
    for n, t in r["veri"].items():
        if t["esito"] == "POSITIVO":
            for k in ("w", "ba", "t", "settore", "s", "p", "modo"): per[n[-2:], k, r[k]] += 1
P("Dove cadono i POSITIVI dei livelli veri (livello, filtro, valore: quante combinazioni):")
for k, c in sorted(per.items(), key=lambda x: (x[0][0], x[0][1], str(x[0][2]))): P("   ", k, c)
quasi = collections.Counter(sum(x is True for x in t["criteri"].values()) for r in v for t in r["veri"].values())
quasif = collections.Counter(sum(x is True for x in t["criteri"].values()) for r in v for t in r["finti"].values())
P("Criteri passati su 7, distribuzione (veri):", dict(sorted(quasi.items())), "| (finti):", dict(sorted(quasif.items())))

P("\n## 3. Celle accese (%) al variare di b/a, W primario, Track 10, settore tutto, S aperto, modo aperto")
P("| b/a > | P | pozzo L1 | piana | rumore L1 | mescolato L1 |"); P("|---|---|---|---|---|---|")
for r in v:
    if r["w"] == PRIMARIA["w"] and r["t"] == 10 and r["settore"] == "tutto" and r["s"] == "aperto" and r["modo"] == "aperto" and r["p"] in (1, 8):
        a = r["accese"]; P(f"| {r['ba']:.2f} | {r['p']} | {a['pozzo_L1']:.2f} | {a['piana']:.2f} | {a['rumore_L1']:.2f} | {a['mescolato_L1']:.2f} |")
dif = [max(r["accese"][k] for k in ("pozzo_L1", "piana", "rumore_L1")) - min(r["accese"][k] for k in ("pozzo_L1", "piana", "rumore_L1")) for r in v]
P(f"Differenza massima fra pozzo, piana e rumore su tutte le combinazioni: mediana {np.median(dif):.2f} punti, massimo {max(dif):.2f}; combinazioni sopra 5 punti: {sum(d > 5 for d in dif)} su {len(v)}")

if (E / "PIANTA.json").exists():
    d = json.loads((E / "PIANTA.json").read_text())
    P(f"\n## 4. Segnale piantato su L2 a 62,15 m (rms del modulo dei vettori {1e3*d['rms_modulo_q_m']:.3f} mm)")
    P("| W | A (volte rms) | combinazioni POSITIVE su 1.080 | alla regolazione primaria: D | esito | criteri falliti |"); P("|---|---|---|---|---|---|")
    c = collections.Counter((r["w"], r["A"]) for r in d["righe"] if r["esito"] == "POSITIVO")
    for w in sorted({r["w"] for r in d["righe"]}, reverse=True):
        for a in sorted({r["A"] for r in d["righe"]}):
            r = next(x for x in d["righe"] if x["w"] == w and x["A"] == a and all(x[k] == PRIMARIA[k] for k in ("ba", "t", "settore", "s", "p", "modo")))
            P(f"| {w} | {a} | {c[w, a]} | {fmt(r['D'])} | {r['esito']} | {', '.join(k for k, x in r['criteri'].items() if x is not True) or 'nessuno'} |")
if (E / "SENSIBILITA_per_look.json").exists():
    d = json.loads((E / "SENSIBILITA_per_look.json").read_text())
    P("\n## 5. Fuoco per-look alla regolazione primaria:", {n[-2:]: (round(r["D"], 5), r["esito"]) for n, r in d.items()})
(E / "TABELLE.md").write_text("\n".join(out) + "\n")
print("\n".join(out))
