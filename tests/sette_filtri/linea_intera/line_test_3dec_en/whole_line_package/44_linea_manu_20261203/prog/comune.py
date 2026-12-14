"""Percorsi e geometria comuni alla prova sulla linea GCF5-GCF6 di Seyfzadeh (3/12/2026).
Non scrive niente nelle cartelle 42 e 43: le usa solo come libreria (stesso codice della prova del 1/12)."""
import os, sys
from pathlib import Path
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.dont_write_bytecode = True
QUI = Path(__file__).resolve().parent.parent                      # 44_linea_manu_20261203
R42 = QUI.parent / "42_sette_filtri_20261201"
sys.path[:0] = [str(R42), str(R42 / "replica")]
os.chdir(R42 / "replica")
import numpy as np
import scene
from scene import Scena

# Dati di Seyfzadeh (filo YouTube, 30/11/2026): estremi della linea, quote ellissoidiche e pixel X50.
GCF5 = dict(lat=29.97589267, lon=31.13380073, hae=75.855, azimut=40164, range=14140)
GCF6 = dict(lat=29.97554280, lon=31.13527728, hae=61.905, azimut=40359, range=13381)
LUNGHEZZA = 147.685                                               # metri, sua
NPOS = 149                                                        # P0..P148, 1 posizione per metro
# Prova a vuoto del codice (prima del sigillo) su una linea finta: SAR_PROVA=1 e SAR_RADICE=cartella di scarto.
PROVA = os.environ.get("SAR_PROVA") == "1"
RADICE = Path(os.environ["SAR_RADICE"]) if PROVA else QUI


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
