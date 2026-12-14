"""Fase «letture» della prova del 6/12/2026 (definizioni in PROTOCOLLO.md, punti 5 e 6). Legge le mappe di analisi_k1700.py e scrive esiti/LETTURE_k1700.json.
Uso: letture_k1700.py N_PROCESSI   (con SAR_VUOTO=1 e W=175 è la prova a vuoto del codice: scrive in esiti_vuoto/)"""
from concurrent.futures import ProcessPoolExecutor
import json, multiprocessing, sys
sys.path.insert(0, "/home/pietro/giza_sar_per_codex/46_banco_k1700_20261206/prog")
from lib46 import *
import analisi_k1700 as A

VUOTO = os.environ.get("SAR_VUOTO") == "1"
WL = 175 if VUOTO else W
MAPPE = Q46 / (f"mappe_W{WL}" if VUOTO else "mappe")
ESITI = Q46 / ("esiti_vuoto" if VUOTO else "esiti")
ESITI.mkdir(exist_ok=True)
CHIAVE = lambda k: "_".join(str(x) for x in k)
FILT = ("0.3_1_1", "0.3_1_5", "0.3_1_10", "0.3_10_5", "0.3_10_10", "0.1_1_5", "0.1_1_10")
PRIMARIE = ("0.3_1_5", "0.3_1_10")
SERIE_ROSSE = ("manu_intera", "c1_intera", "manu_seconda", "manu_prima", "manu_rumore", "manu_mescolato")
LAV = {"manu_intera": "manu_reale_intera", "c1_intera": "c1_reale_intera", "manu_seconda": "manu_reale_seconda", "manu_prima": "manu_reale_prima"}
LINEA_L = {"manu_intera": "manu", "c1_intera": "c1", "c1_L1700": "c1", "c1_1701": "c1"}
DZ_PRIMARIO = 2.5         # m: 1,191 x 2 m = 2,38 m, arrotondato alla griglia da 0,5 m. Conversione fra la sua profondità a 2 strati e la nostra a 1 strato.
SOGLIA_SUA = 0.02 * 0.0254


def carica(nome, fianco, w=WL):
    f = MAPPE / f"{nome}_{fianco}_W{w}.npz"
    if not f.exists():
        return None
    with np.load(f) as d:
        return {k: d[k].astype(float) for k in d.files if k != "coppie"} | {"coppie": int(d["coppie"])}


def sua_P10():
    M = np.load(Q46 / "sua_figura/matrice_P10.npz")["M"]
    M = np.where(M >= SOGLIA_SUA, M, 0.)
    M[:, 0] = 0.                                         # la riga 0-0,5 m è il bordo del grafico (riga accesa su tutte le 149 posizioni), non un segnale
    return M


def L_mappa(linea):
    with np.load(Q44 / "esiti" / "L_K3360.npz") as f:
        return f[f"{linea}|1300|0|1.0"].astype(float)


def confronto_sua(m, M, dz):
    """m: nostra mappa (149, 300); M: la sua (149, 100) da 0 a 50 m. La sua quota z corrisponde alla nostra z + dz. Spearman sulle celle e sovrapposizione delle celle accese,
    con 133 scorrimenti circolari lungo la linea (almeno 8 posizioni)."""
    k = int(round(dz / .5)); n = 100 - 12
    a = m[:, k:k + n]; b = M[:, :n]
    def stat(a):
        r = float(stats.spearmanr(a.ravel(), b.ravel()).statistic) if a.any() else float("nan")
        sua_accese = b > 0
        cop = float((a[sua_accese] > 0).mean()) if sua_accese.any() else float("nan")
        return r, cop
    r0, c0 = stat(a)
    nulli = [stat(np.roll(a, s, axis=0)) for s in range(8, 149 - 8 + 1)]
    nr = np.array([x[0] for x in nulli]); nc = np.array([x[1] for x in nulli])
    return {"dz": dz, "rho": r0, "uguali_o_meglio_rho": int((nr >= r0).sum()), "su": len(nr), "nullo_max_rho": float(np.nanmax(nr)),
            "sua_accese_che_sono_accese_da_noi": c0, "uguali_o_meglio_copertura": int((nc >= c0).sum()), "nostra_frazione_accesa": float((a > 0).mean())}


def livelli(t, sagoma):
    return [float(sg.sagoma(t, [l])) for l in sagoma]


def sagome_su(m):
    out = {}
    for norm in (True, False):
        for s, liv in sg.SAGOME.items():
            x = sg.tutte(m, liv, normalizzata=norm)
            out[f"{s}|{'norm' if norm else 'grezza'}"] = {"riconosciuta": x["riconosciuta"], **{k: f'{x[k]["uguali_o_meglio"]}/{x[k]["su"]}' for k in ("posizione", "quota", "quota_libera", "due_d")},
                                                          "livelli": livelli(sg.normalizza(m) if norm else m, liv)}
    return out


def compito(arg):
    nome, fianco = arg
    d = carica(nome, fianco)
    if d is None:
        return nome, fianco, None
    r = {"coppie": d["coppie"], "strisce": {}, "componenti": {}, "sagome": {}, "L": {}}
    for k in ("aperta",) + FILT:
        m = d[k]
        r["strisce"][k] = {f"P{p0}|z<={z:g}": striscia(m, p0, z) for p0 in (131, 134) for z in (35., 50.)}
        r["componenti"][k] = {"prime": componenti(m, 100., 5), "su_P134_146_100": componente_su(m, 134, 146, 100.), "su_P134_146_50": componente_su(m, 134, 146, 50.),
                              "accese_pct_0_100": float(100 * (m[:, Z <= 100] > 0).mean())}
    for k in ("aperta",) + PRIMARIE:
        r["sagome"][k] = sagome_su(d[k])
    # confronto con la sua figura del 4/12 (P=10): le nostre mappe con b/a > 0,3 a P=10 e, accanto, P=5
    M = sua_P10()
    r["sua_P10"] = {k: {"primario": confronto_sua(d[k], M, DZ_PRIMARIO), "scansione_dz": [confronto_sua(d[k], M, dz) for dz in np.arange(0, 6.01, .5)]} for k in PRIMARIE}
    # luminosità di lato
    L = L_mappa(LINEA_L.get(nome, "manu"))
    r["L"] = {k: sg.spearman_scorrimenti(d[k], L) for k in ("aperta",) + PRIMARIE}
    return nome, fianco, r


