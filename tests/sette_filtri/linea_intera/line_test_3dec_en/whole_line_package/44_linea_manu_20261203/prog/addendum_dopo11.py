"""Conto aggiunto DOPO l'addendum 3 (non sigillato), letto dalla tabella di ADDENDUM_DOPO9.
Dove cadono lungo la linea le partenze con J almeno 1: quante stanno nella zona P109-P136 (28 partenze su 137), serie per serie.
La zona è stata scelta guardando la tabella, quindi qui non si calcola nessuna probabilità. Con uno scorrimento della zona lungo la linea si vede quante altre zone
della stessa larghezza raccolgono altrettante partenze dei 4 controlli sui dati veri.
Uso: SAR_K=3360 addendum_dopo11.py -> esiti/ADDENDUM_DOPO11_K{K}.json"""
import json
from comune import *
import analisi as an

D = json.loads((an.ESITI / f"ADDENDUM_DOPO9_K{an.K}.json").read_text(encoding="utf-8"))
Z0, Z1 = 109, 136
serie = [k for k in D if k != "controlli_e_rumore"]
out = {"zona": [Z0, Z1], "larghezza": Z1 - Z0 + 1, "serie": {}}
for s in serie:
    ps = D[s]["partenze_con_J_almeno_1"]
    dentro = [p for p in ps if Z0 <= p <= Z1]
    out["serie"][s] = {"partenze": len(ps), "nella_zona": len(dentro), "quali": dentro}
    print(f"{s:22s} J>=1 in {len(ps):2d} partenze, nella zona {len(dentro):2d}  {dentro}")
veri = [s for s in serie if "rumore" not in s]
ctrl = [s for s in veri if s.startswith("c")]
rum = [s for s in serie if "rumore" in s]
out["serie_sui_dati_veri_con_un_tratto_nella_zona"] = [sum(1 for s in veri if out["serie"][s]["nella_zona"]), len(veri)]
out["serie_di_rumore_con_un_tratto_nella_zona"] = [sum(1 for s in rum if out["serie"][s]["nella_zona"]), len(rum)]
tot = sum(out["serie"][s]["partenze"] for s in ctrl); den = sum(out["serie"][s]["nella_zona"] for s in ctrl)
out["controlli_veri"] = {"partenze_con_J_almeno_1": tot, "nella_zona": den, "partenze_nella_zona": len(ctrl) * (Z1 - Z0 + 1), "partenze_fuori": len(ctrl) * (137 - (Z1 - Z0 + 1)), "fuori": tot - den}
# quante zone della stessa larghezza raccolgono altrettante partenze dei 4 controlli veri
L = Z1 - Z0 + 1
conta = []
for a in range(0, 137 - L + 1):
    conta.append(sum(1 for s in ctrl for p in D[s]["partenze_con_J_almeno_1"] if a <= p <= a + L - 1))
out["scorrimento_della_zona"] = {"zone": len(conta), "uguali_o_meglio": sum(1 for c in conta if c >= den), "massimo": max(conta), "dove_il_massimo": [a for a, c in enumerate(conta) if c == max(conta)]}
print(out["serie_sui_dati_veri_con_un_tratto_nella_zona"], out["serie_di_rumore_con_un_tratto_nella_zona"], out["controlli_veri"], out["scorrimento_della_zona"])
(an.ESITI / f"ADDENDUM_DOPO11_K{an.K}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
