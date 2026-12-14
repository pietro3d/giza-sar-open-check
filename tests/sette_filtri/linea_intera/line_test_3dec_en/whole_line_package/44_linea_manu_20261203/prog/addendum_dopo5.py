"""Quinto gruppo di controlli aggiunti DOPO aver visto i risultati (3 dicembre 2026, dopo le 19:45 UTC). Li ha chiesti il revisore avversario
e sono rifatti qui con il codice della prova. Non stanno nel protocollo e non decidono niente.
A9  quanto si ripete la mappa fra i 3 banchi (fette di spettro disgiunte) e quanta parte passa dalla luminosità di lato (Spearman parziale)
A10 la sua figura 07 contro le mappe dei 2 banchi laterali e contro le altre disposizioni dei fianchi
A11 dove scatta la statistica della quota spostando la sagoma A lungo la linea (tasso sulla tessitura vera)
A12 i gruppi che passano (banco a meno 19.750 Hz, C2): valori per livello e residuo tolta la luminosità di lato
A13 convenzione delle celle: centro dentro l'intervallo (codice sigillato) o cella che tocca l'intervallo
A14 distribuzione degli scorrimenti lungo la linea (media, deviazione, distanza del valore vero)
A15 sagoma B sulle varianti della linea vera
Uso: SAR_K=3360 addendum_dopo5.py  ->  esiti/ADDENDUM_DOPO5_K{K}.json"""
import json, itertools
from comune import *
import analisi as an, sagome as sg
from scipy import stats

K, W1, Z = an.K, an.W1, sg.Z
A = sg.SAGOME["A"]
ris = {"nota": "calcolato dopo aver visto i risultati, non nel protocollo sigillato"}
v8 = Z >= 8.0


def ranghi(x, nz=None):
    return stats.rankdata(x[:, v8[:x.shape[1]]].ravel())


def parziale(a, b, c):
    ra, rb, rc = ranghi(a), ranghi(b), ranghi(c)
    rab, rac, rbc = np.corrcoef(ra, rb)[0, 1], np.corrcoef(ra, rc)[0, 1], np.corrcoef(rb, rc)[0, 1]
    return float((rab - rac * rbc) / np.sqrt((1 - rac ** 2) * (1 - rbc ** 2)))


def livelli(n, liv=A):
    return [round(float(n[p0:p1 + 1][:, (Z >= z0 - 1e-9) & (Z <= z1 + 1e-9)].mean()), 3) for (p0, p1), (z0, z1) in liv]


# ---- A9
M = {"0": an.carica_mappa("manu_reale_intera"), "+19750": an.carica_mappa("manu_reale_prima"), "-19750": an.carica_mappa("manu_reale_seconda"),
     "rumore": an.carica_mappa("manu_rumore_intera"), "mescolato": an.carica_mappa("manu_reale_intera", "mescolato")}
L1 = an.carica_L("manu")
ris["A9"] = {}
print("A9. mappe dei banchi fra loro (F1, 2 componenti, W primaria, filtri aperti), celle da 8 m")
for a, b in itertools.combinations(M, 2):
    d = {"rho": round(sg.spearman(M[a], M[b]), 3), "parziale_tenendo_ferma_L": round(parziale(M[a], M[b], L1), 3)}
    if a in ("0", "+19750", "-19750") and b in ("0", "+19750", "-19750"):
        s = sg.spearman_scorrimenti(M[a], M[b]); d.update({"scorrimenti_uguali_o_meglio": s["uguali_o_meglio"], "su": s["su"], "nullo_max": round(s["nullo_max"], 3)})
    ris["A9"][f"{a}|{b}"] = d; print("  ", a, b, d)
for f in ("F1m", "F2", "F3", "F0"):
    ris["A9"][f"F1|{f}"] = round(sg.spearman(M["0"], an.carica_mappa("manu_reale_intera", "nominale", f)), 3)
print("   F1 contro le altre disposizioni:", {k: v for k, v in ris["A9"].items() if k.startswith("F1|")})