def confronti_mappe():
    """Mappe aperte nuove contro quella del 4/12 (W 1990, banco 3.360) e del 3/12 (W 1990 e 1300), e contro la sua figura del 25/11."""
    ris = {"contro_4dic_W1990": {}, "contro_3dic_W1990": {}, "contro_3dic_W1300": {}, "figura_25nov": {}}
    m7 = an.fig07(); n7 = m7.shape[0]
    for nome, lav in LAV.items():
        for f in A.FIANCHI:
            d = carica(nome, f)
            if d is None:
                continue
            a = d["aperta"]
            def conf(b):
                return {"rho_0_100": rho(a, b), "rho_8_100": rho(a, b, 8.), "rho_norm_0_100": rho(sg.normalizza(a), sg.normalizza(b)),
                        "mediana_rapporto": float(np.median(a[:, :200][b[:, :200] > 0] / b[:, :200][b[:, :200] > 0]))}
            with np.load(Q45 / "mappe" / f"K3360_gap2_{lav}_{f}_ar_W1990.npz") as g:
                ris["contro_4dic_W1990"][f"{nome}|{f}"] = conf(g["aperta"].astype(float))
            for w, chiave in ((1990, "contro_3dic_W1990"), (1300, "contro_3dic_W1300")):
                ris[chiave][f"{nome}|{f}"] = conf(carica_mappa_diretta(lav, f, w))
            if nome == "manu_intera":
                ris["figura_25nov"][f"nuova|{f}"] = sg.spearman_scorrimenti(a[:n7, :m7.shape[1]], m7)
                with np.load(Q45 / "mappe" / f"K3360_gap2_{lav}_{f}_ar_W1990.npz") as g:
                    ris["figura_25nov"][f"4dic_W1990|{f}"] = sg.spearman_scorrimenti(g["aperta"].astype(float)[:n7, :m7.shape[1]], m7)
                ris["figura_25nov"][f"3dic_W1300|{f}"] = sg.spearman_scorrimenti(carica_mappa_diretta(lav, f, 1300)[:n7, :m7.shape[1]], m7)
    return ris


def tracking_uguale():
    """K=1700 contro le coppie 830-2528 del tracking del 4/12 (stesso banco centrato, stessa maschera): differenza massima in pixel."""
    r = {}
    for nome, f45 in (("manu_reale_intera", "manu_reale_intera"), ("c1_reale_intera", "c1_reale_intera"), ("manu_reale_seconda", "manu_reale_seconda"), ("manu_reale_prima", "manu_reale_prima")):
        a, b = Q46 / "tracking" / f"K1700_gap2_{nome}.npz", Q45 / "tracking" / f"K3360_gap2_{f45}.npz"
        if not a.exists():
            continue
        with np.load(a) as x, np.load(b) as y:
            n = x["y_centro"].shape[0]
            r[nome] = {"coppie": int(n), "differenza_massima_pixel": float(max(np.abs(x[k] - y[k][830:830 + n]).max() for k in x.files if k.startswith("y_"))),
                       "scala_pixel": float(np.abs(y["y_centro"][830:830 + n]).max())}
    return r


def confronto_controlli():
    """La massa della striscia P131-143 della linea vera contro tutte le finestre da 13 posizioni delle linee di controllo e del rumore, stessa mappa."""
    ris = {}
    for f in A.FIANCHI:
        for k in PRIMARIE:
            vera = carica("manu_intera", f)
            if vera is None:
                continue
            for z in (35., 50.):
                mv = rettangoli(vera[k], z)[0][131]
                ris[f"{f}|{k}|z<={z:g}"] = {"massa_striscia_vera": float(mv), **{c: (lambda ms: {"finestre_uguali_o_meglio": int((ms >= mv).sum()), "su": len(ms), "massima": float(ms.max()), "alla_stessa_P131": float(ms[131])})(rettangoli(carica(c, f)[k], z)[0])
                                                                                     for c in ("c1_intera", "manu_rumore", "manu_mescolato", "manu_seconda", "manu_prima", "c1_L1700", "c1_1701") if carica(c, f) is not None}}
    return ris


if __name__ == "__main__":
    ris = {"W": WL}
    compiti = [(n, f) for n in A.SERIE for f in A.FIANCHI]
    with ProcessPoolExecutor(max_workers=int(sys.argv[1]), mp_context=multiprocessing.get_context("fork")) as ex:
        for nome, f, r in ex.map(compito, compiti):
            if r is not None:
                ris.setdefault("serie", {})[f"{nome}|{f}"] = r
                print("letta", nome, f, flush=True)
    if not VUOTO:
        ris["tracking_uguale_al_4dic"] = tracking_uguale()
        ris["mappe_aperte"] = confronti_mappe()
    ris["controlli"] = confronto_controlli()
    (ESITI / "LETTURE_k1700.json").write_text(json.dumps(ris, ensure_ascii=False, allow_nan=True, indent=1) + "\n")
    print("scritto", ESITI / "LETTURE_k1700.json")
