"""Immagine SLC X50 (ampiezza) con la linea GCF5-GCF6, i riquadri dei fianchi, le strade di OpenStreetMap proiettate con le quote
Copernicus GLO-30 + EGM2008, e le traslazioni candidate per la linea di controllo. Solo per scegliere dove mettere il controllo."""
import json, sys
import numpy as np, rasterio
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from comune import *

S = Scena("X50")
A0, A1 = 36800, 40800
amp = np.abs(S.leggi(np.array([A0, 12800]), np.array([A1, 14336])))**2          # (azimut, range)
fa, fr = 4, 3
p = amp[:amp.shape[0]//fa*fa, :amp.shape[1]//fr*fr].reshape(amp.shape[0]//fa, fa, amp.shape[1]//fr, fr).mean(axis=(1, 3))
db = 10*np.log10(p + 1e-9)
G = "/mnt/d/giza_sar_dati/geoide_proj/us_nga_egm08_25.tif"; D = "/mnt/d/giza_sar_dati/dem_copernicus/cop30_N29_E031.tif"
gd, dd = rasterio.open(G), rasterio.open(D)
def quota(lon, lat):
    return float(next(dd.sample([(lon, lat)]))[0]) + float(next(gd.sample([(lon, lat)]))[0])
fig, ax = plt.subplots(figsize=(22, 9.5))
ax.imshow(db.T, cmap="gray", vmin=np.percentile(db, 2), vmax=np.percentile(db, 99.6), extent=[A0, A0+p.shape[0]*fa, 12800+p.shape[1]*fr, 12800],
          aspect=(fa*S.passo[0])/(fr*S.passo[1])*fr/fa, interpolation="nearest")
osm = json.load(open(QUI / "fig/osm_strade_20261203.json"))
for w in osm["elements"]:
    t = w.get("tags", {}); g = w.get("geometry", [])
    if not g: continue
    if "highway" in t:
        col = "#00e5ff" if t["highway"] in ("service", "residential") else "#39d353"
    elif t.get("name:en") or t.get("name"):
        col = "#ffb000"
    else:
        continue
    pts = np.array([scene.enu(q["lat"], q["lon"], quota(q["lon"], q["lat"])) for q in g])
    px = S.proietta(pts)
    ok = (px[:, 0] > A0) & (px[:, 0] < A1) & (px[:, 1] > 12800) & (px[:, 1] < 14336)
    if ok.sum() < 2: continue
    ax.plot(px[:, 0], px[:, 1], color=col, lw=1.0, alpha=.9)
    nome = t.get("name:en") or t.get("name")
    if nome:
        i = np.flatnonzero(ok)[len(np.flatnonzero(ok))//2]
        ax.annotate(nome[:30], px[i], color=col, fontsize=7)
t = np.arange(NPOS, dtype=float)
L = pixel_linea(t)
ax.plot(L[:, 0], L[:, 1], color="#ff00ff", lw=1.5)
ax.plot(L[131:144, 0], L[131:144, 1], color="#ff00ff", lw=4)
for i in (0, 25, 50, 75, 100, 125, 148):
    ax.annotate(f"P{i}", L[i], color="#ff00ff", fontsize=8, xytext=(4, 0), textcoords="offset points")
for d in [int(x) for x in sys.argv[1:]]:
    ax.plot(L[:, 0] - d, L[:, 1], color="#ffee00", lw=1.2, ls="--")
    ax.annotate(f"-{d} px ({d*S.passo[0]:.0f} m)", (L[0, 0]-d, L[0, 1]), color="#ffee00", fontsize=8, xytext=(3, 8), textcoords="offset points")
ax.set_xlim(A0, A1); ax.set_ylim(14336, 12800)
ax.set_xlabel("colonna del TIFF = azimut (il nord è a sinistra)"); ax.set_ylabel("riga del TIFF = range")
ax.set_title("ICEYE X50: linea GCF5-GCF6 (magenta), strade OSM (azzurro = carrabili, verde = sentieri), monumenti con nome (arancio), traslazioni candidate del controllo (giallo)", fontsize=10)
ax.grid(color="white", alpha=.15, lw=.4)
out = QUI / "fig/slc_scelta_controllo.png"
fig.savefig(out, dpi=85, bbox_inches="tight"); print("ok", out, db.shape)
