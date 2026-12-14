"""Statistiche dell'addendum 3 (../ADDENDUM_3_FETTA_MENO.md), scritte e sigillate PRIMA del tracking dei 3 lavori nuovi.
Uso: SAR_K=3360 addendum_fetta.py mappe PROCESSI   (calcola le 40 mappe a filtri aperti di ogni lavoro nuovo)
     SAR_K=3360 addendum_fetta.py statistiche      -> esiti/ADDENDUM_3_FETTA_K{K}.json
     SAR_K=3360 addendum_fetta.py riferimento      -> esiti/ADDENDUM_3_RIFERIMENTO_K{K}.json (stesse statistiche sulle 7 serie già calcolate)"""
import json, sys, itertools, multiprocessing
from concurrent.futures import ProcessPoolExecutor
from comune import *
import analisi as an, sagome as sg

K, W1, Z = an.K, an.W1, sg.Z
NUOVI = {"c1_reale_seconda": "c1", "c2_reale_seconda": "c2", "manu_rumore_seconda": "manu"}
VECCHI = {"manu_reale_seconda": "manu", "manu_reale_intera": "manu", "manu_reale_prima": "manu", "c1_reale_intera": "c1",
          "c2_reale_intera": "c2", "manu_rumore_intera": "manu"}
PRIMARIA = ("F3", "ar", W1)
LIVELLO_ALTO = 0.60                     # la soglia già usata per le macchie nella previsione sigillata (PREVISIONE_L.md, previsione 3)
A = sg.SAGOME["A"]


def livelli(n, liv):
    return [round(float(n[p0:p1 + 1][:, (Z >= z0 - 1e-9) & (Z <= z1 + 1e-9)].mean()), 3) for (p0, p1), (z0, z1) in liv]


def lungo_la_linea(n, liv):
    """Posizioni iniziali del livello 3 in cui la statistica della quota scatta (meno del 2,5%), spostando la sagoma lungo la linea."""
    out = []
    for dp in sg._dp_validi(n, liv):
        a0 = sg.sagoma(n, liv, dp, 0.0)
        nulli = [x for x in (sg.sagoma(n, liv, dp, dz) for dz in sg.DZ if abs(dz) >= sg.ESCLUSO_Z) if x is not None]
        if sum(x >= a0 for x in nulli) / len(nulli) < sg.SOGLIA:
            out.append(131 + dp)
    return out


def posizione(n, liv):
    """Sagoma alle quote nominali: quante delle altre posizioni lungo la linea (escluse quelle a meno di 7 posizioni) fanno uguale o meglio."""
    a0 = sg.sagoma(n, liv)
    v = [sg.sagoma(n, liv, dp, 0.0) for dp in sg._dp_validi(n, liv) if abs(dp) >= sg.ESCLUSO_P]
    return [int(sum(x >= a0 for x in v)), len(v)]


