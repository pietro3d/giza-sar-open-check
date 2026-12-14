"""Statistiche della sagoma a 3 livelli e della luminosità di lato (definizioni in PROTOCOLLO.md, scritte prima del calcolo).
Le mappe sono array (posizioni, quote): 149 posizioni P0..P148, quote Z = 0,25 ... 149,75 m a passo 0,5."""
import numpy as np
from scipy import stats

Z = np.arange(.25, 150.01, .5)
# Sagome: ((P iniziale, P finale inclusi), (quota alta, quota bassa in metri))
SAGOME = {
    "A": [((137, 143), (5.3, 8.2)), ((134, 143), (19.3, 22.1)), ((131, 143), (28.2, 33.5))],     # come disegnata da lui sulla figura X50
    "B": [((137, 143), (9.4, 11.9)), ((134, 143), (23.2, 26.0)), ((131, 143), (32.4, 34.7))],    # come disegnata sulle figure X33
    "C": [((137, 143), (6.97, 9.62)), ((134, 144), (20.75, 23.55)), ((131, 142), (29.77, 34.27))],  # modello, quote dal pavimento del passaggio
}
DZ = np.round(np.arange(-5.0, 115.01, 0.5), 2)        # traslazioni in quota che tengono i 3 livelli dentro la mappa
ESCLUSO_Z, ESCLUSO_P = 3.0, 7                          # traslazioni troppo vicine alla nominale, fuori dai confronti
SOGLIA = 0.025                                         # 2 statistiche primarie (quota, quota a posizione libera): 2,5% ciascuna


def normalizza(t):
    """Rango percentile di ogni cella fra le posizioni della stessa quota (toglie le fasce che corrono su tutta la linea)."""
    return (stats.rankdata(t, axis=0) - 0.5) / t.shape[0]


def sagoma(t, livelli, dp=0, dz=0.0, zlim=None):
    """Media delle 3 medie di livello con la sagoma traslata di dp posizioni e dz metri. None se esce dalla mappa."""
    v = []
    for (p0, p1), (z0, z1) in livelli:
        a, b = p0 + dp, p1 + dp
        if a < 0 or b > t.shape[0] - 1 or z0 + dz < Z[0] - 0.25 or z1 + dz > (zlim or Z[-1] + 0.25):
            return None
        m = (Z >= z0 + dz - 1e-9) & (Z <= z1 + dz + 1e-9)
        v.append(t[a:b + 1][:, m].mean())
    return float(np.mean(v))


def posizione(t, zmax=35.0, zlim=None):
    """Colonna P131-143 fra 0 e zmax contro le altre 136 finestre da 13 posizioni."""
    col = t[:, Z <= zmax].mean(axis=1)
    fin = np.convolve(col, np.ones(13) / 13, mode="valid")
    return {"valore": float(fin[131]), "uguali_o_meglio": int((np.delete(fin, 131) >= fin[131]).sum()), "su": len(fin) - 1,
            "finestra_migliore_P": int(np.argmax(fin))}


def quota(t, livelli, zlim=None):
    """Sagoma alla posizione nominale contro la stessa sagoma traslata solo in quota."""
    a0 = sagoma(t, livelli, zlim=zlim)
    nulli = [sagoma(t, livelli, 0, dz, zlim) for dz in DZ if abs(dz) >= ESCLUSO_Z]
    nulli = [x for x in nulli if x is not None]
    return {"valore": a0, "uguali_o_meglio": int(sum(x >= a0 for x in nulli)), "su": len(nulli)}


def _dp_validi(t, livelli):
    return [dp for dp in range(-200, 201) if sagoma(t, livelli, dp, 0.0) is not None]


def quota_libera(t, livelli, zlim=None):
    """Massimo lungo la linea della sagoma alle quote nominali, contro il massimo lungo la linea alle quote traslate."""
    dps = _dp_validi(t, livelli)
    def massimo(dz):
        v = [sagoma(t, livelli, dp, dz, zlim) for dp in dps]
        if v[0] is None:
            return None, None
        i = int(np.argmax(v))
        return v[i], dps[i]
    b0, dp0 = massimo(0.0)
    nulli = [massimo(dz)[0] for dz in DZ if abs(dz) >= ESCLUSO_Z]
    nulli = [x for x in nulli if x is not None]
    return {"valore": b0, "dp_del_massimo": dp0, "uguali_o_meglio": int(sum(x >= b0 for x in nulli)), "su": len(nulli)}


def due_d(t, livelli, zlim=None):
    """Sagoma nominale contro tutte le traslazioni (posizione e quota) non vicine."""
    a0 = sagoma(t, livelli, zlim=zlim)
    dps = _dp_validi(t, livelli)
    nulli = [sagoma(t, livelli, dp, dz, zlim) for dp in dps for dz in DZ if not (abs(dp) < ESCLUSO_P and abs(dz) < ESCLUSO_Z)]
    nulli = np.array([x for x in nulli if x is not None])
    return {"valore": a0, "uguali_o_meglio": int((nulli >= a0).sum()), "su": len(nulli)}


def scala(t, livelli, gamme=np.round(np.arange(0.5, 2.001, 0.05), 2)):
    """Esplorativa: sagoma con le quote moltiplicate per gamma (posizione nominale), e rango lungo la linea a quella scala."""
    out = {}
    for g in gamme:
        liv = [(p, (z0 * g, z1 * g)) for p, (z0, z1) in livelli]
        if any(not ((Z >= z0 - 1e-9) & (Z <= z1 + 1e-9)).any() for _, (z0, z1) in liv):
            continue
        a0 = sagoma(t, liv)
        v = [sagoma(t, liv, dp, 0.0) for dp in _dp_validi(t, liv) if abs(dp) >= ESCLUSO_P]
        out[float(g)] = {"valore": a0, "uguali_o_meglio_lungo_la_linea": int(sum(x >= a0 for x in v)), "su": len(v)}
    return out


def tutte(t, livelli, normalizzata=True, zlim=None):
    """Le 4 statistiche della sagoma su una mappa. Con normalizzata=True la mappa passa prima per normalizza()."""
    m = normalizza(t) if normalizzata else t
    r = {"posizione": posizione(m), "quota": quota(m, livelli, zlim), "quota_libera": quota_libera(m, livelli, zlim), "due_d": due_d(m, livelli, zlim)}
    for k in ("quota", "quota_libera"):
        r[k]["riconosciuta"] = bool(r[k]["uguali_o_meglio"] / r[k]["su"] < SOGLIA)
    r["posizione"]["riconosciuta"] = bool(r["posizione"]["uguali_o_meglio"] / r["posizione"]["su"] < 0.05)
    r["riconosciuta"] = bool(r["quota"]["riconosciuta"] or r["quota_libera"]["riconosciuta"])
    return r


def spearman(t, l, zmin=8.0):
    v = Z[:t.shape[1]] >= zmin                      # la sua figura arriva a 100 m: 200 quote
    return float(stats.spearmanr(t[:, v].ravel(), l[:, v].ravel()).statistic)


def spearman_scorrimenti(t, l, zmin=8.0, minimo=8):
    """rho alla posizione giusta e con L fatta scorrere in modo circolare lungo la linea di almeno `minimo` posizioni."""
    n = t.shape[0]
    r0 = spearman(t, l, zmin)
    nulli = np.array([spearman(t, np.roll(l, s, axis=0), zmin) for s in range(minimo, n - minimo + 1)])
    return {"rho": r0, "uguali_o_meglio": int((nulli >= r0).sum()), "su": len(nulli), "nullo_medio": float(nulli.mean()),
            "nullo_max": float(nulli.max())}
