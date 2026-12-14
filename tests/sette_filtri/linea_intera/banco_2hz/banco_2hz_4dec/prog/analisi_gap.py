"""Letture del PROTOCOLLO.md (punti 1-4) e figure (punto 5) per il banco con scarto di 2 Hz. Uso: analisi_gap.py N_PROCESSI"""
from concurrent.futures import ProcessPoolExecutor
import json, multiprocessing, os, sys
os.environ["SAR_K"] = "3360"
sys.path.insert(0, "/home/pietro/giza_sar_per_codex/44_linea_manu_20261203/prog")
from comune import *
from scipy import stats
import analisi as an
import sagome as sg
import filtri

QUI45 = Path(__file__).resolve().parent.parent
GAP, W = 2, 1990
Z = sg.Z
LAVORI = ("manu_reale_intera", "c1_reale_intera", "manu_reale_seconda", "manu_reale_prima")
FIANCHI = ("F1", "F3")
NZ = 200


def tracking(lavoro):
    return QUI45 / "tracking" / f"K3360_gap{GAP}_{lavoro}.npz"


def nome(lavoro, fianco, comp="ar"):
    return QUI45 / "mappe" / f"K3360_gap{GAP}_{lavoro}_{fianco}_{comp}_W{W}.npz"


def fai_mappa(arg):
    lavoro, fianco, comp = arg
    out = nome(lavoro, fianco, comp)
    if out.exists():
        return out.name
    scena, _, _ = an.comuni()
    with np.load(tracking(lavoro)) as d:
        q = an.correggi(d, fianco, scena.passo)                       # (3359, 149, 2) metri
    if comp == "r":
        q = q.copy(); q[..., 0] = 0.
    kz = an.numeri_onda(lavoro.split("_")[-1])[:, :q.shape[0]]        # stesso passo fra le coppie del 3/12
    s, b = filtri.linea(q, kz, Z, W)
    aperta = np.maximum(s, 0).max(axis=2)
    tmp = out.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, aperta=aperta.astype(np.float32), rms_q=np.sqrt((q ** 2).sum(axis=2).mean()))
    tmp.replace(out)
    return out.name


def nuova(lavoro, fianco="F1", comp="ar"):
    with np.load(nome(lavoro, fianco, comp)) as f:
        return f["aperta"].astype(float)


def rho(a, b, zmin=None, zmax=100.):
    v = (Z <= zmax) if zmin is None else (Z >= zmin) & (Z <= zmax)
    return float(stats.spearmanr(a[:, v].ravel(), b[:, v].ravel()).statistic)


def sintesi(t):
    r = {}
    for s, liv in sg.SAGOME.items():
        x = sg.tutte(t, liv)
        r[s] = {"riconosciuta": x["riconosciuta"], **{k: f'{x[k]["uguali_o_meglio"]}/{x[k]["su"]}' for k in ("posizione", "quota", "quota_libera", "due_d")}}
    return r


def main(nproc):
    presenti = [l for l in LAVORI if tracking(l).exists()]
    with ProcessPoolExecutor(max_workers=nproc, mp_context=multiprocessing.get_context("fork")) as ex:
        for n in ex.map(fai_mappa, [(l, f, c) for l in presenti for f in FIANCHI for c in ("ar", "r")]):
            print("mappa", n, flush=True)
    ris = {"gap_hz": GAP, "finestra": W, "somma": {}, "mappe": {}, "figura07": {}, "sagoma": {}}
    # 1) somma: y2(i) contro y1(i) + y1(i+1), riquadro centrale, pixel grezzi
    for l in presenti:
        with np.load(tracking(l)) as d2, np.load(QUI / "tracking" / f"K3360_{l}.npz") as d1:
            y2, y1 = d2["y_centro"][..., :2], d1["y_centro"][..., :2]
        somma = y1[:-1] + y1[1:]
        assert somma.shape == y2.shape
        r = {}
        for c, nomec in enumerate(("azimut", "range")):
            p = np.array([stats.pearsonr(y2[:, i, c], somma[:, i, c]).statistic for i in range(NPOS)])
            p1 = np.array([stats.pearsonr(y2[:, i, c], y1[:-1, i, c]).statistic for i in range(NPOS)])
            r[nomec] = {"pearson_con_la_somma": {"mediana": float(np.median(p)), "min": float(p.min()), "max": float(p.max())},
                        "pearson_con_la_sola_coppia_i": {"mediana": float(np.median(p1))},
                        "rapporto_rms_y2_su_y1": float(np.sqrt((y2[..., c] ** 2).mean()) / np.sqrt((y1[..., c] ** 2).mean())),
                        "rms_residuo_su_rms_y2": float(np.sqrt(((y2[..., c] - somma[..., c]) ** 2).mean()) / np.sqrt((y2[..., c] ** 2).mean()))}
        ris["somma"][l] = r
    # 2) mappa nuova contro quella del 3 dicembre
    for l in presenti:
        for f in FIANCHI:
            a, b = nuova(l, f), an.carica_mappa(l, "nominale", f, "ar", W)
            ris["mappe"][f"{l}|{f}"] = {"rho_0_100": rho(a, b), "rho_8_100": rho(a, b, 8.), "rho_0_150": rho(a, b, None, 151.),
                                        "rho_normalizzate_0_100": rho(sg.normalizza(a), sg.normalizza(b)),
                                        "media_nuova": float(a[:, :NZ].mean()), "media_3dic": float(b[:, :NZ].mean()),
                                        "mediana_rapporto_nuova_su_3dic": float(np.median(a[:, :NZ][b[:, :NZ] > 0] / b[:, :NZ][b[:, :NZ] > 0]))}
    # 3) contro la sua figura 07
    m7 = an.fig07(); n7 = m7.shape[0]
    for f in FIANCHI:
        if "manu_reale_intera" in presenti:
            ris["figura07"][f"nuova|{f}"] = sg.spearman_scorrimenti(nuova("manu_reale_intera", f)[:n7, :m7.shape[1]], m7)
            ris["figura07"][f"3dic|{f}"] = sg.spearman_scorrimenti(an.carica_mappa("manu_reale_intera", "nominale", f, "ar", W)[:n7, :m7.shape[1]], m7)
    # 4) sagoma
    for l in presenti:
        for f in FIANCHI:
            ris["sagoma"][f"{l}|{f}"] = {"nuova": sintesi(nuova(l, f)), "3dic": sintesi(an.carica_mappa(l, "nominale", f, "ar", W))}
    # DOPO IL SIGILLO, non previsto dal protocollo: solo range, e la striscia P131-143 per componente
    ris["dopo_il_sigillo_solo_range"] = {}
    for l in presenti:
        for f in FIANCHI:
            a, b = nuova(l, f, "r"), an.carica_mappa(l, "nominale", f, "r", W)
            ris["dopo_il_sigillo_solo_range"][f"{l}|{f}"] = {"rho_0_100": rho(a, b), "rho_8_100": rho(a, b, 8.),
                "sagoma_nuova": sintesi(a), "sagoma_3dic": sintesi(b)}
    (QUI45 / "esiti" / "LETTURE_gap2.json").write_text(json.dumps(ris, ensure_ascii=False, allow_nan=False, indent=1) + "\n")
    print(json.dumps(ris, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(int(sys.argv[1]))
