"""Conti aggiunti DOPO l'addendum 3 e dopo il quarto giro di revisione (non sigillati). Rifanno col codice della prova i conti dei 2 revisori.
(a) J contato sulle sole 8 varianti con F3, in ogni partenza, per le 9 serie.
(b) Vicino a P131 (P125-133) con quali fianchi passano le varianti, linea vera e C1 nel banco a meno 19.750 Hz.
(c) Finestra centrata sulla posizione fissata prima, P126-136 (5 partenze per parte): partenze con J almeno 1 e almeno 6 su controlli e rumore.
(d) Stesse partenze abbinate nei 2 banchi disponibili su controlli e rumore: J almeno 1 (e almeno 6) in almeno 1 banco.
(e) F1, sola componente in range, finestra 1.990 alla partenza P131: quota e livelli su C1 e sulla linea vera, banco a meno 19.750 Hz.
(f) Dopo aver tolto la luminosità di lato: quota e livelli a P131 sulla linea vera e a P32, P33 su C1 (F3, 2 componenti, 1.990).
(g) Banco a più 19.750 Hz sulla linea vera: dove passano le 9 varianti F1 o F1m.
(h) C1 a P130: quota delle 5 varianti che passano.
(i) La finestra attorno a P131 con larghezze da 1 a 10 partenze per parte, sui 4 controlli sui dati veri.
(j) Come (f), con il residuo rimesso in ranghi per quota prima di leggere i livelli.
(k) Le stesse 2 letture per le 6 varianti F3 che passano a P131 sulla linea vera.
(l) A P131, la quota delle 8 varianti con F3 sui 2 controlli e sul rumore nel banco a meno 19.750 Hz.
(m) Ogni passaggio del criterio congiunto con F3 su controlli e rumore, prima e dopo aver tolto la luminosità di lato.
(n) F1 e F1m col solo range a finestra 1.990 su C1 nel banco a meno 19.750 Hz, dove passano.
(o) Per le 9 serie, quanti passaggi del criterio congiunto con F3 tengono (quota e 3 livelli) dopo aver tolto la luminosità di lato, sul residuo e sul residuo in ranghi.
(p) Lo stesso conto con la luminosità di lato della sola fetta del banco al posto di quella a banda intera.
Uso: SAR_K=3360 addendum_dopo12.py -> esiti/ADDENDUM_DOPO12_K{K}.json"""
import json
from comune import *
import analisi as an, sagome as sg
import addendum_fetta as af

D = json.loads((an.ESITI / f"ADDENDUM_DOPO9_K{an.K}.json").read_text(encoding="utf-8"))
SERIE = {**af.VECCHI, **af.NUOVI}
A = af.A
serie = [k for k in D if k != "controlli_e_rumore"]
ctrl_rum = [s for s in serie if not s.startswith("manu_reale")]
veri = [s for s in ctrl_rum if "rumore" not in s]
out = {}

# (a)
out["J_solo_F3"] = {}
for s in serie:
    j = {}
    for k, x in D[s]["varianti"].items():
        if k.startswith("F3|"):
            for p in x["congiunte"]:
                j[p] = j.get(p, 0) + 1
    m = max(j.values()) if j else 0
    out["J_solo_F3"][s] = {"massimo": m, "dove_il_massimo": sorted(p for p, v in j.items() if v == m), "partenze_con_almeno_6": sorted(p for p, v in j.items() if v >= 6),
                           "partenze_con_almeno_1": sorted(j), "nella_zona_P109_136": sorted(p for p in j if 109 <= p <= 136)}
    print("(a)", f"{s:22s}", "max", m, "a", out["J_solo_F3"][s]["dove_il_massimo"], "| almeno 6:", out["J_solo_F3"][s]["partenze_con_almeno_6"], "| almeno 1:", sorted(j))
out["J_solo_F3"]["massimo_su_controlli_e_rumore"] = max(out["J_solo_F3"][s]["massimo"] for s in ctrl_rum)


# (b)
def famiglie(lav, ps):
    fam = {}
    for k, x in D[lav]["varianti"].items():
        n = sum(1 for p in ps if p in x["congiunte"])
        if n:
            fam[k.split("|")[0]] = fam.get(k.split("|")[0], 0) + n
    return fam


out["famiglie_P125_133"] = {"manu_reale_seconda": famiglie("manu_reale_seconda", range(125, 134)), "c1_reale_seconda": famiglie("c1_reale_seconda", range(125, 134))}
print("(b)", out["famiglie_P125_133"])

# (c)
fin = range(126, 137)
def conta(ss, soglia):
    return sum(1 for s in ss for p in fin if D[s]["J_per_partenza"].get(str(p), 0) >= soglia)