# ---- A10
m7 = an.fig07(); n7, nz = m7.shape
ris["A10"] = {}
for nome, (lav, o, f, c) in {"banco +19750": ("manu_reale_prima", "nominale", "F1", "ar"), "banco -19750": ("manu_reale_seconda", "nominale", "F1", "ar"),
                             "rumore": ("manu_rumore_intera", "nominale", "F1", "ar"), "C1": ("c1_reale_intera", "nominale", "F1", "ar"),
                             "C2": ("c2_reale_intera", "nominale", "F1", "ar"), "F1m": ("manu_reale_intera", "nominale", "F1m", "ar"),
                             "F2": ("manu_reale_intera", "nominale", "F2", "ar"), "F0": ("manu_reale_intera", "nominale", "F0", "ar"),
                             "F1": ("manu_reale_intera", "nominale", "F1", "ar"), "F3": ("manu_reale_intera", "nominale", "F3", "ar"),
                             "mescolato": ("manu_reale_intera", "mescolato", "F1", "ar")}.items():
    ris["A10"][nome] = round(sg.spearman(an.carica_mappa(lav, o, f, c)[:n7, :nz], m7), 3)
print("A10. sua figura contro:", ris["A10"])

# ---- A11
ris["A11"] = {}
print("A11. sagoma A spostata lungo la linea: posizioni in cui la quota scatta (meno del 2,5%)")
for nome, (lav, f) in {"linea vera F1": ("manu_reale_intera", "F1"), "linea vera F3": ("manu_reale_intera", "F3"), "banco +19750 F1": ("manu_reale_prima", "F1"),
                       "banco +19750 F3": ("manu_reale_prima", "F3"), "banco -19750 F1": ("manu_reale_seconda", "F1"), "banco -19750 F3": ("manu_reale_seconda", "F3"),
                       "C1 F1": ("c1_reale_intera", "F1"), "C2 F1": ("c2_reale_intera", "F1"), "C2 F3": ("c2_reale_intera", "F3"), "rumore F1": ("manu_rumore_intera", "F1")}.items():
    n = sg.normalizza(an.carica_mappa(lav, "nominale", f))
    conti = []
    for dp in sg._dp_validi(n, A):
        a0 = sg.sagoma(n, A, dp, 0.0)
        nulli = [x for x in (sg.sagoma(n, A, dp, dz) for dz in sg.DZ if abs(dz) >= sg.ESCLUSO_Z) if x is not None]
        conti.append((131 + dp, int(sum(x >= a0 for x in nulli)), len(nulli)))
    scatta = [p for p, k, su in conti if k / su < sg.SOGLIA]
    zero = [p for p, k, su in conti if k == 0]
    ris["A11"][nome] = {"posizioni": len(conti), "scatta": len(scatta), "P_iniziali_dove_scatta": scatta, "P_con_0": zero}
    print(f"   {nome}: {len(scatta)} su {len(conti)} | P iniziale del livello 3: {scatta} | con 0: {zero}")

# ---- A12
ris["A12"] = {}
Lb = np.load(an.ESITI / f"L_per_banco_K{K}.npz")
print("A12. gruppi che passano: quota, livelli, residuo tolta L")
casi = [("manu_reale_seconda", v) for v in ("F3|ar|1990", "F3|ar|2500", "F3|ar|3360", "F3|r|1990", "F2|ar|3360", "F0|ar|2500", "F1|ar|1990", "F1m|ar|1990")] + \
       [("manu_reale_intera", v) for v in ("F3|ar|1990", "F1|ar|1990")] + \
       [("c2_reale_intera", v) for v in ("F1m|ar|2500", "F1m|ar|3360", "F1m|r|2500", "F1m|r|3360", "F2|ar|3360", "F2|r|3360", "F0|ar|3360", "F0|r|2500", "F0|r|3360", "F1|ar|1990")]
for lav, var in casi:
    f, c, w = var.split("|"); w = int(w)
    t = an.carica_mappa(lav, "nominale", f, c, w)
    linea = lav.split("_")[0]
    l = an.carica_L(linea, w)
    res, beta = an.residuo(t, l)
    n = sg.normalizza(t)
    d = {"quota": sg.quota(n, A)["uguali_o_meglio"], "libera": sg.quota_libera(n, A)["uguali_o_meglio"], "livelli": livelli(n),
         "residuo_quota": sg.quota(res, A)["uguali_o_meglio"], "beta": round(beta, 3), "sola_L_quota": sg.quota(sg.normalizza(l), A)["uguali_o_meglio"]}
    if lav == "manu_reale_seconda" and w == W1:
        lf = Lb["seconda|manu|1.0"].astype(float)
        rf, bf = an.residuo(t, lf)
        d.update({"residuo_quota_L_della_fetta": sg.quota(rf, A)["uguali_o_meglio"], "sola_L_della_fetta_quota": sg.quota(sg.normalizza(lf), A)["uguali_o_meglio"]})
    ris["A12"][f"{lav}|{var}"] = d; print("  ", lav, var, d)

