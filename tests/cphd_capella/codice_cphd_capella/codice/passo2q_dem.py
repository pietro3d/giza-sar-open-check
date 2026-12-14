"""Passo 2q: quale correzione troposferica e' giusta? Controllo indipendente con le quote del terreno.

La deriva in azimut fra inizio e fine ripresa (passo2l) vale D0 + 0,0290 * h, con h la quota del terreno sopra il piano
di retroproiezione (passo2p) e D0 la parte dovuta alla troposfera non corretta:
  ipotesi H2 (il riferimento del grezzo e' puramente geometrico, serve il ritardo intero):    D0 = +1,491 m
  ipotesi H1 (il riferimento contiene gia' il ritardo costante, serve solo la parte variabile): D0 = +0,805 m
Le quote vengono dal DEM Copernicus GLO-30 (quote sul geoide EGM2008) piu' l'ondulazione EGM2008 (griglia PROJ).
Il contenuto di un punto del piano viene da un punto del terreno spostato di +1,2536 * h lontano dal radar (passo2p).
Nessun dato della piramide di Cheope viene toccato.
"""
import sys, os, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from comune import *
from slcgeo import AX, UP, SCP
from tiff_min import Tiff

DEM = Tiff("/mnt/d/giza_sar_dati/dem_copernicus/cop30_N29_E031.tif")
GEO = Tiff("/mnt/d/giza_sar_dati/geoide_proj/us_nga_egm08_25.tif")
K_LAY, K_DER = 1.2536, 0.0290


def ecef_to_geod(p):
    p = np.atleast_2d(p); x, y, z = p[:, 0], p[:, 1], p[:, 2]
    lon = np.arctan2(y, x); r = np.hypot(x, y); lat = np.arctan2(z, r * (1 - E2))
    for _ in range(6):
        n = A_WGS / np.sqrt(1 - E2 * np.sin(lat) ** 2)
        h = r / np.cos(lat) - n
        lat = np.arctan2(z, r * (1 - E2 * n / (n + h)))
    return np.degrees(lat), np.degrees(lon), h


def hae_terreno(p):
    la, lo, _ = ecef_to_geod(p)
    return DEM.valore(la, lo) + GEO.valore(la, lo)


e_az = AX[0] - (AX[0] @ UP) * UP; e_az /= np.linalg.norm(e_az)
e_gr = AX[1] - (AX[1] @ UP) * UP; e_gr /= np.linalg.norm(e_gr)

# controlli: l'inversa geodetica, il geoide, i due punti di riferimento di Capella
la, lo, h = ecef_to_geod(geodetic_to_ecef(LAT0, LON0, HAE0)[None])
print("inversa geodetica su Cheope:", la[0] - LAT0, lo[0] - LON0, h[0] - HAE0)
print("geoide EGM2008 a Cheope:", float(GEO.valore(LAT0, LON0)), "m")
for nome, p in (("SRP del grezzo", SRP_ECF), ("SCP della SLC", SCP)):
    la, lo, h = ecef_to_geod(p[None])
    print(f"{nome}: lat {la[0]:.6f} lon {lo[0]:.6f} quota nel file {h[0]:.2f} m, terreno dal DEM {hae_terreno(p[None])[0]:.2f} m sull'ellissoide")

meta = json.load(open(f"{DERIVATI}/tile_1004_meta.json"))["tiles_enu"]
a = np.arange(-60, 61, 10.0); aa, gg = np.meshgrid(a, a, indexing="ij")
ris = {}
print(f"\n{'tassello':14s} {'h media':>8s} {'mediana':>8s} {'sigma':>6s} {'min':>6s} {'max':>6s} | deriva c  | h da H2  h da H1")
for nome in ("nordovest", "sudest", "pianoro_ovest", "cim_ovest", "cim_est", "srp"):
    c = enu_to_ecef(np.array(meta[nome]))
    c = np.asarray(c).reshape(3)
    piano = ecef_to_geod(c[None])[2][0]
    P = c + aa.ravel()[:, None] * e_az + gg.ravel()[:, None] * e_gr
    h = np.zeros(len(P))
    for _ in range(8):
        h = hae_terreno(P + (K_LAY * h)[:, None] * e_gr) - piano
    f = f"{DERIVATI}/deriva_{nome}_q0_df0_c.json"
    d = json.load(open(f))["amp"]["az_m"]
    ris[nome] = dict(piano=piano, h=float(h.mean()), mediana=float(np.median(h)), sigma=float(h.std()), deriva_c=d)
    print(f"{nome:14s} {h.mean():+8.2f} {np.median(h):+8.2f} {h.std():6.2f} {h.min():+6.1f} {h.max():+6.1f} | {d:+8.3f}  | {(d - 1.491) / K_DER:+7.1f} {(d - 0.805) / K_DER:+7.1f}")

for esclusi in ((), ("srp",)):
    nomi = [n for n in ris if n not in esclusi]
    x = np.array([ris[n]["h"] for n in nomi]); y = np.array([ris[n]["deriva_c"] for n in nomi])
    A = np.vstack([x, np.ones_like(x)]).T
    (m, q), res, *_ = np.linalg.lstsq(A, y, rcond=None)
    r = y - A @ [m, q]; s = np.sqrt((r ** 2).sum() / (len(x) - 2))
    cov = s ** 2 * np.linalg.inv(A.T @ A)
    q_fix = (y - K_DER * x)
    print(f"\nretta deriva = m*h + D0, tasselli {nomi}:")
    print(f"  m = {m:+.4f} +- {np.sqrt(cov[0, 0]):.4f} m/m (atteso {K_DER});  D0 = {q:+.3f} +- {np.sqrt(cov[1, 1]):.3f} m;  scarto {s:.3f} m")
    print(f"  con pendenza fissata a {K_DER}: D0 = {q_fix.mean():+.3f} +- {q_fix.std(ddof=1) / np.sqrt(len(x)):.3f} m (singoli: {np.round(q_fix, 3)})")
    print(f"  H2 prevede +1,491, H1 prevede +0,805")
json.dump(ris, open(f"{DERIVATI}/dem_tasselli.json", "w"), indent=1)
