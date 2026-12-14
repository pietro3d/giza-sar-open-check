"""Passo 2u (b): quanto sposta, sul piano di Petrie della faccia ovest, lo 0,52% di scala in azimut della SLC (paragrafo 5).

Solo geometria (slcgeo.py), nessun campione del segnale. Per un punto della faccia ovest si prende la sua (riga, colonna),
si sposta la riga di 0,005208 x (riga - riga del centro scena), nei due versi, e si riporta il pixel sul piano di Petrie
lungo la normale al piano obliquo, come fa passo2t_bordi.py. Stampa lo spostamento apparente in nord e in z, e quello
che ne viene per i tre bordi misurati in bordi_ovest.log: base (z), spigolo sud-ovest (-nord - lato), nord-ovest (nord - lato).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from comune import *
from slcgeo import *

H, APEX = 230.35 / 2, 146.6
K = APEX / H; NN = np.hypot(K, 1.0)
nu = (np.array([-K, 0, 1]) / NN) @ BASIS
C0 = K * H / NN
SCALA = 0.005208


def sul_piano(rc):
    w = (rc[:, 0] - SCP_RC[0])[:, None] * SP[0] * AX[0] + (rc[:, 1] - SCP_RC[1])[:, None] * SP[1] * AX[1]
    s = (C0 - (SCP + w - ORIGIN) @ nu) / (NORMAL @ nu)
    return ecef_to_enu(SCP + w + s[:, None] * NORMAL)


print(f"centro scena (riga, colonna) {SCP_RC[0]:.1f} {SCP_RC[1]:.1f}")
print("   nord     z   riga-centro  spost. righe |  verso +: dnord    dz   base(dz)  sud-ovest  nord-ovest |  verso -: dnord    dz   sud-ovest  nord-ovest")
for z in (5.0, 30.0, 60.0, 100.0):
    lato = H - z / K
    for n in (-lato, -lato / 2, 0.0, lato / 2, lato):
        p = np.array([[-H + z / K, n, z]])
        rc = enu_to_rc(p)
        x0 = sul_piano(rc)[0]
        assert abs(x0[1] - n) < 1e-3 and abs(x0[2] - z) < 1e-3, x0
        dr = SCALA * (rc[0, 0] - SCP_RC[0])
        out = []
        for sg in (+1, -1):
            x1 = sul_piano(rc + np.array([[sg * dr, 0.0]]))[0]
            dn, dz = x1[1] - n, x1[2] - z
            out.append((dn, dz, -dn + dz / K, dn + dz / K))
        a, b = out
        print(f" {n:+7.1f} {z:5.0f}   {rc[0, 0] - SCP_RC[0]:+9.0f}   {dr:+8.1f}    |        {a[0]:+6.2f} {a[1]:+6.2f}  {a[1]:+6.2f}    {a[2]:+6.2f}     {a[3]:+6.2f}   |        {b[0]:+6.2f} {b[1]:+6.2f}   {b[2]:+6.2f}     {b[3]:+6.2f}")
