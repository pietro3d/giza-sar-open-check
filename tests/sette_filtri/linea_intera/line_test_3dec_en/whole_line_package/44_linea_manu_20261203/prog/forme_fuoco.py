"""Controllo aggiunto DOPO aver visto i risultati (3 dicembre 2026, sera), chiesto dal revisore avversario.
Il fuoco della prova è lineare nel numero della coppia. Il codice sigillato del 1 dicembre (42_sette_filtri_20261201/focalizzazione.py,
numeri_onda) contiene altre 4 forme del numero d'onda, variabili nel tempo. Qui si misura di quanto si scostano dal lineare:
la pendenza rispetto al lineare (che cambia solo la scala delle quote) e la fase che resta, tolta una retta, dentro una finestra da W coppie
(l'unica parte che il fit della finestra non assorbe).
Uso: SAR_K=3360 forme_fuoco.py  ->  esiti/FORME_FUOCO_K{K}.json"""
import json
from comune import *
import analisi as an
from focalizzazione import FuocoGeometrico

K, W = an.K, an.W1
S = Scena("X50")
geo = FuocoGeometrico(S, json.loads((R42 / "replica/ice/ice_slc.json").read_text())["properties"])
POS = (0, 74, 131, 141, 148)
kz, g = geo.numeri_onda(punti_enu(np.array(POS, dtype=float)), 0, 0)
ris = {"nota": "calcolato dopo aver visto i risultati, non nel protocollo sigillato", "K": K, "W": W, "posizioni": list(POS), "forme": {}}
x = np.arange(W)
for nome in ("orbita", "per_look", "per_look_bordo_scena", "v19"):
    pend, res = [], []
    for i in range(len(POS)):
        k, kl = kz[nome][i], kz["lineare"][i]
        pend.append(float(np.polyfit(kl, k, 1)[0]))
        peggio = 0.0
        for s in range(0, K - W + 1, 50):
            seg = k[s:s + W]
            peggio = max(peggio, float(np.abs(seg - np.polyval(np.polyfit(x, seg, 1), x)).max()))
        res.append(peggio)
    ris["forme"][nome] = {"pendenza_rispetto_al_lineare": [round(p, 5) for p in pend],
                          "fase_residua_massima_rad_a_30_m": [round(r * 30, 4) for r in res],
                          "fase_residua_massima_rad_a_100_m": [round(r * 100, 4) for r in res]}
    print(nome, ris["forme"][nome])
(an.ESITI / f"FORME_FUOCO_K{K}.json").write_text(json.dumps(ris, ensure_ascii=False, indent=1) + "\n")
print("scritto", an.ESITI / f"FORME_FUOCO_K{K}.json")
