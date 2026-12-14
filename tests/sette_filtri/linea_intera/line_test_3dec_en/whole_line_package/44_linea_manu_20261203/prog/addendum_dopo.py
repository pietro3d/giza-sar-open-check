"""Controlli aggiunti DOPO aver visto i risultati (3 dicembre 2026, dopo le 19:05 UTC). Non stanno nel protocollo sigillato e non decidono niente.
Uso: SAR_K=3360 addendum_dopo.py   ->  esiti/ADDENDUM_DOPO_K{K}.json"""
import json, sys
from comune import *
import analisi as an, sagome as sg
from scipy import stats

K, W1 = an.K, an.W1
ris = {"nota": "calcolato dopo aver visto i risultati, non nel protocollo sigillato"}
st = json.loads((RADICE / "esiti" / f"STATISTICHE_K{K}.json").read_text())

# A1. quante varianti di sensibilita' riconoscono la sagoma A (escluse le mappe vuote: solo range con soglia b/a)
tot = vuote = ric = 0; quali = []
for k, v in st["sensibilita"].items():
    p = k.split("|")
    if len(p) != 4:
        continue
    if p[1] == "r" and p[3] == "ba10":
        vuote += 1; continue
    tot += 1
    if v["A"]["riconosciuta"]:
        ric += 1; quali.append({"variante": k, "quota": v["A"]["quota"]["uguali_o_meglio"], "libera": v["A"]["quota_libera"]["uguali_o_meglio"]})
ris["A1_varianti"] = {"non_vuote": tot, "vuote_per_costruzione": vuote, "riconoscono_A": ric, "quali": quali}
print("A1", ris["A1_varianti"])

Z = sg.Z; v8 = Z >= 8.0
def togli_colonna(t):
    """Toglie a ogni posizione la sua mediana lungo la quota (resta solo la struttura in quota dentro ogni colonna)."""
    return t - np.median(t[:, v8[:t.shape[1]]], axis=1, keepdims=True)
def rho(a, b):
    n = min(a.shape[1], b.shape[1]); m = min(a.shape[0], b.shape[0]); vv = Z[:n] >= 8.0
    return float(stats.spearmanr(a[:m, :n][:, vv].ravel(), b[:m, :n][:, vv].ravel()).statistic)
def scorri(a, b, minimo=8):
    m = min(a.shape[0], b.shape[0]); a, b = a[:m], b[:m]
    r0 = rho(a, b); nul = [rho(a, np.roll(b, s, axis=0)) for s in range(minimo, m - minimo + 1)]
    return {"rho": r0, "uguali_o_meglio": int(sum(x >= r0 for x in nul)), "su": len(nul), "nullo_max": float(max(nul))}

# A2. correlazione con L togliendo a ogni posizione la sua mediana (solo struttura in quota)
ris["A2_senza_colonna"] = {}
for lavoro, linea in (("manu_reale_intera", "manu"), ("c1_reale_intera", "c1"), ("c2_reale_intera", "c2")):
    t = an.carica_mappa(lavoro); d = {}
    for kappa in (0.5, 0.8, 0.9, 1.0, 1.1, 1.2, 1.5, 2.0):
        l = an.carica_L(linea, W1, 0, kappa)
        d[str(kappa)] = rho(togli_colonna(t), togli_colonna(l))
    l = an.carica_L(linea, W1, 0, 1.0)
    d["a_kappa_1"] = scorri(togli_colonna(t), togli_colonna(l))
    d["a_kappa_1_200_colonne"] = rho(togli_colonna(t), togli_colonna(an.carica_L(linea, W1, -200, 1.0)))
    ris["A2_senza_colonna"][linea] = d
    print("A2", linea, {k: (round(x, 3) if isinstance(x, float) else x) for k, x in d.items()})
