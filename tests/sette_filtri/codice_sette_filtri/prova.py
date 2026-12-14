"""Prova dei 7 filtri sul banco K=3360 (PROTOCOLLO.md). Fasi: fit | valuta | pianta | sensibilita."""
from concurrent.futures import ProcessPoolExecutor
import itertools, json, multiprocessing, os, sys, time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "replica")]
os.chdir(HERE / "replica")
import configurazione as cfg
from scene import Scena
from focalizzazione import FuocoGeometrico
from banco import K
import filtri

Z = cfg.PROFONDITA
ESITI = os.environ.get("SAR_ESITI", "esiti")                       # solo per le prove a vuoto su K=295
W_TUTTI = tuple(int(v) for v in os.environ.get("SAR_W", "1000,1300,1600,1900,1990,2300").split(","))
LIVELLI = ("osiride_L1", "osiride_L2", "osiride_L3")
PIANE = ("piana", "piana_sud")
CENTRI = {"intera": 0, "prima": 19750, "seconda": -19750}
SERIE = ([(n, "intera", "reale", "nominale") for n in LIVELLI] + [(n, "intera", "reale", "mescolato") for n in LIVELLI]
         + [(n, "intera", "rumore", "nominale") for n in LIVELLI] + [(n, "prima", "reale", "nominale") for n in LIVELLI]
         + [(n, "seconda", "reale", "nominale") for n in LIVELLI] + [(n, "intera", "reale", "nominale") for n in PIANE])
FINTI = (50., 70., 90., 110.)
PRIMARIA = dict(w=int(os.environ.get("SAR_W_PRIMARIA", "1990")), ba=0.10, t=10, settore="tutto", s="aperto", p=8, modo="aperto")
PIANTA = dict(linea="osiride_L2", z0=62.15, box_z=(60.75, 63.55), ampiezze=(0.25, 0.5, 1.0, 2.0),
              w=tuple(int(v) for v in os.environ.get("SAR_W_PIANTA", "1990,1300").split(",")), angolo=30., ba=0.5)
_C = {}


def comuni():
    if not _C:
        scena = Scena("X50")
        _C["linee"] = {l["nome"]: l for l in cfg.da_fonti(scena)}
        _C["geo"] = FuocoGeometrico(scena, json.loads((HERE / "replica/ice/ice_slc.json").read_text())["properties"])
        _C["fonti"] = json.loads((HERE / "replica/fonti_geometria.json").read_text())["osiride"]["livelli"]
        assert int(np.rint(scena.banda / 4)) == CENTRI["prima"]
    return _C["linee"], _C["geo"], _C["fonti"]


def nome_serie(s):
    return "_".join(s)


def carica(serie, metodo):
    nome, parte, tipo, ordine = serie
    linee, geo, _ = comuni()
    with np.load(HERE / "tracking" / f"K{K}_{parte}_{nome}_{tipo}.npz") as f:
        q = f["q"]
    kz, _ = geo.numeri_onda(linee[nome]["punti"], CENTRI[parte], CENTRI["intera"])
    if ordine == "mescolato":
        q = q[np.random.default_rng(1901).permutation(K)]
    return q, kz[metodo]


def ellisse(kz, z0, x, semi, ampiezza):
    """Segnale piantato: (K, posizioni, 2), nullo fuori dal riquadro."""
    a = np.deg2rad(PIANTA["angolo"])
    u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
    fase = kz * z0                                                   # (posizioni, K)
    e = ampiezza * (np.cos(fase)[:, :, None] * u + PIANTA["ba"] * np.sin(fase)[:, :, None] * v)
    e[np.abs(x) > semi] = 0
    return e.transpose(1, 0, 2)


def lavoro_fit(arg):
    serie, w, metodo, cartella, pianta = arg
    out = HERE / ESITI / cartella / f"{nome_serie(serie)}_W{w}.npz"
    if out.exists():
        return str(out), 0.
    t0 = time.monotonic()
    q, kz = carica(serie, metodo)
    if pianta is not None:                                            # (ampiezza assoluta in metri)
        linee, _, _ = comuni()
        l = linee[serie[0]]
        box = l["bersagli"][0]
        e = ellisse(kz, PIANTA["z0"], l["x"], box[2], pianta)
        if serie[3] == "mescolato":
            e = e[np.random.default_rng(1901).permutation(K)]
        q = q + e
    s, b = filtri.linea(q, kz, Z, w)
    m = filtri.mappe(s, b, K, w)
    dati = {f"{ba:.2f}|{t}|{settore}|{sg}|{p}": v for (ba, t, settore, sg, p), v in m.items()}
    dati["modo"] = filtri.modo(kz, Z, w).astype(np.float32)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, **dati)
    tmp.replace(out)
    return str(out), time.monotonic() - t0