out["finestra_P126_136"] = {"partenze_per_serie": len(fin), "controlli_e_rumore": {"serie": len(ctrl_rum), "J_almeno_1": conta(ctrl_rum, 1), "J_almeno_6": conta(ctrl_rum, 6), "su": len(ctrl_rum) * len(fin)},
                            "controlli_sui_dati_veri": {"serie": len(veri), "J_almeno_1": conta(veri, 1), "J_almeno_6": conta(veri, 6), "su": len(veri) * len(fin)},
                            "a_P131": sum(1 for s in ctrl_rum if D[s]["J_per_partenza"].get("131", 0) >= 1)}
print("(c)", out["finestra_P126_136"])

# (d)
coppie = {"C1": ("c1_reale_intera", "c1_reale_seconda"), "C2": ("c2_reale_intera", "c2_reale_seconda"), "rumore": ("manu_rumore_intera", "manu_rumore_seconda")}
def abbinate(nomi, soglia):
    n = 0
    for nome in nomi:
        a, b = coppie[nome]
        n += sum(1 for p in range(0, 137) if max(D[a]["J_per_partenza"].get(str(p), 0), D[b]["J_per_partenza"].get(str(p), 0)) >= soglia)
    return n
out["abbinate_nei_2_banchi"] = {"C1_C2_rumore": {"J_almeno_1": abbinate(coppie, 1), "J_almeno_6": abbinate(coppie, 6), "su": 3 * 137},
                                "C1_C2": {"J_almeno_1": abbinate(("C1", "C2"), 1), "J_almeno_6": abbinate(("C1", "C2"), 6), "su": 2 * 137}}
print("(d)", out["abbinate_nei_2_banchi"])


# (e) (f) (h)
def quota_e_livelli(n, dp):
    a0 = sg.sagoma(n, A, dp, 0.0)
    nulli = [x for x in (sg.sagoma(n, A, dp, dz) for dz in sg.DZ if abs(dz) >= sg.ESCLUSO_Z) if x is not None]
    liv = af.livelli(n, [((p0 + dp, p1 + dp), zz) for (p0, p1), zz in A])
    return {"quota": [int(sum(x >= a0 for x in nulli)), len(nulli)], "livelli": [round(float(x), 3) for x in liv]}


out["F1_r_1990_a_P131"] = {lav: quota_e_livelli(sg.normalizza(an.carica_mappa(lav, "nominale", "F1", "r", 1990)), 0) for lav in ("c1_reale_seconda", "manu_reale_seconda")}
print("(e)", out["F1_r_1990_a_P131"])
out["tolta_la_luminosita"] = {}
for lav, ps in (("manu_reale_seconda", (131,)), ("c1_reale_seconda", (32, 33))):
    t = an.carica_mappa(lav, "nominale", "F3", "ar", af.W1)
    res, beta = an.residuo(t, an.carica_L(SERIE[lav], af.W1))
    n = sg.normalizza(t)
    for p in ps:
        out["tolta_la_luminosita"][f"{lav} P{p}"] = {"prima": quota_e_livelli(n, p - 131), "dopo": quota_e_livelli(res, p - 131), "beta": round(beta, 4)}
        print("(f)", lav, f"P{p}", out["tolta_la_luminosita"][f"{lav} P{p}"])
# (g)
v = D["manu_reale_prima"]["varianti"]
out["piu_19750_F1_F1m"] = {k: x["congiunte"] for k, x in v.items() if k.startswith("F1") and x["congiunte"]}
out["piu_19750_F1_F1m_partenze"] = sorted({p for x in out["piu_19750_F1_F1m"].values() for p in x})
print("(g)", len(out["piu_19750_F1_F1m"]), "varianti, partenze", out["piu_19750_F1_F1m_partenze"])
# (h)
out["c1_reale_seconda_P130"] = {}
for k, x in D["c1_reale_seconda"]["varianti"].items():
    if 130 in x["congiunte"]:
        f, c, w = k.split("|")
        out["c1_reale_seconda_P130"][k] = quota_e_livelli(sg.normalizza(an.carica_mappa("c1_reale_seconda", "nominale", f, c, int(w))), -1)
        print("(h)", k, out["c1_reale_seconda_P130"][k])
