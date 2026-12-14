"""Fit tomografico vettoriale e filtro di persistenza spaziale."""

from __future__ import annotations

import ctypes
from functools import lru_cache
import os
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from scipy import ndimage


@lru_cache(maxsize=1)
def _motore():
    """Compila il ciclo sulle finestre in una directory temporanea privata."""
    sorgente = Path(__file__).resolve().with_name("fuoco_native.cpp")
    with tempfile.TemporaryDirectory(prefix="sar_v19_fuoco_") as directory:
        libreria = Path(directory) / "fuoco.so"
        subprocess.run(
            [os.environ.get("CXX", "c++"), "-O3", "-std=c++17", "-shared", "-fPIC",
             str(sorgente), "-o", str(libreria)],
            check=True,
        )
        calcola = ctypes.CDLL(str(libreria)).fuoco_vettoriale
    vettore = np.ctypeslib.ndpointer(dtype=np.float64, ndim=1, flags="C_CONTIGUOUS")
    calcola.argtypes = [vettore, vettore, vettore, ctypes.c_size_t, ctypes.c_size_t,
                        ctypes.c_size_t, vettore]
    calcola.restype = None
    return calcola


def fuoco(q, kz, z, w):
    """Massimo R² aggiustato positivo per quota, su tutte le finestre contigue.

    q è la serie K×2 corretta dei fianchi. kz ha K numeri d'onda e z ha
    le profondità nominali positive. Il fit usa cos(kz*z) e sin(kz*z)
    senza intercetta, SST centrata per componente, n=2W e p=4. Il cancello
    b/a > 0,1 è applicato ai valori singolari dei coefficienti di ogni fit
    di profondità. Rango insufficiente, finestre non finite e R² aggiustati
    non positivi non contribuiscono al massimo. Celle prive di esiti valgono 0.
    """
    q = np.ascontiguousarray(q, dtype=np.float64)
    kz = np.ascontiguousarray(kz, dtype=np.float64)
    z = np.ascontiguousarray(z, dtype=np.float64)
    if q.ndim != 2 or q.shape[1] != 2 or kz.shape != (len(q),):
        raise ValueError("Attesi q di forma K×2 e kz di forma K")
    if z.ndim != 1 or not (np.isfinite(z) & (z > 0)).all():
        raise ValueError("La griglia delle profondità deve essere finita e positiva")
    if not isinstance(w, (int, np.integer)) or not 3 <= w <= len(q):
        raise ValueError("W deve essere un intero fra 3 e K")
    risultato = np.zeros_like(z)
    scala = np.max(np.abs(q), where=np.isfinite(q), initial=0.0)
    if z.size and scala > 0:
        # L'R² e il rapporto fra semiassi sono invarianti a un cambio di unità.
        _motore()((q / scala).ravel(), kz, z, len(q), len(z), w, risultato)
    return risultato


def _celle_positive(score):
    score = np.asarray(score, dtype=np.float64)
    if score.ndim != 2:
        raise ValueError("Attesa una matrice posizione × profondità")
    return score, np.isfinite(score) & (score > 0)


def supporto(score, p=8):
    """Conserva le sequenze di almeno P posizioni positive alla stessa quota."""
    valori, valide = _celle_positive(score)
    if not isinstance(p, (int, np.integer)) or p < 1:
        raise ValueError("P deve essere un intero positivo")
    if p > len(valori) or not valori.size:
        return np.zeros_like(valori)
    mantenute = ndimage.binary_opening(valide, structure=np.ones((p, 1), dtype=bool))
    return np.where(mantenute, valori, 0.0)


def componenti(score):
    """Conta le componenti positive 4-connesse, con estremi inclusivi in celle."""
    valori, positive = _celle_positive(score)
    etichette, numero = ndimage.label(positive)
    if numero == 0:
        return {"numero": 0, "componenti": []}
    numerosita = np.bincount(etichette[positive], minlength=numero + 1)
    massimi = np.zeros(numero + 1)
    np.maximum.at(massimi, etichette[positive], valori[positive])
    elenco = []
    for indice, (pos, prof) in enumerate(ndimage.find_objects(etichette), start=1):
        elenco.append({
            "posizione_inizio": pos.start,
            "posizione_fine": pos.stop - 1,
            "profondita_inizio": prof.start,
            "profondita_fine": prof.stop - 1,
            "larghezza_posizioni": pos.stop - pos.start,
            "celle": int(numerosita[indice]),
            "massimo_r2": float(massimi[indice]),
        })
    return {"numero": int(numero), "componenti": elenco}
