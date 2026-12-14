"""Conti aggiunti DOPO il secondo giro di revisione (3 dicembre 2026, sera): rifanno con codice mio i numeri nuovi dei 2 revisori.
Tutti fuori protocollo. Uso: cd prog && SAR_K=3360 python -B addendum_dopo6.py  ->  esiti/ADDENDUM_DOPO6_K3360.json"""
import json
from comune import *
from scipy import stats, ndimage
import analisi as an, sagome as sg

K, W1, Z = an.K, an.W1, sg.Z
A = sg.SAGOME["A"]
ris = {}
vera = an.carica_mappa("manu_reale_intera")
n = sg.normalizza(vera)
L1 = an.carica_L("manu")


def posizione(m, liv=A, vicine=False):
    a0 = sg.sagoma(m, liv)
    v = [sg.sagoma(m, liv, dp, 0.0) for dp in sg._dp_validi(m, liv) if (abs(dp) >= sg.ESCLUSO_P or (vicine and dp != 0))]
    return [int(sum(x >= a0 for x in v)), len(v)]


def q(m, liv=A):
    r = sg.quota(m, liv)
    return [r["uguali_o_meglio"], r["su"]]


def locale(m, liv=A, zmin=3.0, zmax=20.0):
    a0 = sg.sagoma(m, liv)
    v = [x for x in (sg.sagoma(m, liv, 0, dz) for dz in sg.DZ if zmin <= abs(dz) <= zmax) if x is not None]
    return [int(sum(x >= a0 for x in v)), len(v)]


# B0. dove cade P148
px = pixel_linea(np.array([0., 147.685, 148.]))
ris["B0_linea"] = {"lunghezza_m": LUNGHEZZA, "P148_oltre_GCF6_m": round(148 - LUNGHEZZA, 3), "pixel_P148": px[2].round(2).tolist(), "pixel_GCF6": px[1].round(2).tolist()}

# B1. posizione lungo la linea, comprese le partenze vicine
val = {131 + dp: sg.sagoma(n, A, dp, 0.0) for dp in sg._dp_validi(n, A)}
a0 = val[131]
ris["B1_posizione"] = {"P131": round(a0, 4), "vicine_che_fanno_meglio": {f"P{p}": round(v, 4) for p, v in val.items() if 0 < abs(p - 131) < 7 and v >= a0},
                       "massimo": [f"P{max(val, key=val.get)}", round(max(val.values()), 4)], "partenze_valide": [min(val), max(val)],
                       "fuori_dalle_vicine": posizione(n), "con_le_vicine": posizione(n, vicine=True)}

# B2. scala fine contro la sua figura, con e senza scarto in quota
m7 = an.fig07(); n7, nz = m7.shape
Zf = Z[:nz]; v8 = Zf >= 8.0
def rho_scala(g, off=0.0):
    tt = np.stack([np.interp(Zf * g + off, Z, vera[i]) for i in range(n7)])
    return float(stats.spearmanr(tt[:, v8].ravel(), m7[:, v8].ravel()).statistic)
gs = np.round(np.arange(0.95, 1.0501, 0.002), 3)
ris["B2_scala"] = {}
for off in (-1.0, -0.5, 0.0, 0.5, 1.0):
    r = np.array([rho_scala(g, off) for g in gs])
    ok = gs[r >= r.max() - 0.005]
    ris["B2_scala"][f"scarto {off:+.1f} m"] = {"fattore_migliore": float(gs[r.argmax()]), "rho": round(float(r.max()), 5),
                                               "fattori_entro_0,005_dal_massimo": [float(ok.min()), float(ok.max())]}
ris["B2_scala"]["nota"] = "la nostra mappa è letta alla quota g*z + scarto e messa alla quota z della sua figura: g = 0,99 vuol dire le nostre quote = 0,99 volte le sue"

# B3. banco centrale con F3: quali livelli reggono il passaggio
f3 = sg.normalizza(an.carica_mappa("manu_reale_intera", "nominale", "F3"))
ris["B3_F3_centrale"] = {"tutti": q(f3), "solo_livello_1": q(f3, [A[0]]), "solo_livello_2": q(f3, [A[1]]), "solo_livello_3": q(f3, [A[2]]), "livelli_2_e_3": q(f3, A[1:])}