# (i) la finestra attorno a P131 con altre larghezze (la larghezza di 5 per parte l'ha scelta un revisore dopo aver visto la tabella)
out["finestra_attorno_a_P131_altre_larghezze"] = {}
for h in range(1, 11):
    ps = [p for p in range(131 - h, 131 + h + 1) if 0 <= p <= 136]
    out["finestra_attorno_a_P131_altre_larghezze"][str(h)] = {
        "partenze": [ps[0], ps[-1]], "su": len(veri) * len(ps),
        "J_almeno_1": sum(1 for s_ in veri for p in ps if D[s_]["J_per_partenza"].get(str(p), 0) >= 1),
        "J_almeno_6": sum(1 for s_ in veri for p in ps if D[s_]["J_per_partenza"].get(str(p), 0) >= 6)}
    print("(i)", h, out["finestra_attorno_a_P131_altre_larghezze"][str(h)])
# (j) come (f), ma con il residuo rimesso in ranghi per quota prima di leggere i livelli (la soglia di 0,60 è definita sui ranghi)
out["tolta_la_luminosita_residuo_in_ranghi"] = {}
for lav, ps in (("manu_reale_seconda", (131,)), ("c1_reale_seconda", (32, 33))):
    t = an.carica_mappa(lav, "nominale", "F3", "ar", af.W1)
    res, beta = an.residuo(t, an.carica_L(SERIE[lav], af.W1))
    rn = sg.normalizza(res)
    for p in ps:
        out["tolta_la_luminosita_residuo_in_ranghi"][f"{lav} P{p}"] = quota_e_livelli(rn, p - 131)
        print("(j)", lav, f"P{p}", out["tolta_la_luminosita_residuo_in_ranghi"][f"{lav} P{p}"])
# (k) le stesse 2 letture per le 6 varianti F3 che passano a P131 sulla linea vera
out["tolta_la_luminosita_le_6_F3_a_P131"] = {}
for k, x in D["manu_reale_seconda"]["varianti"].items():
    if 131 in x["congiunte"]:
        f, c, w = k.split("|")
        t = an.carica_mappa("manu_reale_seconda", "nominale", f, c, int(w))
        res, beta = an.residuo(t, an.carica_L(SERIE["manu_reale_seconda"], int(w)))
        out["tolta_la_luminosita_le_6_F3_a_P131"][k] = {"residuo": quota_e_livelli(res, 0), "residuo_in_ranghi": quota_e_livelli(sg.normalizza(res), 0)}
        print("(k)", k, out["tolta_la_luminosita_le_6_F3_a_P131"][k])
# (l) a P131, le 8 varianti con F3 sui 2 controlli e sul rumore nel banco a meno 19.750 Hz: la quota migliore
out["F3_a_P131_sui_controlli"] = {}
for lav in ("c1_reale_seconda", "c2_reale_seconda", "manu_rumore_seconda"):
    q = {}
    for c in an.COMP:
        for w in an.WS:
            q[f"F3|{c}|{w}"] = quota_e_livelli(sg.normalizza(an.carica_mappa(lav, "nominale", "F3", c, w)), 0)
    m = min(x["quota"][0] for x in q.values())
    out["F3_a_P131_sui_controlli"][lav] = {"quota_migliore": m, "varianti": q}
    print("(l)", lav, "migliore", m, "su 230 |", {k: x["quota"][0] for k, x in q.items()})
# (m) fuori dalla linea vera: ogni coppia serie, variante F3, partenza in cui il criterio congiunto passa su controlli e rumore,
#     prima e dopo aver tolto la luminosità di lato (residuo e residuo in ranghi)
out["F3_congiunte_su_controlli_e_rumore_tolta_la_luminosita"] = {}
for s_ in ctrl_rum:
    for k, x in D[s_]["varianti"].items():
        if not k.startswith("F3|"):
            continue
        f, c, w = k.split("|")
        for pp in x["congiunte"]:
            t = an.carica_mappa(s_, "nominale", f, c, int(w))
            res, beta = an.residuo(t, an.carica_L(SERIE[s_], int(w)))
            r = {"prima": quota_e_livelli(sg.normalizza(t), pp - 131), "residuo": quota_e_livelli(res, pp - 131), "residuo_in_ranghi": quota_e_livelli(sg.normalizza(res), pp - 131)}
            r["tiene"] = bool(r["residuo_in_ranghi"]["quota"][0] / r["residuo_in_ranghi"]["quota"][1] < sg.SOGLIA and min(r["residuo_in_ranghi"]["livelli"]) >= af.LIVELLO_ALTO
                              and r["residuo"]["quota"][0] / r["residuo"]["quota"][1] < sg.SOGLIA and min(r["residuo"]["livelli"]) >= af.LIVELLO_ALTO)
            out["F3_congiunte_su_controlli_e_rumore_tolta_la_luminosita"][f"{s_} {k} P{pp}"] = r
            print("(m)", f"{s_} {k} P{pp}", "prima", r["prima"]["quota"][0], r["prima"]["livelli"], "| residuo", r["residuo"]["quota"][0], r["residuo"]["livelli"], "| ranghi", r["residuo_in_ranghi"]["quota"][0], r["residuo_in_ranghi"]["livelli"], "| tiene", r["tiene"])