def esegui_fit(compiti, processi):
    with ProcessPoolExecutor(max_workers=processi, mp_context=multiprocessing.get_context("fork")) as ex:
        for i, (out, sec) in enumerate(ex.map(lavoro_fit, compiti)):
            print(f"  {i+1}/{len(compiti)} {Path(out).name} {sec:.0f} s", flush=True)


# ---------- valutazione (criteri di valuta.py, copiati dalla prova del 27/11) ----------
_M = {}


def maschere(x, box, dx, dz):
    chiave = (len(x), box[1:], dx, dz)
    if chiave not in _M:
        _, x0, x1, z0, z1 = box
        xx, zz = x[:, None] - dx, Z[None, :] - dz
        d = np.maximum(np.maximum(x0 - xx, xx - x1), np.maximum(z0 - zz, zz - z1))
        _M[chiave] = (d <= 0, (d >= 2.) & (d <= 8.))
    return _M[chiave]


def contrasto(a, x, box, dx=0., dz=0.):
    dentro, corona = maschere(x, box, dx, dz)
    if not dentro.any() or not corona.any():
        return None
    return float(a[dentro].mean() - a[corona].mean())


def rango(d, controlli, minimo):
    validi = [v for v in controlli if v is not None]
    if d is None or len(validi) < minimo:
        return None
    return [sum(v < d for v in validi), len(validi)]


def valuta(mappe, nome, box, linee):
    """mappe: {(nome, parte, tipo, ordine): mappa}. Restituisce esito e dettagli per un riquadro."""
    x = linee[nome]["x"]
    m = mappe[nome, "intera", "reale", "nominale"]
    d = contrasto(m, x, box)
    locali = [contrasto(m, x, box, dx, dz) for dx, dz in cfg.SPOSTAMENTI]
    rl = rango(d, locali, 16)
    amb = [contrasto(mappe[a, "intera", "reale", "nominale"], linee[a]["x"], box) for a in PIANE]
    ra = rango(d, amb, 1)
    controlli = {"mescolato": contrasto(mappe[nome, "intera", "reale", "mescolato"], x, box),
                 "rumore": contrasto(mappe[nome, "intera", "rumore", "nominale"], x, box)}
    meta = {}
    for parte in ("prima", "seconda"):
        mp = mappe[nome, parte, "reale", "nominale"]
        dp = contrasto(mp, x, box)
        meta[parte] = (dp, rango(dp, [contrasto(mp, x, box, dx, dz) for dx, dz in cfg.SPOSTAMENTI], 16))
    criteri = {"segno": None if d is None else d > 0,
               **{c: None if d is None or v is None else d > v for c, v in controlli.items()},
               "locali": None if rl is None else rl[0] == rl[1],
               "ambientali": None if ra is None else ra[0] == ra[1],
               **{c: None if r is None else (dp > 0 and r[0] == r[1]) for c, (dp, r) in meta.items()}}
    esito = "NEGATIVO" if False in criteri.values() else ("NON VALUTABILE" if None in criteri.values() else "POSITIVO")
    return {"esito": esito, "D": d, "criteri": criteri, "rango_locale": rl, "D_mescolato": controlli["mescolato"],
            "D_rumore": controlli["rumore"], "D_piane": amb, "D_meta": [meta["prima"][0], meta["seconda"][0]]}


def bersagli(linee, fonti):
    """3 livelli veri (datum pavimento) e 12 finti più profondi."""
    veri, finti = {}, {}
    for nome in LIVELLI:
        b = linee[nome]["bersagli"][0]
        z0, z1 = fonti[nome.split("_")[-1]]["profondita_da_passaggio_m"]
        veri[nome] = (b[0], b[1], b[2], z0, z1)
        for dz in FINTI:
            finti[f"{nome}+{dz:.0f}"] = (nome, (b[0], b[1], b[2], z0 + dz, z1 + dz))
    return veri, finti


def combinazioni():
    return list(itertools.product(filtri.BA, filtri.TRACK, filtri.SETTORI, filtri.SP, filtri.MODI))


def leggi_w(cartella, w, serie=SERIE):
    return {s: np.load(HERE / ESITI / cartella / f"{nome_serie(s)}_W{w}.npz") for s in serie}


def mappa(arch, ba, t, settore, sg, p, modo):
    m = arch[f"{ba:.2f}|{t}|{settore}|{sg}|{p}"]
    lo, hi = filtri.MODI[modo]
    if modo != "aperto":
        cicli = arch["modo"]
        m = np.where((cicli >= lo) & (cicli <= hi), m, 0)
    return m