# B4. banco a meno 19.750 Hz con F3
t3 = an.carica_mappa("manu_reale_seconda", "nominale", "F3"); s3 = sg.normalizza(t3)
res, beta = an.residuo(t3, L1)
p3 = sg.normalizza(an.carica_mappa("manu_reale_prima", "nominale", "F3"))
ris["B4_F3_meno19750"] = {"tutti": q(s3), "solo_livello_1": q(s3, [A[0]]), "solo_livello_2": q(s3, [A[1]]), "solo_livello_3": q(s3, [A[2]]),
                          "posizione": posizione(s3), "posizione_con_le_vicine": posizione(s3, vicine=True),
                          "residuo_quota": q(res), "residuo_posizione": posizione(res), "beta": round(beta, 3),
                          "locale_3_20m": locale(s3), "locale_3_20m_primaria_F1_centrale": locale(n), "locale_3_20m_F3_piu19750": locale(p3),
                          "locale_3_20m_F3_centrale": locale(f3)}
val3 = {131 + dp: sg.sagoma(s3, A, dp, 0.0) for dp in sg._dp_validi(s3, A)}
ris["B4_F3_meno19750"]["massimo_lungo_la_linea"] = [f"P{max(val3, key=val3.get)}", round(max(val3.values()), 4), "P131", round(val3[131], 4)]

# B5. la replica ritagliata come la sua figura (148 posizioni, 100 m), ranghi ricalcolati
tp = np.pad(vera[:n7, :nz], ((0, 0), (0, len(Z) - nz)))
r5 = sg.tutte(tp, A, normalizzata=True, zlim=100.)
m7p = np.pad(m7, ((0, 0), (0, len(Z) - nz)))
r7 = sg.tutte(m7p, A, normalizzata=True, zlim=100.)
ris["B5_ritagliata"] = {k: {"replica": [r5[k]["uguali_o_meglio"], r5[k]["su"]], "sua_figura": [r7[k]["uguali_o_meglio"], r7[k]["su"]]} for k in ("posizione", "quota", "quota_libera", "due_d")}

# B6. difetto per costruzione: una fascia verticale senza struttura in quota
prof = n[:, Z <= 35].mean(axis=1)
fascia = np.repeat(prof[:, None], n.shape[1], axis=1)
tolta = n - prof[:, None]
ris["B6_fascia_verticale"] = {"sola_fascia": {"posizione": posizione(fascia), "quota": q(fascia)}, "mappa_meno_la_fascia": {"posizione": posizione(tolta), "quota": q(tolta)},
                              "mappa": {"posizione": posizione(n), "quota": q(n)}}

# B7. luminosità di lato tolti i profili per posizione e per quota (ranghi globali da 8 m in giù)
vz = Z >= 8.0
def due_vie(x):
    r = stats.rankdata(x).reshape(x.shape)
    return r - r.mean(0, keepdims=True) - r.mean(1, keepdims=True) + r.mean()
def rho2(t, l):
    return float(np.corrcoef(due_vie(t[:, vz]).ravel(), due_vie(l[:, vz]).ravel())[0, 1])
nul = np.array([rho2(vera, np.roll(L1, s, axis=0)) for s in range(8, vera.shape[0] - 8 + 1)])
kap = {float(k): round(rho2(vera, an.carica_L("manu", None, 0, k)), 4) for k in an.KAPPA}
ris["B7_L_tolti_i_profili"] = {"rho": round(rho2(vera, L1), 5), "scorrimenti_uguali_o_meglio": [int((nul >= rho2(vera, L1)).sum()), len(nul)], "massimo_scorrimenti": round(float(nul.max()), 4),
                               "kappa_del_massimo": max(kap, key=kap.get), "per_kappa": kap, "L_a_200_colonne": round(rho2(vera, an.carica_L("manu", None, -200, 1.0)), 5),
                               "L_a_400_colonne": round(rho2(vera, an.carica_L("manu", None, -400, 1.0)), 5)}