# (n) F1 e F1m, sola componente in range, finestra 1.990 su C1 nel banco a meno 19.750 Hz: partenze in cui passa il criterio congiunto
out["c1_reale_seconda_F1_F1m_r_1990"] = {k: D["c1_reale_seconda"]["varianti"][k]["congiunte"] for k in ("F1|r|1990", "F1m|r|1990")}
print("(n)", out["c1_reale_seconda_F1_F1m_r_1990"])
# (o) lo stesso conto di (m) per tutte e 9 le serie: quanti passaggi del criterio congiunto con F3 tengono dopo aver tolto la luminosità di lato
out["F3_congiunte_tolta_la_luminosita_riassunto"] = {}
for s_ in serie:
    tot, tiene, dove, dove_tiene = 0, 0, set(), set()
    for k, x in D[s_]["varianti"].items():
        if not k.startswith("F3|"):
            continue
        f, c, w = k.split("|")
        if not x["congiunte"]:
            continue
        t = an.carica_mappa(s_, "nominale", f, c, int(w))
        res, beta = an.residuo(t, an.carica_L(SERIE[s_], int(w)))
        rn = sg.normalizza(res)
        for pp in x["congiunte"]:
            a1, a2 = quota_e_livelli(res, pp - 131), quota_e_livelli(rn, pp - 131)
            ok = all(q["quota"][0] / q["quota"][1] < sg.SOGLIA and min(q["livelli"]) >= af.LIVELLO_ALTO for q in (a1, a2))
            tot += 1; tiene += ok; dove.add(pp)
            if ok:
                dove_tiene.add(pp)
    out["F3_congiunte_tolta_la_luminosita_riassunto"][s_] = {"passaggi": tot, "tengono": tiene, "partenze": sorted(dove), "partenze_in_cui_almeno_1_tiene": sorted(dove_tiene)}
    print("(o)", f"{s_:22s}", "passaggi", tot, "tengono", tiene, "| partenze", sorted(dove), "| tiene in", sorted(dove_tiene))
# (p) lo stesso conto di (o) con la luminosità di lato della sola fetta del banco (esiti/L_per_banco, kappa 1,0, lisciata per la finestra 1.990)
Lfetta = np.load(an.ESITI / f"L_per_banco_K{an.K}.npz")
out["F3_congiunte_tolta_la_luminosita_della_fetta"] = {}
for s_ in serie:
    banco = s_.rsplit("_", 1)[1]
    tot, tiene, tot1990, tiene1990, liv3_1990, per_partenza = 0, 0, 0, 0, [], {}
    for k, x in D[s_]["varianti"].items():
        if not k.startswith("F3|") or not x["congiunte"]:
            continue
        f, c, w = k.split("|")
        t = an.carica_mappa(s_, "nominale", f, c, int(w))
        res, beta = an.residuo(t, Lfetta[f"{banco}|{SERIE[s_]}|1.0"].astype(float))
        rn = sg.normalizza(res)
        for pp in x["congiunte"]:
            a1, a2 = quota_e_livelli(res, pp - 131), quota_e_livelli(rn, pp - 131)
            ok = all(q["quota"][0] / q["quota"][1] < sg.SOGLIA and min(q["livelli"]) >= af.LIVELLO_ALTO for q in (a1, a2))
            tot += 1; tiene += ok
            pq = per_partenza.setdefault(str(pp), [0, 0]); pq[0] += 1; pq[1] += int(ok)
            if int(w) == 1990:
                tot1990 += 1; tiene1990 += ok; liv3_1990.append([a1["livelli"][2], a2["livelli"][2]])
    out["F3_congiunte_tolta_la_luminosita_della_fetta"][s_] = {"passaggi": tot, "tengono": tiene, "passaggi_W1990": tot1990, "tengono_W1990": tiene1990, "livello3_W1990_residuo_e_ranghi": liv3_1990, "per_partenza_passaggi_e_tengono": per_partenza}
    print("(p)", f"{s_:22s}", "passaggi", tot, "tengono", tiene, "| a finestra 1.990:", tot1990, tiene1990, liv3_1990 if s_ == "c1_reale_intera" else "", "| per partenza", per_partenza if s_.startswith("manu_reale_seconda") else "")
(an.ESITI / f"ADDENDUM_DOPO12_K{an.K}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
