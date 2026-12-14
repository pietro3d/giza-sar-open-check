"""Funzioni comuni della prova del 6/12/2026 (banco K=1700). Importa il codice del 44 e del 42 senza modificarlo."""
import os, sys
os.environ.setdefault("SAR_K", "1700")
sys.path.insert(0, "/home/pietro/giza_sar_per_codex/44_linea_manu_20261203/prog")
from comune import *
from scipy import ndimage, stats
import analisi as an
import sagome as sg
import filtri

Q46 = Path(__file__).resolve().parent.parent
Q44, Q45 = QUI, QUI.parent / "45_banco_2hz_20261204"
Z = sg.Z                                   # 0,25 ... 149,75 m, passo 0,5 (300 quote)
W = 1300
BA = (0.10, 0.30)
TRACK = (1, 10)
PS = (1, 5, 10)


def varianti(s, b):
    """Da punteggio e b/a per finestra (posizioni, quote, finestre) a tutte le mappe: chiave (ba, track, p). Stessa logica di filtri.mappe, S e M aperti,
    settore tutto: finestre con punteggio > 0 e b/a > soglia; Track = T partenze consecutive alla stessa quota; P = P posizioni contigue accese alla stessa quota."""
    out = {("aperta",): np.maximum(s, 0).max(axis=2).astype(np.float32)}
    pos = s > 0
    for ba in BA:
        amm = pos & (b > ba)
        for t in TRACK:
            vivo = filtri.apertura(amm, t, 2) if t > 1 else amm
            val = np.max(s, axis=2, where=vivo, initial=0)
            for p in PS:
                tieni = filtri.apertura(val > 0, p, 0) if p > 1 else val > 0
                out[(ba, t, p)] = np.where(tieni, val, 0).astype(np.float32)
    return out


def rettangoli(m, zmax, larg=13):
    """Massa (somma dei punteggi) e numero di celle accese in ogni finestra di `larg` posizioni, quote fino a zmax. Restituisce (massa, celle)."""
    n = Z <= zmax
    a = m[:, :n.sum()] if m.shape[1] >= n.sum() else m
    mass = np.convolve(a.sum(axis=1), np.ones(larg), mode="valid")
    cel = np.convolve((a > 0).sum(axis=1), np.ones(larg), mode="valid")
    return mass, cel


def striscia(m, p0, zmax, larg=13):
    """Rango della finestra che parte da p0: quante delle altre finestre fanno uguale o meglio (massa e celle accese)."""
    mass, cel = rettangoli(m, zmax, larg)
    r = {"massa": float(mass[p0]), "celle": int(cel[p0]), "su": len(mass) - 1,
         "massa_uguali_o_meglio": int((np.delete(mass, p0) >= mass[p0]).sum()) if mass[p0] > 0 else len(mass) - 1,
         "celle_uguali_o_meglio": int((np.delete(cel, p0) >= cel[p0]).sum()) if cel[p0] > 0 else len(cel) - 1,
         "finestra_con_piu_massa": int(np.argmax(mass)), "massa_massima": float(mass.max())}
    return r


def componenti(m, zmax=100., n=5):
    """Componenti connesse (4 vicini) delle celle accese, quote fino a zmax: le n con più massa. P0-P1 posizioni, z0-z1 quote (m, centri di cella)."""
    a = m[:, Z <= zmax]
    lab, k = ndimage.label(a > 0)
    if k == 0:
        return {"n_componenti": 0, "prime": []}
    idx = np.arange(1, k + 1)
    massa = ndimage.sum(a, lab, idx); area = ndimage.sum(np.ones_like(a), lab, idx)
    sl = ndimage.find_objects(lab)
    ordine = np.argsort(-massa)[:n]
    prime = [{"massa": float(massa[i]), "celle": int(area[i]), "P": [int(sl[i][0].start), int(sl[i][0].stop - 1)],
              "z": [float(Z[sl[i][1].start]), float(Z[sl[i][1].stop - 1])]} for i in ordine]
    return {"n_componenti": int(k), "prime": prime}


def componente_su(m, p0, p1, zmax=100.):
    """La componente più massiccia che ha almeno 1 cella fra le posizioni p0 e p1 (inclusi)."""
    a = m[:, Z <= zmax]
    lab, k = ndimage.label(a > 0)
    ids = np.unique(lab[p0:p1 + 1][lab[p0:p1 + 1] > 0])
    if len(ids) == 0:
        return None
    massa = ndimage.sum(a, lab, ids); i = ids[int(np.argmax(massa))]
    cc = np.argwhere(lab == i)
    return {"massa": float(massa.max()), "celle": int(len(cc)), "P": [int(cc[:, 0].min()), int(cc[:, 0].max())],
            "z": [float(Z[cc[:, 1].min()]), float(Z[cc[:, 1].max()])]}


def rho(a, b, zmin=None, zmax=100.):
    v = (Z[:a.shape[1]] <= zmax) if zmin is None else (Z[:a.shape[1]] >= zmin) & (Z[:a.shape[1]] <= zmax)
    return float(stats.spearmanr(a[:, v].ravel(), b[:, v].ravel()).statistic)


def carica_mappa_diretta(lavoro, fianco, w):
    """Mappa a filtri aperti del 3 dicembre (banco a 1 Hz, K=3360, 2 componenti) dal file del 44, qualunque sia SAR_K."""
    with np.load(Q44 / "mappe" / f"K3360_{lavoro}_nominale_{fianco}_ar_W{w}.npz") as f:
        return f["aperta"].astype(float)