def lavoro_valuta(arg):
    cartella, w = arg
    linee, _, fonti = comuni()
    veri, finti = bersagli(linee, fonti)
    arch = leggi_w(cartella, w)
    righe = []
    for ba, t, settore, (sg, p), modo in combinazioni():
        mp = {s: mappa(a, ba, t, settore, sg, p, modo) for s, a in arch.items()}
        riga = {"w": w, "ba": ba, "t": t, "settore": settore, "s": sg, "p": p, "modo": modo, "veri": {}, "finti": {},
                "accese": {k: float(100 * (mp[s] > 0).mean()) for k, s in
                           (("pozzo_L1", ("osiride_L1", "intera", "reale", "nominale")),
                            ("piana", ("piana", "intera", "reale", "nominale")),
                            ("rumore_L1", ("osiride_L1", "intera", "rumore", "nominale")),
                            ("mescolato_L1", ("osiride_L1", "intera", "reale", "mescolato")))}}
        for nome, box in veri.items():
            riga["veri"][nome] = valuta(mp, nome, box, linee)
        for chiave, (nome, box) in finti.items():
            riga["finti"][chiave] = valuta(mp, nome, box, linee)
        righe.append(riga)
    return righe


def lavoro_pianta(arg):
    w, amp_rel = arg
    linee, _, _ = comuni()
    nome = PIANTA["linea"]
    b = linee[nome]["bersagli"][0]
    box = (b[0], b[1], b[2], *PIANTA["box_z"])
    base = leggi_w("lineare", w)
    cart = "pianta_base" if amp_rel == 0 else f"pianta_A{amp_rel}"
    righe = []
    sost = {} if amp_rel == 0 else {s: np.load(HERE / ESITI / cart / f"{nome_serie(s)}_W{w}.npz") for s in SERIE_PIANTA}
    for ba, t, settore, (sg, p), modo in combinazioni():
        mp = {s: mappa(sost.get(s, a), ba, t, settore, sg, p, modo) for s, a in base.items()}
        r = valuta(mp, nome, box, linee)
        righe.append({"w": w, "A": amp_rel, "ba": ba, "t": t, "settore": settore, "s": sg, "p": p, "modo": modo, **r})
    return righe


SERIE_PIANTA = [(PIANTA["linea"], "intera", "reale", "nominale"), (PIANTA["linea"], "intera", "reale", "mescolato"),
                (PIANTA["linea"], "prima", "reale", "nominale"), (PIANTA["linea"], "seconda", "reale", "nominale")]


def scrivi(nome, dati):
    p = HERE / ESITI / nome
    p.write_text(json.dumps(dati, ensure_ascii=False, allow_nan=False) + "\n")
    print("scritto", p, flush=True)


def main():
    fase, processi = sys.argv[1], int(sys.argv[2])
    t0 = time.monotonic()
    if fase == "fit":
        esegui_fit([(s, w, "lineare", "lineare", None) for w in sorted(W_TUTTI) for s in SERIE], processi)
    elif fase == "valuta":
        with ProcessPoolExecutor(max_workers=min(processi, len(W_TUTTI)), mp_context=multiprocessing.get_context("fork")) as ex:
            righe = [r for blocco in ex.map(lavoro_valuta, [("lineare", w) for w in W_TUTTI]) for r in blocco]
        scrivi("VALUTAZIONE.json", righe)
    elif fase == "pianta":
        q, _ = carica((PIANTA["linea"], "intera", "reale", "nominale"), "lineare")
        rms = float(np.sqrt((q ** 2).sum(axis=2).mean()))
        compiti = [(s, w, "lineare", f"pianta_A{a}", a * rms) for a in PIANTA["ampiezze"] for w in PIANTA["w"] for s in SERIE_PIANTA]
        esegui_fit(compiti, processi)
        with ProcessPoolExecutor(max_workers=min(processi, 10), mp_context=multiprocessing.get_context("fork")) as ex:
            righe = [r for blocco in ex.map(lavoro_pianta, [(w, a) for w in PIANTA["w"] for a in (0, *PIANTA["ampiezze"])]) for r in blocco]
        scrivi("PIANTA.json", {"rms_modulo_q_m": rms, "righe": righe})
    elif fase == "sensibilita":
        w = PRIMARIA["w"]
        esegui_fit([(s, w, "per_look", "per_look", None) for s in SERIE], processi)
        linee, _, fonti = comuni()
        veri, finti = bersagli(linee, fonti)
        arch = leggi_w("per_look", w)
        c = PRIMARIA
        mp = {s: mappa(a, c["ba"], c["t"], c["settore"], c["s"], c["p"], c["modo"]) for s, a in arch.items()}
        scrivi("SENSIBILITA_per_look.json", {n: valuta(mp, n, b, linee) for n, b in veri.items()})
    print(f"fase {fase}: {time.monotonic()-t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
