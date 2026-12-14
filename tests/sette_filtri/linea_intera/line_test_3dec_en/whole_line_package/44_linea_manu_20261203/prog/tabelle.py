"""Tabelle in markdown dalle statistiche della prova (esiti/STATISTICHE_K*.json e VERIFICA_PREVISIONE_K*.json). Uso: SAR_K=3360 tabelle.py"""
import json
from comune import *
import analisi as an

K, W1 = an.K, an.W1
r = json.loads((RADICE / "esiti" / f"STATISTICHE_K{K}.json").read_text())
out = []
def P(*a):
    out.append(" ".join(str(x) for x in a)); print(out[-1])
def f(d):
    return f"{d['uguali_o_meglio']} su {d['su']}"
NOMI = {"manu_reale_intera|nominale": "Linea vera", "manu_reale_intera|mescolato": "Linea vera, coppie mescolate", "manu_rumore_intera|nominale": "Linea vera, rumore",
        "manu_reale_prima|nominale": "Linea vera, prima metà dello spettro", "manu_reale_seconda|nominale": "Linea vera, seconda metà dello spettro",
        "c1_reale_intera|nominale": "Controllo C1 (138 m a nord)", "c2_reale_intera|nominale": "Controllo C2 (85 m a nord)"}

P(f"# Tabelle, K = {K}, finestra primaria {W1}\n")
P("Ogni casella dice quante traslazioni della sagoma fanno uguale o meglio della sagoma al suo posto. Riconosciuta = meno del 2,5% nella quota o nella quota a posizione libera.\n")
for s in "ABC":
    P(f"\n## 1{s.lower()}. Sagoma {s}, mappa a filtri aperti normalizzata, fianchi F1, 2 componenti, W = {W1}")
    P("| Serie | celle accese % | colonna P131-143 | quota | quota a posizione libera (spostamento del massimo) | 2 dimensioni | riconosciuta |")
    P("|---|---|---|---|---|---|---|")
    for k, nome in NOMI.items():
        if k not in r["serie"]:
            continue
        t = r["serie"][k][s]
        P(f"| {nome} | {r['serie'][k]['accese_pct']:.0f} | {f(t['posizione'])} | {f(t['quota'])} | {f(t['quota_libera'])} ({t['quota_libera']['dp_del_massimo']:+d}) | {f(t['due_d'])} | {'sì' if t['riconosciuta'] else 'no'} |")
    for linea in an.LINEE_L:
        t = r["previsione_L"][linea][s]
        P(f"| Sola ampiezza (L), linea {linea} |  | {f(t['posizione'])} | {f(t['quota'])} | {f(t['quota_libera'])} ({t['quota_libera']['dp_del_massimo']:+d}) | {f(t['due_d'])} | {'sì' if t['riconosciuta'] else 'no'} |")
    if "residuo" in r:
        t = r["residuo"][s]
        P(f"| Linea vera, residuo tolta L (beta {r['residuo']['beta']:.3f}) |  | {f(t['posizione'])} | {f(t['quota'])} | {f(t['quota_libera'])} ({t['quota_libera']['dp_del_massimo']:+d}) | {f(t['due_d'])} | {'sì' if t['riconosciuta'] else 'no'} |")
    for chiave, nome in (("sagoma", "Sua figura 07, valori letti"), ("sagoma_normalizzata", "Sua figura 07, normalizzata")):
        t = r["figura07"][chiave][s]
        P(f"| {nome} (traslazioni fino a 100 m) |  | {f(t['posizione'])} | {f(t['quota'])} | {f(t['quota_libera'])} ({t['quota_libera']['dp_del_massimo']:+d}) | {f(t['due_d'])} | {'sì' if t['riconosciuta'] else 'no'} |")

if r["sensibilita"]:
    P("\n## 2. Sensibilità sulla linea vera, sagoma A (quota / quota a posizione libera / colonna)")
    P("| Fianchi | componenti | W | filtri aperti | b/a sopra 0,10 |"); P("|---|---|---|---|---|")
    for fi in an.FIANCHI:
        for c in an.COMP:
            for w in an.WS:
                v = []
                for filtro in ("aperta", "ba10"):
                    t = r["sensibilita"][f"{fi}|{c}|{w}|{filtro}"]["A"]
                    v.append(f"{f(t['quota'])} / {f(t['quota_libera'])} / {f(t['posizione'])}{' RICONOSCIUTA' if t['riconosciuta'] else ''}")
                P(f"| {fi} | {'azimut e range' if c == 'ar' else 'solo range'} | {w} | {v[0]} | {v[1]} |")
    P("\nSagome B e C con la mappa primaria e mappa primaria senza normalizzazione.")
    P("| Variante | sagoma | quota | quota a posizione libera | colonna | riconosciuta |"); P("|---|---|---|---|---|---|")
    for nome, chiave in (("primaria", f"F1|ar|{W1}|aperta"), ("non normalizzata", f"F1|ar|{W1}|aperta|non_normalizzata")):
        for s in "ABC":
            t = r["sensibilita"][chiave][s]
            P(f"| {nome} | {s} | {f(t['quota'])} | {f(t['quota_libera'])} | {f(t['posizione'])} | {'sì' if t['riconosciuta'] else 'no'} |")
    sc = r.get("scala_esplorativa", {})
    if sc:
        P("\nEsplorativa. Sagoma A con le quote moltiplicate per un fattore (valore, e quante posizioni lungo la linea fanno uguale o meglio).")
        P("| fattore | " + " | ".join(k for k in sc) + " |"); P("|---|" + "---|" * len(sc))
        P("| valore | " + " | ".join(f"{v['valore']:.3f}" for v in sc.values()) + " |")
        P("| uguali o meglio | " + " | ".join(f"{v['uguali_o_meglio_lungo_la_linea']}/{v['su']}" for v in sc.values()) + " |")

