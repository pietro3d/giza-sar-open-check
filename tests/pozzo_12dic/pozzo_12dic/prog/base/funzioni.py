import numpy as np
import scene
from scipy.signal import ZoomFFT
GCF5 = dict(lat=29.97589267, lon=31.13380073, hae=75.855, azimut=40164, range=14140)
GCF6 = dict(lat=29.97554280, lon=31.13527728, hae=61.905, azimut=40359, range=13381)
LUNGHEZZA = 147.685                                               # metri, sua
NPOS = 149                                                        # P0..P148, 1 posizione per metro
def punti_enu(t):
    """Punti a t metri da GCF5 lungo la linea, quota interpolata linearmente fra le 2 quote ellissoidiche."""
    a = np.array(scene.enu(GCF5["lat"], GCF5["lon"], GCF5["hae"]))
    b = np.array(scene.enu(GCF6["lat"], GCF6["lon"], GCF6["hae"]))
    return a + np.asarray(t, float)[:, None] / LUNGHEZZA * (b - a)

def pixel_linea(t):
    """Posizioni in pixel (azimut, range), interpolate linearmente fra i SUOI pixel degli estremi."""
    a = np.array([GCF5["azimut"], GCF5["range"]], float)
    b = np.array([GCF6["azimut"], GCF6["range"]], float)
    return a + np.asarray(t, float)[:, None] / LUNGHEZZA * (b - a)
N_RIF=10
def riquadri(scena, scarto):
    """Centri interi (azimut, range) di tutti i riquadri del lavoro, per gruppo."""
    t = np.arange(NPOS, dtype=float)
    centro = np.rint(pixel_linea(t)).astype(int)                                      # (149, 2)
    f3 = centro[None] + np.array([[-40, 0], [40, 0]])[:, None, :]                       # (2, 149, 2): nord, sud
    tf = np.linspace(0, NPOS - 1, N_RIF)
    e = punti_enu(tf)
    d = punti_enu([float(NPOS - 1)])[0] - punti_enu([0.])[0]
    d[2] = 0; d /= np.linalg.norm(d)
    perp = np.array([-d[1], d[0], 0.])                                                # a sinistra andando da GCF5 a GCF6 = nord
    base = pixel_linea(tf)
    # F1: 2 parallele a ±5 m al suolo. Lo scarto in pixel si prende dalla proiezione dei punti spostati e si somma ai SUOI pixel.
    f1 = np.stack([np.rint(base + scena.proietta(e + s * 5.0 * perp) - scena.proietta(e)).astype(int) for s in (+1, -1)])   # (2, 10, 2)
    f2 = np.stack([np.rint(base).astype(int) + np.array([s * 42, 0]) for s in (-1, +1)])                                   # (2, 10, 2)
    g = {"centro": centro, "f3": f3, "f1": f1, "f2": f2}
    return {k: v + np.array([scarto, 0]) for k, v in g.items()}
def spettro_1hz(slc, frequenze, prf):
    zoom = ZoomFFT(len(slc), (frequenze[0], frequenze[-1]+1), m=len(frequenze), fs=prf)
    spettro = np.empty((len(frequenze), slc.shape[1]), complex)
    for i in range(0, slc.shape[1], 16):
        spettro[:, i:i+16] = zoom(slc[:, i:i+16], axis=0)
    bin_test = np.array([0, len(frequenze)//2, len(frequenze)-1])
    colonne = [0, slc.shape[1]//2, slc.shape[1]-1]
    funzioni = np.exp(-2j*np.pi*frequenze[bin_test, None]*np.arange(len(slc))/prf)
    diretto = funzioni @ slc[:, colonne]
    errore = float(np.linalg.norm(spettro[np.ix_(bin_test, colonne)] - diretto)/np.linalg.norm(diretto))
    if not errore < 2e-8:
        raise ValueError(f"DFT a 1 Hz, errore relativo {errore}")
    return spettro, errore
def rumore(spettro, seed=4):
    rng = np.random.default_rng(seed)
    fase = rng.uniform(-np.pi, np.pi, spettro.shape)
    return np.abs(spettro)*np.exp(1j*fase)
def geometric_median(points, iterations=100):
    """points (..., m, 2) -> (..., 2), Weiszfeld."""
    estimate = points.mean(axis=-2)
    for _ in range(iterations):
        distance = np.linalg.norm(points - estimate[..., None, :], axis=-1)
        weights = 1.0 / np.maximum(distance, 1e-12)
        estimate = (weights[..., None] * points).sum(axis=-2) / weights.sum(axis=-1)[..., None]
    return estimate
