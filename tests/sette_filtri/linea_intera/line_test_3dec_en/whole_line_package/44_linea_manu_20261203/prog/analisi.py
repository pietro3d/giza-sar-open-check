"""Analisi della prova sulla linea GCF5-GCF6 (definizioni in PROTOCOLLO.md). Uso: SAR_K=3360 analisi.py FASE [N_PROCESSI]
Fasi:  L           mappa di luminosità di lato dalla sola ampiezza SLC (si lancia PRIMA del tracking, e si sigilla)
       mappe       fit a finestre e mappe a filtri aperti per tutte le serie con il tracking presente
       statistiche sagoma, luminosità di lato, confronto con la figura 07
"""
from concurrent.futures import ProcessPoolExecutor
import itertools, json, multiprocessing, os, sys, time
from comune import *
from scipy import ndimage
import configurazione as cfg
import filtri
from banco import K
from focalizzazione import FuocoGeometrico
from esegui import sottrai_fianchi
from biondistyle_20260923.chain import geometric_median
from prova_A import luminosita
import sagome as sg

Z = cfg.PROFONDITA
assert np.array_equal(Z, sg.Z)
W_PER_K = {3360: (1990, 1300, 2500, 3360), 295: (175, 295)}
WS = W_PER_K.get(K, (K // 2, K))
W1 = WS[0]                                                          # finestra primaria
CENTRI = {"intera": 0, "prima": 19750, "seconda": -19750}
SERIE = [("manu_reale_intera", "nominale"), ("manu_reale_intera", "mescolato"), ("manu_rumore_intera", "nominale"),
         ("manu_reale_prima", "nominale"), ("manu_reale_seconda", "nominale"), ("c1_reale_intera", "nominale"),
         ("c2_reale_intera", "nominale"), ("prova_reale_intera", "nominale")]
FIANCHI = ("F1", "F1m", "F2", "F3", "F0")
COMP = ("ar", "r")                                                  # azimut e range insieme | solo range
KAPPA = np.round(np.arange(0.5, 2.01, 0.1), 2)
SCARTI_L = (0, -200, -400)                                          # colonne di range di scarto per la luminosità di controllo
LINEE_L = {"manu": 0, "c1": -2100, "c2": -1300} if not PROVA else {"manu": -3300, "c1": -3300, "c2": -3300}
ESITI = RADICE / "esiti"
MAPPE = RADICE / "mappe"
_C = {}


def comuni():
    if not _C:
        s = Scena("X50")
        _C["scena"] = s
        _C["geo"] = FuocoGeometrico(s, json.loads((R42 / "replica/ice/ice_slc.json").read_text())["properties"])
        _C["enu"] = punti_enu(np.arange(NPOS, dtype=float))
    return _C["scena"], _C["geo"], _C["enu"]


def numeri_onda(parte):
    """kz lineare (posizioni, K). Le linee di controllo usano la stessa geometria della linea vera (stessi range, s cambia di 1 su 10.000)."""
    _, geo, enu = comuni()
    kz, _ = geo.numeri_onda(enu, CENTRI[parte], CENTRI["intera"])
    return kz["lineare"]


def correggi(d, fianco, passo):
    """Spostamenti corretti dei fianchi, in metri: (K, 149, 2) = (azimut, range)."""
    y = d["y_centro"][..., :2]
    if fianco == "F3":                                              # la nostra: ±40 px per posizione, mediana geometrica di 3 vicini per lato
        return sottrai_fianchi(np.concatenate([d["y_centro"][:, None], d["y_f3"]], axis=1), passo)
    if fianco == "F0":
        return y * passo
    rif = d["y_f2" if fianco == "F2" else "y_f1"][..., :2]          # (K, 2 lati, 10 riquadri, 2)
    lato = rif.mean(axis=2) if fianco == "F1m" else geometric_median(rif, iterations=100)
    c = lato.mean(axis=1)                                           # 1 vettore C(k) per coppia, per tutta la linea
    return (y - c[:, None, :]) * passo


def nome_mappa(lavoro, ordine, fianco, comp, w):
    return MAPPE / f"K{K}_{lavoro}_{ordine}_{fianco}_{comp}_W{w}.npz"


def lavoro_mappa(arg):
    lavoro, ordine, fianco, comp, w = arg
    out = nome_mappa(*arg)
    if out.exists():
        return out.name, 0.
    t0 = time.monotonic()
    scena, _, _ = comuni()
    with np.load(RADICE / "tracking" / f"K{K}_{lavoro}.npz") as d:
        q = correggi(d, fianco, scena.passo)
    if ordine == "mescolato":
        q = q[np.random.default_rng(1901).permutation(K)]
    if comp == "r":
        q = q.copy(); q[..., 0] = 0.
    kz = numeri_onda(lavoro.split("_")[-1])
    s, b = filtri.linea(q, kz, Z, w)                                # (posizioni, nz, finestre)
    aperta = np.maximum(s, 0).max(axis=2)                           # filtri tutti aperti: il punteggio più alto fra le finestre
    ba10 = np.max(s, axis=2, where=(s > 0) & (b > 0.10), initial=0)  # con il suo minimo b/a > 0,10
    tmp = out.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, aperta=aperta.astype(np.float32), ba10=ba10.astype(np.float32),
                        rms_q=np.sqrt((q ** 2).sum(axis=2).mean()))
    tmp.replace(out)
    return out.name, time.monotonic() - t0


def fase_mappe(processi):
    MAPPE.mkdir(exist_ok=True)
    compiti = [(l, o, f, c, w) for (l, o) in SERIE if (RADICE / "tracking" / f"K{K}_{l}.npz").exists()
               for f in FIANCHI for c in COMP for w in WS]
    with ProcessPoolExecutor(max_workers=processi, mp_context=multiprocessing.get_context("fork")) as ex:
        for i, (nome, sec) in enumerate(ex.map(lavoro_mappa, compiti)):
            if sec:
                print(f"  {i+1}/{len(compiti)} {nome} {sec:.0f} s", flush=True)


def carica_mappa(lavoro, ordine="nominale", fianco="F1", comp="ar", w=None, filtro="aperta"):
    with np.load(nome_mappa(lavoro, ordine, fianco, comp, w or W1)) as f:
        return f[filtro].astype(float)


# ---------- luminosità di lato ----------
def cicli_per_coppia():
    kz = numeri_onda("intera")
    return filtri.modo(kz, Z, W1) / W1                               # (posizioni, nz), non dipende da W


def fase_L():
    """L[linea, W, scarto][kappa] = luminosità attesa di lato per cella, dalla sola ampiezza SLC (stessa funzione della prova A1)."""
    scena, _, _ = comuni()
    ESITI.mkdir(exist_ok=True)
    dn_pred = cicli_per_coppia() * scena.prf                         # pixel di azimut attesi per ogni cella
    max_righe = int(np.ceil(dn_pred.max() / KAPPA.min())) + 5
    centro = np.rint(pixel_linea(np.arange(NPOS, dtype=float))).astype(int)
    dati = {}
    for linea, scarto in LINEE_L.items():
        pixel = centro + np.array([scarto, 0])
        for sc in SCARTI_L:
            grezza = luminosita(scena, pixel, max_righe, sc)
            for w in WS:
                lum = ndimage.uniform_filter1d(grezza, max(1, int(round(scena.prf / w))), axis=1, mode="nearest")
                for kappa in KAPPA:
                    dn = dn_pred / kappa
                    dati[f"{linea}|{w}|{sc}|{kappa:.1f}"] = np.stack(
                        [np.interp(dn[i], np.arange(lum.shape[1]), lum[i]) for i in range(len(lum))]).astype(np.float32)
        print("luminosità", linea, "fatta", flush=True)
    np.savez_compressed(ESITI / f"L_K{K}.npz", **dati)
    print("metri di profondità per pixel di azimut:", float((Z[None, :] / dn_pred).mean()))


def carica_L(linea="manu", w=None, scarto=0, kappa=1.0):
    with np.load(ESITI / f"L_K{K}.npz") as f:
        return f[f"{linea}|{w or W1}|{scarto}|{kappa:.1f}"].astype(float)


# ---------- statistiche ----------
def fig07():
    """Figura 07 di Seyfzadeh riletta dai colori (35_risposta_seyfzadeh_20261126): 148 posizioni, 0-100 m, sulla nostra griglia di quote."""
    m = np.load(QUI.parent / "35_risposta_seyfzadeh_20261126/matrici_lette.npz")["x50"]       # (400 righe da 0,25 m, 148 posizioni)
    return m.reshape(200, 2, m.shape[1]).mean(axis=1).T                                        # (148, 200)


def confronto_L(t, linea, w):
    """Spearman fra una mappa e la luminosità di lato: scansione in kappa, controlli a colonne spostate, scorrimento lungo la linea."""
    r = {"kappa": KAPPA.tolist(),
         "rho": [sg.spearman(t, carica_L(linea, w, 0, k)) for k in KAPPA],
         **{f"rho_scarto{sc}": [sg.spearman(t, carica_L(linea, w, sc, k)) for k in KAPPA] for sc in SCARTI_L[1:]}}
    r["kappa_del_massimo"] = float(KAPPA[int(np.argmax(r["rho"]))])
    r["a_kappa_1"] = sg.spearman_scorrimenti(t, carica_L(linea, w, 0, 1.0))
    r["a_kappa_1_normalizzate"] = sg.spearman_scorrimenti(sg.normalizza(t), sg.normalizza(carica_L(linea, w, 0, 1.0)))
    return r


def residuo(t, l):
    """Mappa normalizzata meno la parte spiegata dalla luminosità di lato normalizzata (retta ai minimi quadrati su tutte le celle)."""
    a, b = sg.normalizza(t), sg.normalizza(l)
    beta = float(((a - a.mean()) * (b - b.mean())).sum() / ((b - b.mean()) ** 2).sum())
    return a - beta * (b - b.mean()), beta


def fase_statistiche():
    ESITI.mkdir(exist_ok=True)
    presenti = [(l, o) for (l, o) in SERIE if nome_mappa(l, o, "F1", "ar", W1).exists()]
    ris = {"K": K, "W_primaria": W1, "serie": {}, "sensibilita": {}, "luminosita": {}, "figura07": {}, "previsione_L": {}}
    # 1) sagoma sulle mappe primarie (F1, 2 componenti, W primaria, filtri aperti, normalizzate per quota) di ogni serie
    for l, o in presenti:
        t = carica_mappa(l, o)
        ris["serie"][f"{l}|{o}"] = {s: sg.tutte(t, liv) for s, liv in sg.SAGOME.items()}
        ris["serie"][f"{l}|{o}"]["accese_pct"] = float(100 * (t > 0).mean())
        ris["serie"][f"{l}|{o}"]["media"] = float(t.mean())
    # 2) sensibilità sulla linea vera: fianchi, componenti, finestra, soglia b/a, mappa non normalizzata
    if ("manu_reale_intera", "nominale") in presenti:
        for f, c, w, filtro in itertools.product(FIANCHI, COMP, WS, ("aperta", "ba10")):
            t = carica_mappa("manu_reale_intera", "nominale", f, c, w, filtro)
            ris["sensibilita"][f"{f}|{c}|{w}|{filtro}"] = {s: sg.tutte(t, liv) for s, liv in sg.SAGOME.items()}
        t = carica_mappa("manu_reale_intera")
        ris["sensibilita"]["F1|ar|%d|aperta|non_normalizzata" % W1] = {s: sg.tutte(t, liv, normalizzata=False) for s, liv in sg.SAGOME.items()}
        ris["scala_esplorativa"] = sg.scala(sg.normalizza(t), sg.SAGOME["A"])
    # 3) luminosità di lato: la previsione (sagoma sulla sola L) e il confronto con le mappe
    for linea in LINEE_L:
        l1 = carica_L(linea)
        ris["previsione_L"][linea] = {s: sg.tutte(l1, liv) for s, liv in sg.SAGOME.items()}
        lav = f"{linea}_reale_intera"
        if (lav, "nominale") not in presenti:
            continue
        ris["luminosita"][linea] = {}
        for f, c, w in itertools.product(("F1", "F3"), COMP, WS):
            ris["luminosita"][linea][f"{f}|{c}|{w}"] = confronto_L(carica_mappa(lav, "nominale", f, c, w), linea, w)
        if linea == "manu":
            for o_l, o in (("manu_reale_intera", "mescolato"), ("manu_rumore_intera", "nominale")):
                if (o_l, o) in presenti:
                    ris["luminosita"][f"manu_{o if o == 'mescolato' else 'rumore'}"] = {f"F1|ar|{W1}": confronto_L(carica_mappa(o_l, o), "manu", W1)}
            t = carica_mappa("manu_reale_intera")
            res, beta = residuo(t, l1)
            ris["residuo"] = {"beta": beta, **{s: sg.tutte(res, liv, normalizzata=False) for s, liv in sg.SAGOME.items()}}
    # 4) confronto con la sua figura 07 (già vista: non è una prova cieca)
    m7 = fig07()
    n7 = m7.shape[0]
    m7p = np.pad(m7, ((0, NPOS - n7), (0, len(Z) - m7.shape[1])))                 # la sua mappa arriva a 100 m: traslazioni solo fin lì
    ris["figura07"]["sagoma"] = {s: sg.tutte(m7p[:n7], liv, normalizzata=False, zlim=100.) for s, liv in sg.SAGOME.items()}
    ris["figura07"]["sagoma_normalizzata"] = {s: sg.tutte(m7p[:n7], liv, normalizzata=True, zlim=100.) for s, liv in sg.SAGOME.items()}
    for w in WS:
        ris["figura07"][f"contro_L_W{w}"] = {
            "kappa": KAPPA.tolist(),
            "rho": [sg.spearman(m7, carica_L("manu", w, 0, k)[:n7, :m7.shape[1]]) for k in KAPPA],
            "rho_scarto-200": [sg.spearman(m7, carica_L("manu", w, -200, k)[:n7, :m7.shape[1]]) for k in KAPPA]}
        r = ris["figura07"][f"contro_L_W{w}"]
        kmax = float(KAPPA[int(np.argmax(r["rho"]))])
        r["kappa_del_massimo"] = kmax
        r["al_massimo"] = sg.spearman_scorrimenti(m7, carica_L("manu", w, 0, kmax)[:n7, :m7.shape[1]])
        r["a_kappa_1"] = sg.spearman_scorrimenti(m7, carica_L("manu", w, 0, 1.0)[:n7, :m7.shape[1]])
    if ("manu_reale_intera", "nominale") in presenti:
        for f, c, w in itertools.product(("F1", "F3"), COMP, WS):
            t = carica_mappa("manu_reale_intera", "nominale", f, c, w)[:n7, :m7.shape[1]]
            ris["figura07"][f"contro_nostra|{f}|{c}|{w}"] = sg.spearman_scorrimenti(t, m7)
    (ESITI / f"STATISTICHE_K{K}.json").write_text(json.dumps(ris, ensure_ascii=False, allow_nan=False, indent=1) + "\n")
    print("scritto", ESITI / f"STATISTICHE_K{K}.json", "| serie presenti:", presenti, flush=True)


if __name__ == "__main__":
    t0 = time.monotonic()
    fase = sys.argv[1]
    if fase == "L":
        fase_L()
    elif fase == "mappe":
        fase_mappe(int(sys.argv[2]))
    elif fase == "statistiche":
        fase_statistiche()
    print(f"fase {fase} (K={K}): {time.monotonic()-t0:.0f} s", flush=True)
