"""Fase «mappe» della prova del 6/12/2026: dai spostamenti salvati alle mappe a filtri aperti e filtrate (b/a, Track, P). Definizioni in PROTOCOLLO.md.
Uso: analisi_k1700.py mappe N_PROCESSI [W]   (W di default 1300; un W diverso scrive in mappe_W<W>/ ed è solo per la prova a vuoto del codice)"""
from concurrent.futures import ProcessPoolExecutor
import multiprocessing, sys, time
sys.path.insert(0, "/home/pietro/giza_sar_per_codex/46_banco_k1700_20261206/prog")
from lib46 import *

T = Q46 / "tracking"
SERIE = {  # nome: (file di tracking, intervallo di coppie da tenere o None, parte dello spettro, mescola)
    "manu_intera": (T / "K1700_gap2_manu_reale_intera.npz", None, "intera", False),
    "c1_intera": (T / "K1700_gap2_c1_reale_intera.npz", None, "intera", False),
    "manu_seconda": (T / "K1700_gap2_manu_reale_seconda.npz", None, "seconda", False),
    "manu_prima": (T / "K1700_gap2_manu_reale_prima.npz", None, "prima", False),
    "manu_rumore": (T / "K1700_gap2_manu_rumore_intera.npz", None, "intera", False),
    "manu_L1700": (T / "K1700_gap2_manu_reale_intera_L1700.npz", None, "intera", False),
    "c1_L1700": (T / "K1700_gap2_c1_reale_intera_L1700.npz", None, "intera", False),
    "manu_1701": (Q45 / "tracking/K3360_gap2_manu_reale_intera.npz", (829, 2530), "intera", False),
    "c1_1701": (Q45 / "tracking/K3360_gap2_c1_reale_intera.npz", (829, 2530), "intera", False),
    "manu_mescolato": (T / "K1700_gap2_manu_reale_intera.npz", None, "intera", True),
}
FIANCHI = ("F1", "F3")
if os.environ.get("SAR_VUOTO") == "1":      # prova a vuoto del codice (prima del sigillo): tutte le serie sul tracking K=295 della linea C2 del 44, W piccola
    SERIE = {n: (Q44 / "tracking/K295_c2_reale_intera.npz", None, v[2], v[3]) for n, v in SERIE.items() if v[1] is None}


def lavoro(arg):
    nome, fianco, w, cartella = arg
    out = cartella / f"{nome}_{fianco}_W{w}.npz"
    if out.exists():
        return out.name, 0.
    t0 = time.monotonic()
    file, sl, parte, mescola = SERIE[nome]
    scena, _, _ = an.comuni()
    with np.load(file) as d:
        d = {k: (d[k][sl[0]:sl[1]] if sl and k.startswith("y_") else d[k]) for k in d.files}
        q = an.correggi(d, fianco, scena.passo)                 # (coppie, 149, 2) metri
    if mescola:
        q = q[np.random.default_rng(1901).permutation(len(q))]
    kz = an.numeri_onda(parte)
    while kz.shape[1] < len(q):                       # ADDENDUM 6/12 dopo lo smontatore: con 1.701 coppie kz (1.700 colonne) va esteso in modo lineare, non letto oltre la fine
        kz = np.concatenate([kz, 2 * kz[:, -1:] - kz[:, -2:-1]], axis=1)
    kz = kz[:, :len(q)]
    s, b = filtri.linea(q, kz, Z, w)
    v = varianti(s, b)
    tmp = out.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, coppie=len(q), **{"_".join(str(x) for x in k): m for k, m in v.items()})
    tmp.replace(out)
    return out.name, time.monotonic() - t0


if __name__ == "__main__":
    w = int(sys.argv[3]) if len(sys.argv) > 3 else W
    cartella = Q46 / ("mappe" if w == W else f"mappe_W{w}")
    cartella.mkdir(exist_ok=True)
    compiti = [(n, f, w, cartella) for n, (file, *_r) in SERIE.items() if file.exists() for f in FIANCHI]
    with ProcessPoolExecutor(max_workers=int(sys.argv[2]), mp_context=multiprocessing.get_context("fork")) as ex:
        for nome, sec in ex.map(lavoro, compiti):
            print(nome, f"{sec:.0f} s", flush=True)
