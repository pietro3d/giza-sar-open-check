"""Conti aggiunti DOPO l'addendum 3 (non sigillati). Per le 9 serie, con i fianchi F1 e F3 a 2 componenti e finestra 1.990:
quanto è acceso il tratto P131-143 fra 0 e 35 m (colonna), la sagoma A lungo la linea alle quote nominali (posizione),
la statistica della quota e i 3 livelli. Serve a riportare con tutte e 2 le disposizioni dei fianchi quello che
l'addendum 3 dava solo per F3.
Uso: SAR_K=3360 addendum_dopo7.py -> esiti/ADDENDUM_DOPO7_K{K}.json"""
import json
from comune import *
import analisi as an, sagome as sg
import addendum_fetta as af

SERIE = {**af.VECCHI, **af.NUOVI}
out = {}
for lavoro, linea in SERIE.items():
    out[lavoro] = {}
    for f in ("F1", "F3"):
        n = sg.normalizza(an.carica_mappa(lavoro, "nominale", f, "ar", af.W1))
        col, q = sg.posizione(n), sg.quota(n, af.A)
        out[lavoro][f] = {"colonna": [col["uguali_o_meglio"], col["su"]], "posizione_lungo_la_linea": af.posizione(n, af.A),
                          "quota": [q["uguali_o_meglio"], q["su"]], "livelli": af.livelli(n, af.A)}
        print(f"{lavoro:22s} {f} colonna {out[lavoro][f]['colonna']} posizione {out[lavoro][f]['posizione_lungo_la_linea']} "
              f"quota {out[lavoro][f]['quota']} livelli {out[lavoro][f]['livelli']}")
p = an.ESITI / f"ADDENDUM_DOPO7_K{an.K}.json"
p.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
print("scritto", p)
