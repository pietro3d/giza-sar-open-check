"""Passo 2r (a): dove cadono nella SLC i centri dei tasselli di terreno alla quota vera (DEM Copernicus + geoide),
e quale quota passare al passo 2h. Quota = altezza sopra l'SCP lungo UP, come la intende rc_to_ecef."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from comune import *
from slcgeo import *

D = json.load(open(f"{DERIVATI}/dem_tasselli.json"))
M = json.load(open(f"{DERIVATI}/tile_1004_meta.json"))["tiles_enu"]
for n in sys.argv[1:]:
    e = np.array(M[n], float); h = D[n]["mediana"]
    p = enu_to_ecef(e + np.array([0, 0, h]))[0]
    rc = ecef_to_rc(p)[0]
    q = float((p - SCP) @ UP)
    back = rc_to_ecef(np.rint(rc[0]), np.rint(rc[1]), UP, q)
    print(f"{n}: h mediana {h:+.2f} (media {D[n]['h']:+.2f}, sigma {D[n]['sigma']:.2f}); riga {rc[0]:.1f} colonna {rc[1]:.1f}; quota sopra SCP {q:+.2f} m; ritorno {np.linalg.norm(back - p):.3f} m")