# ---- A13
ris["A13"] = {}
Al = [(p, (z0 - 0.2499, z1 + 0.2499)) for p, (z0, z1) in A]      # celle da 0,5 m che toccano l'intervallo
print("A13. convenzione delle celle (centro dentro / cella che tocca)")
for nome, (lav, f) in {"linea vera F1": ("manu_reale_intera", "F1"), "linea vera F3": ("manu_reale_intera", "F3"), "banco -19750 F3": ("manu_reale_seconda", "F3"),
                       "banco -19750 F1": ("manu_reale_seconda", "F1"), "C2 F1": ("c2_reale_intera", "F1"), "C1 F1": ("c1_reale_intera", "F1")}.items():
    n = sg.normalizza(an.carica_mappa(lav, "nominale", f))
    ris["A13"][nome] = {"centro_dentro": [sg.quota(n, A)["uguali_o_meglio"], sg.quota_libera(n, A)["uguali_o_meglio"]],
                        "cella_che_tocca": [sg.quota(n, Al)["uguali_o_meglio"], sg.quota_libera(n, Al)["uguali_o_meglio"]], "su": sg.quota(n, Al)["su"]}
    print("  ", nome, ris["A13"][nome])

# ---- A14
ris["A14"] = {}
print("A14. scorrimenti lungo la linea: media, deviazione, distanza del valore vero in deviazioni")
for nome, (lav, linea) in {"linea vera": ("manu_reale_intera", "manu"), "C1": ("c1_reale_intera", "c1"), "C2": ("c2_reale_intera", "c2")}.items():
    t, l = an.carica_mappa(lav), an.carica_L(linea)
    r0 = sg.spearman(t, l)
    nul = np.array([sg.spearman(t, np.roll(l, s, axis=0)) for s in range(8, t.shape[0] - 8 + 1)])
    a = nul - nul.mean()
    ris["A14"][nome] = {"rho": round(r0, 4), "n": len(nul), "media": round(float(nul.mean()), 4), "deviazione": round(float(nul.std()), 4), "max": round(float(nul.max()), 4),
                        "distanza_in_deviazioni": round(float((r0 - nul.mean()) / nul.std()), 1),
                        "autocorrelazione_scorrimenti_vicini": [round(float(np.corrcoef(a[:-k], a[k:])[0, 1]), 2) for k in (1, 2, 3, 5, 8, 12)]}
    print("  ", nome, ris["A14"][nome])
m0 = M["0"][:n7, :nz]
r0 = sg.spearman(m0, m7); nul = np.array([sg.spearman(np.roll(m0, s, axis=0), m7) for s in range(8, n7 - 8 + 1)])
ris["A14"]["nostra contro sua figura"] = {"rho": round(r0, 4), "n": len(nul), "media": round(float(nul.mean()), 4), "deviazione": round(float(nul.std()), 4),
                                           "max": round(float(nul.max()), 4), "distanza_in_deviazioni": round(float((r0 - nul.mean()) / nul.std()), 1)}
print("   nostra contro sua figura", ris["A14"]["nostra contro sua figura"])

# ---- A15
ris["A15"] = {}
B = sg.SAGOME["B"]
for f, c, w, filtro in itertools.product(an.FIANCHI, an.COMP, an.WS, ("aperta", "ba10")):
    try:
        t = an.carica_mappa("manu_reale_intera", "nominale", f, c, w, filtro)
    except (FileNotFoundError, KeyError):
        continue
    if not np.any(t):
        continue
    n = sg.normalizza(t)
    q, ql = sg.quota(n, B), sg.quota_libera(n, B)
    if q["uguali_o_meglio"] / q["su"] < sg.SOGLIA or ql["uguali_o_meglio"] / ql["su"] < sg.SOGLIA:
        ris["A15"][f"{f}|{c}|{w}|{filtro}"] = [q["uguali_o_meglio"], ql["uguali_o_meglio"], q["su"]]
print("A15. sagoma B, varianti della linea vera che la riconoscono:", ris["A15"])
(an.ESITI / f"ADDENDUM_DOPO5_K{K}.json").write_text(json.dumps(ris, ensure_ascii=False, indent=1) + "\n")
print("scritto", an.ESITI / f"ADDENDUM_DOPO5_K{K}.json")
