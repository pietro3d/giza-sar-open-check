"""I 7 filtri di Seyfzadeh sul fit a finestre (definizioni in PROTOCOLLO.md)."""
import ctypes
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
_lib = ctypes.CDLL(str(HERE / "lib" / "finestre.so")).fuoco_finestre
_v = np.ctypeslib.ndpointer(dtype=np.float64, ndim=1, flags="C_CONTIGUOUS")
_f = np.ctypeslib.ndpointer(dtype=np.float32, ndim=1, flags="C_CONTIGUOUS")
_lib.argtypes = [_v, _v, _v, ctypes.c_size_t, ctypes.c_size_t, ctypes.c_size_t, _f, _f]
_lib.restype = None

BA = (0.10, 0.20, 0.30, 0.40, 0.50, 0.60)
TRACK = (1, 10, 50)
SETTORI = ("tutto", "centrale", "fianchi")
SP = (("aperto", 1), ("aperto", 3), ("aperto", 8), ("stesso", 3), ("stesso", 8))
MODI = {"aperto": (0., np.inf), "M>=1": (1., np.inf), "1-6": (1., 6.), "1-10": (1., 10.)}


def finestre(q, kz, z, w):
    """Punteggio e b/a di ogni finestra: array (nz, K-W+1) float32 per una posizione."""
    q = np.ascontiguousarray(q, dtype=np.float64)
    if not (np.isfinite(q).all() and np.isfinite(kz).all()):
        raise ValueError("vettori o numeri d'onda non finiti")
    scala = np.abs(q).max()
    n = len(q) - w + 1
    p = np.empty(len(z) * n, np.float32); b = np.empty(len(z) * n, np.float32)
    _lib((q / scala).ravel(), np.ascontiguousarray(kz, dtype=np.float64), np.ascontiguousarray(z, dtype=np.float64),
         len(q), len(z), w, p, b)
    return p.reshape(len(z), n), b.reshape(len(z), n)


def linea(q, kz, z, w):
    """q (K, posizioni, 2), kz (posizioni, K) -> punteggi e b/a (posizioni, nz, K-W+1)."""
    coppie = [finestre(q[:, i], kz[i], z, w) for i in range(q.shape[1])]
    return np.stack([c[0] for c in coppie]), np.stack([c[1] for c in coppie])


def apertura(valido, n, asse):
    """Tiene solo i tratti di almeno n elementi veri consecutivi lungo l'asse."""
    if n <= 1:
        return valido
    v = np.moveaxis(valido, asse, -1)
    if v.shape[-1] < n:
        return np.zeros_like(valido)
    c = np.cumsum(v, axis=-1, dtype=np.int32)
    c = np.concatenate([np.zeros((*c.shape[:-1], 1), np.int32), c], axis=-1)
    pieno = (c[..., n:] - c[..., :-n]) == n                      # tratto [i, i+n) tutto vero
    d = np.cumsum(pieno, axis=-1, dtype=np.int32)
    d = np.concatenate([np.zeros((*d.shape[:-1], 1), np.int32), d], axis=-1)
    m = pieno.shape[-1]
    i = np.arange(v.shape[-1])
    a, b = np.clip(i - n + 1, 0, m), np.clip(i + 1, 0, m)        # tratti che coprono l'elemento i
    return np.moveaxis((d[..., b] - d[..., a]) > 0, -1, asse)


def maschera_settore(nome, k, w):
    """Finestre ammesse per partenza. Centrale: finestra tutta dentro i 3/5 centrali del banco."""
    s = np.arange(k - w + 1)
    dentro = (s >= np.ceil(k / 5)) & (s + w <= np.floor(4 * k / 5))
    return {"tutto": np.ones(len(s), bool), "centrale": dentro, "fianchi": ~dentro}[nome]


def mappe(punteggio, ba, k, w):
    """Tutte le combinazioni di b/a, Track, settore, S e P. Restituisce {(ba, T, settore, S, P): mappa}."""
    esito = {}
    positivo = punteggio > 0
    for soglia in BA:
        base = positivo & (ba > soglia)
        for settore in SETTORI:
            amm = base & maschera_settore(settore, k, w)[None, None, :]
            for t in TRACK:
                vivo = apertura(amm, t, 2)                         # Track: T partenze consecutive alla stessa quota
                val = np.where(vivo, punteggio, 0).max(axis=2)     # il punteggio più alto prende tutto
                for p in (1, 3, 8):
                    tieni = apertura(val > 0, p, 0)                # P posizioni contigue accese alla stessa quota
                    esito[soglia, t, settore, "aperto", p] = np.where(tieni, val, 0).astype(np.float32)
                for p in (3, 8):
                    stesso = apertura(vivo, p, 0)                  # S: le P posizioni condividono la stessa partenza
                    esito[soglia, t, settore, "stesso", p] = np.where(stesso, punteggio, 0).max(axis=2).astype(np.float32)
    return esito


def modo(kz, z, w):
    """Cicli che il modello compie in una finestra di W coppie alla quota z: (posizioni, nz)."""
    passo = np.abs(np.diff(kz, axis=1)).mean(axis=1)               # radianti per metro per coppia
    return (passo[:, None] * z[None, :]) * w / (2 * np.pi)