# B8. previsione 3: media sulle sole celle delle macchie invece che sui rettangoli
prev = json.loads((RADICE / "esiti" / f"PREVISIONE_L_K{K}.json").read_text())
nl = sg.normalizza(L1)
lab, nlab = ndimage.label((nl >= 0.95) & (Z[None, :] <= 100))
mac = []
for m in prev["linee"]["manu"]["macchie_5pct"][:4]:
    zz = (Z >= m["z_da"] - 1e-9) & (Z <= m["z_a"] + 1e-9)
    trovata = None
    for i in range(1, nlab + 1):
        c = lab == i
        if c.sum() == m["celle"]:
            pp, qq = np.nonzero(c)
            if pp.min() == m["P_da"] and pp.max() == m["P_a"]:
                trovata = c
    mac.append({"macchia": f"P{m['P_da']}-{m['P_a']} z {m['z_da']:.1f}-{m['z_a']:.1f}", "celle": m["celle"], "rettangolo": round(float(n[m["P_da"]:m["P_a"] + 1][:, zz].mean()), 3),
                "sole_celle": None if trovata is None else round(float(n[trovata].mean()), 3)})
ris["B8_macchie"] = mac

# B9. correlazione fra la nostra mappa e la sua figura tenendo ferma la luminosità di lato
x, y, l = vera[:n7, :nz][:, v8].ravel(), m7[:, v8].ravel(), L1[:n7, :nz][:, v8].ravel()
rxy, rxl, ryl = (float(stats.spearmanr(a, b).statistic) for a, b in ((x, y), (x, l), (y, l)))
ris["B9_parziale"] = {"mappa_figura": round(rxy, 4), "mappa_L": round(rxl, 4), "figura_L": round(ryl, 4), "parziale": round((rxy - rxl * ryl) / np.sqrt((1 - rxl ** 2) * (1 - ryl ** 2)), 4)}

# B10. la sua figura contro le nostre mappe dei 3 banchi, con gli scorrimenti
ris["B10_figura_contro_banchi"] = {}
for lav in ("manu_reale_intera", "manu_reale_prima", "manu_reale_seconda"):
    t = an.carica_mappa(lav)[:n7, :nz]
    r0 = sg.spearman(t, m7)
    nu = np.array([sg.spearman(t, np.roll(m7, s, axis=0)) for s in range(8, n7 - 8 + 1)])
    ris["B10_figura_contro_banchi"][lav] = {"rho": round(r0, 4), "uguali_o_meglio": [int((nu >= r0).sum()), len(nu)], "massimo": round(float(nu.max()), 4),
                                            "deviazioni": round(float((r0 - nu.mean()) / nu.std()), 2)}

# B11. profilo in quota sopra P137-143, a fasce di 5 m fino a 50 m
ris["B11_profilo_P137_143"] = {"fasce_m": [f"{z}-{z+5}" for z in range(0, 50, 5)],
                               "mappa": [round(float(n[137:144][:, (Z >= z) & (Z < z + 5)].mean()), 3) for z in range(0, 50, 5)],
                               "luminosita": [round(float(nl[137:144][:, (Z >= z) & (Z < z + 5)].mean()), 3) for z in range(0, 50, 5)]}

# B12. dove scatta lungo la linea (dal conto A11): in quante mappe e in quanti tratti
d5 = json.loads((an.ESITI / f"ADDENDUM_DOPO5_K{K}.json").read_text())
def tratti(pos):
    pos = sorted(pos); out = []
    for p in pos:
        if out and p == out[-1][1] + 1:
            out[-1][1] = p
        else:
            out.append([p, p])
    return out
a11 = d5.get("A11", {})
ris["B12_A11"] = {}
for k, vv in a11.items():
    pos = vv["P_iniziali_dove_scatta"]
    ris["B12_A11"][k] = {"partenze": len(pos), "tratti": tratti(pos), "partenze_con_0": len(vv["P_con_0"])}
ris["B12_A11"]["mappe_in_cui_scatta"] = [sum(1 for vv in ris["B12_A11"].values() if vv["partenze"] > 0), len(ris["B12_A11"])]

(an.ESITI / f"ADDENDUM_DOPO6_K{K}.json").write_text(json.dumps(ris, ensure_ascii=False, indent=1) + "\n")
for k, vv in ris.items():
    print(k, json.dumps(vv, ensure_ascii=False)[:1100])
