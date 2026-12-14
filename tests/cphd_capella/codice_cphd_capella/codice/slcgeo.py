"""Geometria della SLC Capella del 4/10/2024: da punto a (riga, colonna) e ritorno su un piano orizzontale."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from comune import *

META = json.load(open("/home/pietro/sar/data/meta_1004.json"))
G = META["collect"]["image"]["image_geometry"]
SCP = np.array(G["scene_reference_point_ecef"])
SCP_RC = np.array(G["scene_reference_point_row_col"], float)[::-1]     # (riga, colonna) della matrice
AX = np.array([G["col_direction"], G["row_direction"]])                # asse delle righe (azimut), asse delle colonne (distanza)
SP = np.array([G["col_sample_spacing"], G["row_sample_spacing"]])
NORMAL = np.array(G["slant_plane_normal"])
UP = np.array(G["ground_plane_normal"])                                # verticale locale all'SCP


def ecef_to_rc(p):
    return (np.atleast_2d(p) - SCP) @ AX.T / SP + SCP_RC


def enu_to_rc(p):
    return ecef_to_rc(enu_to_ecef(p))


def rc_to_ecef(r, c, up, quota=0.0):
    """Punto del piano orizzontale (normale up) a 'quota' metri sopra l'SCP che cade nel pixel (r, c)."""
    r = np.asarray(r, float); c = np.asarray(c, float)
    v = (r - SCP_RC[0])[..., None] * SP[0] * AX[0] + (c - SCP_RC[1])[..., None] * SP[1] * AX[1]
    s = (quota - v @ up) / (NORMAL @ up)
    return SCP + v + s[..., None] * NORMAL
