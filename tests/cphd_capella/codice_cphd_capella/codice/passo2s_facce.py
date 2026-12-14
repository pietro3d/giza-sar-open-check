"""Passo 2s (b): immagini di intensita' a piena apertura delle due facce illuminate di Cheope (ovest e sud),
retroproiettate sui piani di Petrie della geometria sigillata l'11/10 (semi-lato 115,175 m, apice 146,6 m, tronco a
138,5 m, facce ai punti cardinali, pavimento a 75,0 m sull'ellissoide).

Solo immagini: la somma su tutti i 32,87 s, cioe' la parte ferma di ogni punto. Nessuno spettro nel tempo lento,
niente fra 1,7 e 2,9 Hz (PROTOCOLLO.md).

Geometria (passo2s_geometria.py, 10/11): il satellite sta a sud-ovest, incidenza 38,6 gradi.
- OVEST: incidenza locale 29,9 gradi, rovesciata (la cima cade piu' vicina al radar della base), schiacciata: a riga
  costante la faccia intera sta in 87 colonne (una colonna = 2,26 m di faccia, 1,60 m di quota; una riga = 0,217 m).
  Griglia = i pixel (riga, colonna) della SLC, portati sul piano della faccia lungo la normale al piano obliquo.
- SUD: incidenza locale 38,0 gradi, quasi parallela alla normale al piano obliquo (0,2 gradi): nell'immagine diventa una
  linea. I punti lungo una striscia che sale in diagonale cadono nello stesso pixel e li separa solo la curvatura
  dell'apertura. Griglia = (riga della SLC, quota): per ogni quota, la linea orizzontale della faccia a quella quota.

'rientro' sposta il piano verso l'interno lungo la normale (il nucleo a gradoni sta dentro il piano di Petrie).

Modalita' aggiunte il 10/11 dopo le prime due immagini (PASSO2_CATENA.md, paragrafo 10):
- 'ovestL': stessi pixel per ogni rientro. L'insieme dei pixel lo fissa il piano di Petrie con margini larghi (15 m
  oltre gli spigoli, 64 m sotto la base, fin sopra l'apice); 'rientro' cambia solo il punto a cui ogni pixel viene
  messo a fuoco, lungo la normale al piano obliquo. Serve a misurare, pixel per pixel, a che profondita' sta chi riflette.
- 'suoloL': gli stessi pixel portati sul piano orizzontale a 'rientro' metri sopra il pavimento (qui il secondo
  argomento e' una quota, non un rientro). Serve a separare la faccia dal terreno che le cade addosso.
- 'sud' accetta il passo in quota come sesto argomento (predefinito 1,5 m).
Uso: passo2s_facce.py faccia rientro_m etichetta [processi] [correzioni] [passo_quota_sud]
"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from bp import *
from slcgeo import *

H, APEX, TOP = 230.35 / 2, 146.6, 138.5
K = APEX / H
NN = np.hypot(K, 1.0)
NU = {"ovest": np.array([-K, 0, 1]) / NN, "sud": np.array([0, -K, 1]) / NN}
C0 = K * H / NN                                  # nu . X = C0 sul piano di Petrie (X nel riferimento locale)
M_BORDO, Z_SOTTO, Z_SOPRA = 5.0, -4.0, 142.0     # margini oltre gli spigoli e sotto la base, per vedere dove finisce la faccia
DZ = 1.5                                         # passo in quota della griglia della faccia sud


def griglia_ovest(rientro):
    nu = NU["ovest"] @ BASIS
    v = np.array([[-H, -H, 0], [-H, H, 0], [0, 0, APEX]], float); v[:, 0] += 0  # vertici del triangolo fino all'apice
    rc = enu_to_rc(v)
    r0, r1 = int(np.floor(rc[:, 0].min())) - 160, int(np.ceil(rc[:, 0].max())) + 160
    c0, c1 = int(np.floor(rc[:, 1].min())) - 8, int(np.ceil(rc[:, 1].max())) + 12
    rr, cc = np.meshgrid(np.arange(r0, r1), np.arange(c0, c1), indexing="ij")
    w = (rr - SCP_RC[0])[..., None] * SP[0] * AX[0] + (cc - SCP_RC[1])[..., None] * SP[1] * AX[1]
    s = (C0 - rientro - (SCP + w - ORIGIN) @ nu) / (NORMAL @ nu)
    p = SCP + w + s[..., None] * NORMAL
    x = ecef_to_enu(p.reshape(-1, 3)).reshape(p.shape)
    ok = (x[..., 2] >= Z_SOTTO) & (x[..., 2] <= Z_SOPRA) & (np.abs(x[..., 1]) <= H - x[..., 2] / K + M_BORDO)
    return p, x, ok, dict(riga0=r0, colonna0=c0, assi="riga SLC, colonna SLC")


def griglia_sud(rientro):
    a, b = K / NN, 1.0 / NN
    z = np.arange(DZ / 2, TOP, DZ)
    v = np.array([[-H, -H, 0], [H, -H, 0], [0, 0, APEX]], float)
    rc = enu_to_rc(v)
    r0, r1 = int(np.floor(rc[:, 0].min())) - 160, int(np.ceil(rc[:, 0].max())) + 160
    rr, zz = np.meshgrid(np.arange(r0, r1).astype(float), z, indexing="ij")
    n = zz / K - H + rientro / a
    # riga(X) = A + e*ge + n*gn + z*gz
    g = (BASIS @ AX[0]) / SP[0]
    A = SCP_RC[0] + ((ORIGIN - SCP) @ AX[0]) / SP[0]
    e = (rr - A - n * g[1] - zz * g[2]) / g[0]
    x = np.stack([e, n, zz], axis=-1)
    p = enu_to_ecef(x.reshape(-1, 3)).reshape(x.shape)
    ok = np.abs(e) <= H - zz / K + M_BORDO
    return p, x, ok, dict(riga0=r0, quota0=float(z[0]), passo_quota=DZ, assi="riga SLC, quota")

L_BORDO, L_SOTTO, L_SOPRA = 15.0, -64.0, 165.0   # margini larghi (ovestL, suoloL)


def _pixel_larghi():
    """Pixel (riga, colonna) della SLC attorno alla faccia ovest, scelti sul piano di Petrie con margini larghi.
    Ritorna w (vettore nel piano obliquo dall'SCP), x0 (coordinate locali del punto sul piano di Petrie), ok, meta."""
    nu = NU["ovest"] @ BASIS
    b = H + L_BORDO
    v = np.array([[-H + z_ / K, s_ * (max(H - max(z_, 0.0) / K, 0.0) + L_BORDO), z_]
                  for z_ in (L_SOTTO, 0.0, APEX, L_SOPRA) for s_ in (-1, 1)], float)
    rc = enu_to_rc(v)
    r0, r1 = int(np.floor(rc[:, 0].min())) - 3, int(np.ceil(rc[:, 0].max())) + 4
    c0, c1 = int(np.floor(rc[:, 1].min())) - 3, int(np.ceil(rc[:, 1].max())) + 4
    rr, cc = np.meshgrid(np.arange(r0, r1), np.arange(c0, c1), indexing="ij")
    w = (rr - SCP_RC[0])[..., None] * SP[0] * AX[0] + (cc - SCP_RC[1])[..., None] * SP[1] * AX[1]
    s = (C0 - (SCP + w - ORIGIN) @ nu) / (NORMAL @ nu)
    x0 = ecef_to_enu((SCP + w + s[..., None] * NORMAL).reshape(-1, 3)).reshape(w.shape)
    lato = np.maximum(H - np.maximum(x0[..., 2], 0.0) / K, 0.0)
    ok = (x0[..., 2] >= L_SOTTO) & (x0[..., 2] <= L_SOPRA) & (np.abs(x0[..., 1]) <= lato + L_BORDO)
    return w, x0, ok, dict(riga0=r0, colonna0=c0, assi="riga SLC, colonna SLC", margini=[L_BORDO, L_SOTTO, L_SOPRA])


def griglia_ovest_larga(rientro):
    nu = NU["ovest"] @ BASIS
    w, x0, ok, meta = _pixel_larghi()
    s = (C0 - rientro - (SCP + w - ORIGIN) @ nu) / (NORMAL @ nu)
    return SCP + w + s[..., None] * NORMAL, x0, ok, meta


def griglia_suolo_larga(quota):
    up = BASIS[2]
    w, x0, ok, meta = _pixel_larghi()
    s = (quota - (SCP + w - ORIGIN) @ up) / (NORMAL @ up)
    return SCP + w + s[..., None] * NORMAL, x0, ok, meta


def lavoro(a):
    pts, corr = a
    T = Tassello("cheope", "tile_1004")
    return retroproietta(T, pts, corr=corr)


if __name__ == "__main__":
    faccia = sys.argv[1]; rientro = float(sys.argv[2]); et = sys.argv[3]
    nproc = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    corr = sys.argv[5] if len(sys.argv) > 5 else "tcq"
    if len(sys.argv) > 6:
        DZ = float(sys.argv[6])
    p, x, ok, meta = {"ovest": griglia_ovest, "sud": griglia_sud, "ovestL": griglia_ovest_larga,
                      "suoloL": griglia_suolo_larga}[faccia](rientro)
    pts = p[ok]
    print(f"faccia {faccia}, rientro {rientro:+.2f} m, griglia {ok.shape}, punti {len(pts)}, correzioni '{corr}', processi {nproc}", flush=True)
    rc = ecef_to_rc(pts)
    print(f"righe SLC {rc[:, 0].min():.0f}..{rc[:, 0].max():.0f}, colonne SLC {rc[:, 1].min():.1f}..{rc[:, 1].max():.1f}", flush=True)
    t0 = time.time()
    ordine = np.argsort(rc[:, 1], kind="stable")                  # pezzi contigui in distanza: meno celle da sovracampionare
    pezzi = np.array_split(ordine, nproc * 2)
    with Pool(nproc) as pool:
        ris = pool.map(lavoro, [(pts[i], corr) for i in pezzi], chunksize=1)
    val = np.zeros(len(pts), np.complex64)
    for i, v in zip(pezzi, ris):
        val[i] = v
    img = np.zeros(ok.shape, np.complex64); img[ok] = val
    np.savez(f"{DERIVATI}/faccia_{et}.npz", img=img, ok=ok, enu=x.astype(np.float32))
    meta.update(faccia=faccia, rientro=rientro, corr=corr, punti=int(len(pts)), secondi=round(time.time() - t0, 1), forma=list(ok.shape))
    json.dump(meta, open(f"{DERIVATI}/faccia_{et}.json", "w"), indent=1)
    print(f"fatto in {time.time() - t0:.0f} s; |img| medio sui punti {np.abs(val).mean():.4g}; salvato faccia_{et}.npz", flush=True)
