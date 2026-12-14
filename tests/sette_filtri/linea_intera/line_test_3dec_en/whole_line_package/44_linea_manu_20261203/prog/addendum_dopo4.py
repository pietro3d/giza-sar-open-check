"""Quarto controllo aggiunto DOPO aver visto i risultati (3 dicembre 2026, dopo le 19:30 UTC). Non sta nel protocollo e non decide niente.
A8: profilo in quota del tratto sopra il pozzo. Media della mappa normalizzata (F1, 2 componenti, W primaria, filtri aperti) su P131-143 e su
P137-143, per fasce di 5 m da 0 a 100 m, sulle 3 linee, e lo stesso per la sola ampiezza (luminosità di lato normalizzata).
Uso: SAR_K=3360 addendum_dopo4.py  ->  esiti/ADDENDUM_DOPO4_K{K}.json"""
import json
from comune import *
import analisi as an, sagome as sg
from scipy import stats

K, Z = an.K, sg.Z
ris = {"nota": "calcolato dopo aver visto i risultati, non nel protocollo sigillato", "fasce_m": [[z0, z0 + 5] for z0 in range(0, 100, 5)], "A8": {}}
for nome, lavoro, linea in (("linea_vera", "manu_reale_intera", "manu"), ("C1", "c1_reale_intera", "c1"), ("C2", "c2_reale_intera", "c2")):
    t = sg.normalizza(an.carica_mappa(lavoro))
    l = sg.normalizza(an.carica_L(linea))
    d = {"mappa_P131_143": [], "mappa_P137_143": [], "ampiezza_P131_143": [], "ampiezza_P137_143": []}
    for z0 in range(0, 100, 5):
        zz = (Z >= z0) & (Z < z0 + 5)
        d["mappa_P131_143"].append(round(float(t[131:144][:, zz].mean()), 3)); d["mappa_P137_143"].append(round(float(t[137:144][:, zz].mean()), 3))
        d["ampiezza_P131_143"].append(round(float(l[131:144][:, zz].mean()), 3)); d["ampiezza_P137_143"].append(round(float(l[137:144][:, zz].mean()), 3))
    a, b = (Z >= 0) & (Z < 35), (Z >= 35) & (Z < 100)
    d["mappa_P131_143_0_35"] = round(float(t[131:144][:, a].mean()), 3); d["mappa_P131_143_35_100"] = round(float(t[131:144][:, b].mean()), 3)
    d["ampiezza_P131_143_0_35"] = round(float(l[131:144][:, a].mean()), 3); d["ampiezza_P131_143_35_100"] = round(float(l[131:144][:, b].mean()), 3)
    for tratto in ("P131_143", "P137_143"):                 # quanto il profilo della mappa segue quello dell'ampiezza: 20 fasce NON indipendenti
        d[f"spearman_profili_{tratto}_20_fasce"] = round(float(stats.spearmanr(d[f"mappa_{tratto}"], d[f"ampiezza_{tratto}"]).statistic), 3)
        d[f"spearman_profili_{tratto}_0_45"] = round(float(stats.spearmanr(d[f"mappa_{tratto}"][:9], d[f"ampiezza_{tratto}"][:9]).statistic), 3)
    ris["A8"][nome] = d
    print(nome)
    for k, v in d.items():
        print("  ", k, v)
(an.ESITI / f"ADDENDUM_DOPO4_K{K}.json").write_text(json.dumps(ris, ensure_ascii=False, indent=1) + "\n")
print("scritto", an.ESITI / f"ADDENDUM_DOPO4_K{K}.json")
