"""Conti aggiunti DOPO l'addendum 3 e dopo il terzo giro di revisione (non sigillati).
(1) Sulla linea vera, banco a meno 19.750 Hz, la quota delle 16 varianti con F1 e F1m.
(2) L'esito della regola sigillata con l'altra convenzione delle celle (celle che toccano l'intervallo): partenze in cui scatta F3 e J a P131.
(3) Con quali fianchi passano le varianti contate in J nei tratti vicini alla posizione fissata (da esiti/ADDENDUM_DOPO9).
Uso: SAR_K=3360 addendum_dopo10.py -> esiti/ADDENDUM_DOPO10_K{K}.json"""
import json, itertools
from comune import *
import analisi as an, sagome as sg
import addendum_fetta as af

R = json.loads((an.ESITI / f"ADDENDUM_3_RIFERIMENTO_K{an.K}.json").read_text(encoding="utf-8"))
D = json.loads((an.ESITI / f"ADDENDUM_DOPO9_K{an.K}.json").read_text(encoding="utf-8"))
A = af.A
AL = [(p, (z0 - 0.2499, z1 + 0.2499)) for p, (z0, z1) in A]
out = {}
q = [x["quota"] for k, x in R["manu_reale_seconda"]["varianti"].items() if k.startswith("F1")]
out["linea_vera_meno_F1_F1m_quota"] = {"minimo": min(q), "massimo": max(q), "varianti": len(q)}
print("(1)", out["linea_vera_meno_F1_F1m_quota"])
out["celle_che_toccano"] = {}
for lav in ("c1_reale_seconda", "c2_reale_seconda", "manu_rumore_seconda", "manu_reale_seconda"):
    sc = af.lungo_la_linea(sg.normalizza(an.carica_mappa(lav, "nominale", "F3")), AL)
    J = 0
    for f, c, w in itertools.product(an.FIANCHI, an.COMP, an.WS):
        m = sg.normalizza(an.carica_mappa(lav, "nominale", f, c, w))
        qq = sg.quota(m, AL)
        J += int(qq["uguali_o_meglio"] / qq["su"] < sg.SOGLIA and min(af.livelli(m, AL)) >= af.LIVELLO_ALTO)
    out["celle_che_toccano"][lav] = {"F3_scatta": sc, "J_a_P131": J}
    print("(2)", lav, len(sc), sc, "J", J)


def famiglie(lav, ps):
    fam = {}
    for k, x in D[lav]["varianti"].items():
        for p in ps:
            if p in x["congiunte"]:
                fam[k.split("|")[0]] = fam.get(k.split("|")[0], 0) + 1
    return fam


out["famiglie"] = {"c1_reale_seconda P115-130": famiglie("c1_reale_seconda", range(115, 131)), "c1_reale_seconda P32-35": famiglie("c1_reale_seconda", range(32, 36)),
                   "manu_reale_seconda P123-133": famiglie("manu_reale_seconda", range(123, 134)), "c2_reale_intera P132-136": famiglie("c2_reale_intera", range(132, 137)),
                   "manu_rumore_intera P72-82": famiglie("manu_rumore_intera", range(72, 83)), "manu_rumore_seconda": famiglie("manu_rumore_seconda", range(0, 137))}
for k, v in out["famiglie"].items():
    print("(3)", k, v)


def componenti(lav, ps):
    """Quante coppie variante-partenza contate in J hanno 2 componenti (ar) e quante la sola componente in range (r)."""
    c = {"ar": 0, "r": 0}
    for k, x in D[lav]["varianti"].items():
        c[k.split("|")[1]] += sum(1 for p in ps if p in x["congiunte"])
    return c


out["componenti"] = {"c1_reale_seconda P115-130": componenti("c1_reale_seconda", range(115, 131)), "c1_reale_seconda P125-130": componenti("c1_reale_seconda", range(125, 131)),
                     "manu_reale_seconda P123-133": componenti("manu_reale_seconda", range(123, 134)), "c2_reale_intera P132-136": componenti("c2_reale_intera", range(132, 137))}
out["F1_F1m_con_una_congiunta"] = {lav: sorted(k for k, x in D[lav]["varianti"].items() if k.startswith("F1") and x["congiunte"]) for lav in ("manu_reale_seconda", "manu_reale_intera", "manu_reale_prima")}
out["c1_reale_seconda F1|r|1990 congiunte"] = D["c1_reale_seconda"]["varianti"]["F1|r|1990"]["congiunte"]
out["c1_reale_seconda P130"] = sorted(k for k, x in D["c1_reale_seconda"]["varianti"].items() if 130 in x["congiunte"])
for k in ("componenti", "F1_F1m_con_una_congiunta", "c1_reale_seconda F1|r|1990 congiunte", "c1_reale_seconda P130"):
    print("(4)", k, out[k])
(an.ESITI / f"ADDENDUM_DOPO10_K{an.K}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
