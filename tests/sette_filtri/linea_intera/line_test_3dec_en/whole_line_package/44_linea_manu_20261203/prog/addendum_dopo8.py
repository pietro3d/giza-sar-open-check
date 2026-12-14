"""Conti aggiunti DOPO l'addendum 3 e dopo il terzo giro di revisione (non sigillati).
Il criterio congiunto dell'addendum 3 (statistica della quota sotto il 2,5% E tutti e 3 i livelli ad almeno 0,60) applicato
non solo alla posizione fissata ma a ognuna delle 137 partenze lungo la linea, sulle 9 serie, con F1 e con F3
(2 componenti, finestra 1.990). Per ogni partenza in cui la quota scatta: quante traslazioni in quota fanno uguale o meglio,
i 3 livelli, lo stesso conto con le celle che toccano l'intervallo e dopo aver tolto la luminosità di lato.
Uso: SAR_K=3360 addendum_dopo8.py -> esiti/ADDENDUM_DOPO8_K{K}.json"""
import json
from comune import *
import analisi as an, sagome as sg
import addendum_fetta as af

SERIE = {**af.VECCHI, **af.NUOVI}
A = af.A
AL = [(p, (z0 - 0.2499, z1 + 0.2499)) for p, (z0, z1) in A]      # celle da 0,5 m che toccano l'intervallo (come A13)


def conta(n, liv, dp):
    a0 = sg.sagoma(n, liv, dp, 0.0)
    nulli = [x for x in (sg.sagoma(n, liv, dp, dz) for dz in sg.DZ if abs(dz) >= sg.ESCLUSO_Z) if x is not None]
    return [int(sum(x >= a0 for x in nulli)), len(nulli)]


def livelli(n, liv, dp):
    return af.livelli(n, [((p0 + dp, p1 + dp), zz) for (p0, p1), zz in liv])


out, tot = {}, {"F1": [0, 0, 0], "F3": [0, 0, 0]}
for lavoro, linea in SERIE.items():
    out[lavoro] = {}
    for f in ("F1", "F3"):
        t = an.carica_mappa(lavoro, "nominale", f, "ar", af.W1)
        n = sg.normalizza(t)
        res, beta = an.residuo(t, an.carica_L(linea, af.W1))
        dps = sg._dp_validi(n, A)
        righe = []
        for dp in dps:
            q = conta(n, A, dp)
            if q[0] / q[1] < sg.SOGLIA:
                liv = livelli(n, A, dp)
                righe.append({"P": 131 + dp, "quota": q, "livelli": liv, "congiunta": bool(min(liv) >= af.LIVELLO_ALTO),
                              "celle_che_toccano": conta(n, AL, dp), "tolta_la_luminosita": conta(res, A, dp)})
        cong = [r for r in righe if r["congiunta"]]
        out[lavoro][f] = {"partenze": len(dps), "scatta": [r["P"] for r in righe], "congiunte": [r["P"] for r in cong],
                          "congiunte_con_0": [r["P"] for r in cong if r["quota"][0] == 0], "dettaglio": righe}
        tot[f][0] += len(dps); tot[f][1] += len(righe); tot[f][2] += len(cong)
        print(f"{lavoro:22s} {f} scatta {len(righe):2d} congiunte {len(cong):2d} {[r['P'] for r in cong]}", flush=True)
        for r in cong:
            print(f"      P{r['P']:<3d} quota {r['quota'][0]:2d} su {r['quota'][1]} livelli {r['livelli']} celle che toccano {r['celle_che_toccano'][0]} tolta L {r['tolta_la_luminosita'][0]}")
out["totali"] = {f: {"partenze": v[0], "scatta": v[1], "congiunte": v[2]} for f, v in tot.items()}
print("totali", out["totali"])
p = an.ESITI / f"ADDENDUM_DOPO8_K{an.K}.json"
p.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("scritto", p)