def serie(lavoro, linea):
    r = {"varianti": {}, "riconosciute_A": [], "congiunte_A": []}
    for f, c, w in itertools.product(an.FIANCHI, an.COMP, an.WS):
        n = sg.normalizza(an.carica_mappa(lavoro, "nominale", f, c, w))
        nome = f"{f}|{c}|{w}"
        q, ql, liv = sg.quota(n, A), sg.quota_libera(n, A), livelli(n, A)
        passa_quota = bool(q["uguali_o_meglio"] / q["su"] < sg.SOGLIA)
        ric = bool(passa_quota or ql["uguali_o_meglio"] / ql["su"] < sg.SOGLIA)
        cong = bool(passa_quota and min(liv) >= LIVELLO_ALTO)
        r["varianti"][nome] = {"quota": q["uguali_o_meglio"], "libera": ql["uguali_o_meglio"], "su": q["su"], "livelli": liv, "riconosciuta": ric, "congiunta": cong}
        if ric:
            r["riconosciute_A"].append(nome)
        if cong:
            r["congiunte_A"].append(nome)
    r["n_riconosciute_A"], r["J"] = len(r["riconosciute_A"]), len(r["congiunte_A"])
    f, c, w = PRIMARIA
    t = an.carica_mappa(lavoro, "nominale", f, c, w)
    n = sg.normalizza(t)
    res, beta = an.residuo(t, an.carica_L(linea, w))
    col = sg.posizione(n)
    r["primaria"] = {"variante": "|".join(map(str, PRIMARIA)), **r["varianti"]["|".join(map(str, PRIMARIA))],
                     "residuo_quota": sg.quota(res, A)["uguali_o_meglio"], "beta": round(beta, 3),
                     "posizione_lungo_la_linea": posizione(n, A), "colonna": [col["uguali_o_meglio"], col["su"]]}
    r["scatta_lungo_la_linea"] = {ff: lungo_la_linea(sg.normalizza(an.carica_mappa(lavoro, "nominale", ff)), A) for ff in ("F1", "F3")}
    r["n_scatta"] = {ff: len(v) for ff, v in r["scatta_lungo_la_linea"].items()}
    s = sg.spearman_scorrimenti(an.carica_mappa(lavoro), an.carica_L(linea))
    r["luminosita_di_lato_F1"] = {"rho": round(s["rho"], 3), "uguali_o_meglio": s["uguali_o_meglio"], "su": s["su"], "nullo_max": round(s["nullo_max"], 3)}
    return r


def regola(ris):
    """Regola di lettura dell'addendum 3, scritta prima del calcolo. Guarda le 2 linee di controllo; il rumore si riporta a parte."""
    c = [ris["c1_reale_seconda"], ris["c2_reale_seconda"]]
    if any(v["J"] >= 1 for v in c):
        return "si ripete sui controlli a posizione fissata"
    if all(v["n_scatta"]["F3"] <= 5 for v in c):
        return "non si ripete: sui controlli quel banco non scatta nemmeno lungo la linea"
    if any(v["n_scatta"]["F3"] >= 10 for v in c):
        return "non si ripete a posizione fissata, ma sui controlli quel banco scatta a tratti lungo la linea"
    return "in mezzo"


def stampa(k, v):
    print(k, "| J (quota sotto il 2,5% e 3 livelli sopra 0,60):", v["J"], v["congiunte_A"], "| riconoscono A:", v["n_riconosciute_A"])
    print("   primaria", v["primaria"])
    print("   scatta lungo la linea", v["n_scatta"], v["scatta_lungo_la_linea"])
    print("   luminosità di lato", v["luminosita_di_lato_F1"], flush=True)


if __name__ == "__main__":
    fase = sys.argv[1]
    if fase == "mappe":
        compiti = [(l, "nominale", f, c, w) for l in NUOVI if (RADICE / "tracking" / f"K{K}_{l}.npz").exists()
                   for f in an.FIANCHI for c in an.COMP for w in an.WS]
        with ProcessPoolExecutor(max_workers=int(sys.argv[2]), mp_context=multiprocessing.get_context("fork")) as ex:
            for i, (nome, sec) in enumerate(ex.map(an.lavoro_mappa, compiti)):
                if sec:
                    print(f"  {i+1}/{len(compiti)} {nome} {sec:.0f} s", flush=True)
    elif fase in ("statistiche", "riferimento"):
        lavori = NUOVI if fase == "statistiche" else VECCHI
        with ProcessPoolExecutor(max_workers=len(lavori), mp_context=multiprocessing.get_context("fork")) as ex:
            ris = dict(zip(lavori, ex.map(serie, lavori.keys(), lavori.values())))
        for k, v in ris.items():
            stampa(k, v)
        if fase == "statistiche":
            ris["esito_della_regola"] = regola(ris)
            print("ESITO DELLA REGOLA:", ris["esito_della_regola"])
        nome = an.ESITI / (f"ADDENDUM_3_FETTA_K{K}.json" if fase == "statistiche" else f"ADDENDUM_3_RIFERIMENTO_K{K}.json")
        nome.write_text(json.dumps(ris, ensure_ascii=False, indent=1) + "\n")
        print("scritto", nome)