if K == 3360:
    m7 = an.fig07(); t = an.carica_mappa("manu_reale_intera")
    ris["A2_senza_colonna"]["nostra_contro_sua"] = scorri(togli_colonna(t[:, :m7.shape[1]]), togli_colonna(m7))
    ris["A2_senza_colonna"]["sua_contro_L"] = {str(k): rho(togli_colonna(m7), togli_colonna(an.carica_L("manu", W1, 0, k)[:, :m7.shape[1]])) for k in (0.8, 0.9, 1.0, 1.1, 1.2, 1.5)}
    print("A2 nostra contro sua, senza colonna:", ris["A2_senza_colonna"]["nostra_contro_sua"]); print("A2 sua contro L senza colonna:", ris["A2_senza_colonna"]["sua_contro_L"])
    # solo il tratto del pozzo P125-147
    a, b = t[125:148, :m7.shape[1]], m7[125:148]
    ris["A2_senza_colonna"]["nostra_contro_sua_P125_147"] = rho(a, b)
    ris["A2_senza_colonna"]["nostra_contro_sua_P125_147_senza_colonna"] = rho(togli_colonna(a), togli_colonna(b))
    print("A2 tratto P125-147: rho", ris["A2_senza_colonna"]["nostra_contro_sua_P125_147"], "senza colonna", ris["A2_senza_colonna"]["nostra_contro_sua_P125_147_senza_colonna"])
    # parziale: nostra contro sua tenendo fissa L (ranghi)
    l = an.carica_L("manu", W1, 0, 1.0)[:m7.shape[0], :m7.shape[1]]; vv = Z[:m7.shape[1]] >= 8.0
    x, y, z = (stats.rankdata(q[:, vv].ravel()) for q in (t[:m7.shape[0], :m7.shape[1]], m7, l))
    rxy, rxz, ryz = (np.corrcoef(p, q)[0, 1] for p, q in ((x, y), (x, z), (y, z)))
    ris["A5_parziale"] = {"rho_nostra_sua": float(rxy), "rho_nostra_L": float(rxz), "rho_sua_L": float(ryz), "parziale_nostra_sua_dato_L": float((rxy - rxz * ryz) / np.sqrt((1 - rxz**2) * (1 - ryz**2)))}
    print("A5", ris["A5_parziale"])

# A3. la variante F3 (l'unica che riconosce la sagoma A a K=3360): la stessa statistica sui controlli
ris["A3_F3"] = {}
for lavoro, ordine in (("manu_reale_intera", "nominale"), ("manu_reale_intera", "mescolato"), ("manu_rumore_intera", "nominale"), ("manu_reale_prima", "nominale"), ("manu_reale_seconda", "nominale"),
                       ("c1_reale_intera", "nominale"), ("c2_reale_intera", "nominale")):
    try:
        t = an.carica_mappa(lavoro, ordine, "F3", "ar", W1)
    except FileNotFoundError:
        continue
    d = {}
    for s in "ABC":
        r = sg.tutte(t, sg.SAGOME[s])
        d[s] = {"quota": r["quota"]["uguali_o_meglio"], "libera": r["quota_libera"]["uguali_o_meglio"], "colonna": r["posizione"]["uguali_o_meglio"], "riconosciuta": bool(r["riconosciuta"])}
    ris["A3_F3"][f"{lavoro}|{ordine}"] = d
    print("A3 F3", lavoro, ordine, d)

# A4. valore della mappa normalizzata e di L normalizzata in ognuno dei 3 riquadri della sagoma A
t = sg.normalizza(an.carica_mappa("manu_reale_intera")); l = sg.normalizza(an.carica_L("manu", W1, 0, 1.0))
ris["A4_livelli"] = {}
for i, liv in enumerate(sg.SAGOME["A"], 1):
    (p0, p1), (z0, z1) = liv
    zz = (Z >= z0) & (Z <= z1)
    ris["A4_livelli"][f"livello_{i}"] = {"P": [int(p0), int(p1)], "z": [float(z0), float(z1)], "mappa": float(t[p0:p1 + 1][:, zz].mean()), "L": float(l[p0:p1 + 1][:, zz].mean())}
    print("A4 livello", i, ris["A4_livelli"][f"livello_{i}"])
(RADICE / "esiti" / f"ADDENDUM_DOPO_K{K}.json").write_text(json.dumps(ris, indent=1, ensure_ascii=False))