P("\n## 3. Luminosità di lato. Spearman fra la mappa a filtri aperti e L, celle da 8 m in giù")
for linea, d in r["luminosita"].items():
    for chiave, v in d.items():
        a = v["a_kappa_1"]; n = v["a_kappa_1_normalizzate"]
        P(f"\n**{linea}, {chiave}** (fianchi, componenti, W). A kappa 1 rho = {a['rho']:+.3f}, scorrimenti uguali o migliori {a['uguali_o_meglio']} su {a['su']} (media {a['nullo_medio']:+.3f}, massimo {a['nullo_max']:+.3f}). "
          f"Normalizzate rho = {n['rho']:+.3f}, {n['uguali_o_meglio']} su {n['su']}. Kappa del massimo {v['kappa_del_massimo']:.1f}.")
        P("| kappa | " + " | ".join(f"{k:.1f}" for k in v["kappa"]) + " |"); P("|---|" + "---|" * len(v["kappa"]))
        P("| stesse colonne | " + " | ".join(f"{x:+.3f}" for x in v["rho"]) + " |")
        for sc_ in an.SCARTI_L[1:]:
            P(f"| {abs(sc_)} colonne più in qua | " + " | ".join(f"{x:+.3f}" for x in v[f"rho_scarto{sc_}"]) + " |")

P("\n## 4. La sua figura 07 (riletta dai colori, non cieca)")
for chiave, v in r["figura07"].items():
    if chiave.startswith("contro_L"):
        P(f"\n**Sua figura contro L, lisciatura di {chiave.split('_W')[1]} coppie.** Kappa del massimo {v['kappa_del_massimo']:.1f}: rho = {v['al_massimo']['rho']:+.3f}, scorrimenti uguali o migliori {v['al_massimo']['uguali_o_meglio']} su {v['al_massimo']['su']} "
          f"(massimo {v['al_massimo']['nullo_max']:+.3f}). A kappa 1: rho = {v['a_kappa_1']['rho']:+.3f}, {v['a_kappa_1']['uguali_o_meglio']} su {v['a_kappa_1']['su']}.")
        P("| kappa | " + " | ".join(f"{k:.1f}" for k in v["kappa"]) + " |"); P("|---|" + "---|" * len(v["kappa"]))
        P("| stesse colonne | " + " | ".join(f"{x:+.3f}" for x in v["rho"]) + " |")
        P("| 200 colonne più in qua | " + " | ".join(f"{x:+.3f}" for x in v["rho_scarto-200"]) + " |")
nostre = {k: v for k, v in r["figura07"].items() if k.startswith("contro_nostra")}
if nostre:
    P("\n**La nostra mappa contro la sua figura** (Spearman da 8 m in giù, scorrimenti lungo la linea).")
    P("| fianchi | componenti | W | rho | scorrimenti uguali o migliori | massimo degli scorrimenti |"); P("|---|---|---|---|---|---|")
    for k, v in nostre.items():
        _, fi, c, w = k.split("|")
        P(f"| {fi} | {'azimut e range' if c == 'ar' else 'solo range'} | {w} | {v['rho']:+.3f} | {v['uguali_o_meglio']} su {v['su']} | {v['nullo_max']:+.3f} |")

pv = RADICE / "esiti" / f"VERIFICA_PREVISIONE_K{K}.json"
if pv.exists():
    v = json.loads(pv.read_text())
    P("\n## 5. Verifica delle previsioni scritte prima del tracking (PREVISIONE_L.md)")
    P("| Mappa della linea | rho con L della linea vera | con L di C1 | con L di C2 | media sul 5% di celle indicate dall'ampiezza | scorrimenti uguali o migliori |"); P("|---|---|---|---|---|---|")
    for l, m in v["matrice_rho"].items():
        t = v["top5"][l]
        P(f"| {l} | {m['manu']:+.3f} | {m['c1']:+.3f} | {m['c2']:+.3f} | {t['media']:.3f} | {t['uguali_o_meglio']} su {t['su']} (massimo {t['nullo_max']:.3f}) |")
    P("\n| Linea | macchia prevista | media della mappa normalizzata |"); P("|---|---|---|")
    for l, mm in v["macchie"].items():
        for m in mm:
            P(f"| {l} | P{m['P_da']}-{m['P_a']}, {m['z_da']:.1f}-{m['z_a']:.1f} m ({m['celle']} celle) | {m['media_mappa_normalizzata']:.3f} |")
(RADICE / "esiti" / f"TABELLE_K{K}.md").write_text("\n".join(out) + "\n")
