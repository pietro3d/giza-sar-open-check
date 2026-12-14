"""Secondo gruppo di controlli aggiunti DOPO aver visto i risultati (3 dicembre 2026, dopo le 19:10 UTC). Non stanno nel protocollo e non decidono niente.
A6: la statistica della quota della sagoma A su TUTTE le serie e tutte le varianti (fianchi, componenti, finestra), filtri aperti.
A7: la variante F3 a W primaria, guardata a fondo (livelli singoli, posizione lungo la linea, residuo tolta L, L sola).
Uso: SAR_K=3360 addendum_dopo2.py  ->  esiti/ADDENDUM_DOPO2_K{K}.json"""
import json
from comune import *
import analisi as an, sagome as sg

K, W1 = an.K, an.W1
Z = sg.Z
ris = {"nota": "calcolato dopo aver visto i risultati, non nel protocollo sigillato", "A6": {}, "A7": {}}
SERIE = [("manu_reale_intera", "nominale"), ("manu_reale_intera", "mescolato"), ("manu_rumore_intera", "nominale"), ("manu_reale_prima", "nominale"),
         ("manu_reale_seconda", "nominale"), ("c1_reale_intera", "nominale"), ("c2_reale_intera", "nominale")]
print("A6. sagoma A, quota / quota a posizione libera, filtri aperti, per serie e variante")
for lavoro, ordine in SERIE:
    for fi in an.FIANCHI:
        for c in an.COMP:
            for w in an.WS:
                try:
                    t = sg.normalizza(an.carica_mappa(lavoro, ordine, fi, c, w))
                except FileNotFoundError:
                    continue
                d = {}
                for s in "ABC":
                    q, ql = sg.quota(t, sg.SAGOME[s]), sg.quota_libera(t, sg.SAGOME[s])
                    d[s] = {"quota": q["uguali_o_meglio"], "libera": ql["uguali_o_meglio"], "su": q["su"],
                            "riconosciuta": bool(q["uguali_o_meglio"] / q["su"] < sg.SOGLIA or ql["uguali_o_meglio"] / ql["su"] < sg.SOGLIA)}
                ris["A6"][f"{lavoro}|{ordine}|{fi}|{c}|{w}"] = d
conti = {}
for k, d in ris["A6"].items():
    lavoro, ordine, fi, c, w = k.split("|")
    for s in "ABC":
        e = conti.setdefault(f"{lavoro}|{ordine}", {}).setdefault(s, {"mappe": 0, "riconosciute": 0, "quali": []})
        e["mappe"] += 1
        if d[s]["riconosciuta"]:
            e["riconosciute"] += 1; e["quali"].append(f"{fi}|{c}|{w} ({d[s]['quota']}, {d[s]['libera']})")
ris["A6_conti"] = conti
for serie, d in conti.items():
    print(f"  {serie}: " + " | ".join(f"{s}: {d[s]['riconosciute']}/{d[s]['mappe']} {d[s]['quali']}" for s in "ABC"))
tot = {s: [sum(d[s]["riconosciute"] for d in conti.values()), sum(d[s]["mappe"] for d in conti.values())] for s in "ABC"}
print("  totale su tutte le serie:", tot)

print("A7. variante F3, 2 componenti, W primaria")
def per_livello(t, livelli):
    out = []
    for (p0, p1), (z0, z1) in livelli:
        zz = (Z >= z0) & (Z <= z1)
        out.append(float(t[p0:p1 + 1][:, zz].mean()))
    return out
for nome, (lavoro, ordine) in {"intera": SERIE[0], "prima": SERIE[3], "seconda": SERIE[4]}.items():
    d = {}
    for fi in ("F1", "F3"):
        t = an.carica_mappa(lavoro, ordine, fi, "ar", W1); tn = sg.normalizza(t)
        liv = sg.SAGOME["A"]
        a0 = sg.sagoma(tn, liv)
        lungo = [sg.sagoma(tn, liv, dp, 0.0) for dp in sg._dp_validi(tn, liv) if abs(dp) >= sg.ESCLUSO_P]
        # quota per ogni livello da solo
        soli = []
        for one in liv:
            q = sg.quota(tn, [one])
            soli.append([q["uguali_o_meglio"], q["su"]])
        d[fi] = {"valore": a0, "per_livello": per_livello(tn, liv), "lungo_la_linea_uguali_o_meglio": int(sum(x >= a0 for x in lungo)), "lungo_la_linea_su": len(lungo),
                 "quota_per_livello_da_solo": soli}
        if nome == "intera":
            l = an.carica_L("manu", W1, 0, 1.0)
            res, beta = an.residuo(t, l)
            r = sg.tutte(res, liv, normalizzata=False)
            d[fi]["residuo_tolta_L"] = {"beta": beta, "quota": r["quota"]["uguali_o_meglio"], "libera": r["quota_libera"]["uguali_o_meglio"], "colonna": r["posizione"]["uguali_o_meglio"], "riconosciuta": bool(r["riconosciuta"])}
    ris["A7"][nome] = d
    print(" ", nome, json.dumps(d, ensure_ascii=False)[:900])
(RADICE / "esiti" / f"ADDENDUM_DOPO2_K{K}.json").write_text(json.dumps(ris, indent=1, ensure_ascii=False))
