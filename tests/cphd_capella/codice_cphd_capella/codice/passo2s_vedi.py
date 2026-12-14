"""Passo 2s (c): cosa si vede nelle immagini a piena apertura delle facce di Cheope. Solo intensita'.

Rispetta il paragrafo 9 di PASSO2_CATENA.md: nessuno spettro nel tempo lento, nessuna correlazione lungo le righe a
scarti di 65-117 righe, nessun esame dei lobi dei punti brillanti oltre +-50 righe.

Faccia OVEST (griglia = pixel della SLC portati sul piano della faccia):
- figura: la mia immagine (media di 6 righe, pixel circa quadrati di 0,25 m) accanto alla stessa finestra della SLC,
  con il contorno della faccia di Petrie e le 4 fasce di altezza;
- intensita' media dentro la faccia per fascia e nei margini (oltre gli spigoli, sotto la base, sopra il tronco);
- profili attraverso la base e attraverso i due spigoli, per vedere dove finisce davvero la faccia;
- i punti piu' brillanti (massimi locali), con contrasto sul vicinato entro +-50 righe.
Faccia SUD (griglia = riga della SLC, quota): figura, medie per fascia, profilo attraverso gli spigoli.

Uso: passo2s_vedi.py ovest|sud etichetta
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.ndimage import maximum_filter
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from comune import *
from slcgeo import *
from leggi_slc import SLCReader

H, APEX, TOP = 230.35 / 2, 146.6, 138.5
K = APEX / H
FIG = f"{DERIVATI}/fig"
os.makedirs(FIG, exist_ok=True)
faccia, et = sys.argv[1], sys.argv[2]
Z = np.load(f"{DERIVATI}/faccia_{et}.npz"); M = json.load(open(f"{DERIVATI}/faccia_{et}.json"))
I = np.abs(Z["img"]).astype(np.float64) ** 2; ok = Z["ok"]; X = Z["enu"].astype(np.float64)
e, n, z = X[..., 0], X[..., 1], X[..., 2]
FASCE = [(i * TOP / 4, (i + 1) * TOP / 4) for i in range(4)]


def db(x):
    return 10 * np.log10(np.maximum(x, 1e-30))


def media(m):
    return float(I[m].mean()) if m.any() else float("nan")


def riferimento_terreno():
    out = {}
    for t in ("cimo_tcq", "piao_tcq", "cime_tcq"):
        f = f"{DERIVATI}/piena_bp_{t}.npy"
        if os.path.exists(f):
            a = np.abs(np.load(f)) ** 2
            out[t] = (float(a.mean()), float(np.median(a)))
    return out


def profilo(coord, sel, bordi):
    """Media dell'intensita' per intervalli di 'coord' sui punti 'sel'."""
    k = np.digitize(coord[sel], bordi) - 1
    v = I[sel]
    s = np.bincount(k[(k >= 0) & (k < len(bordi) - 1)], v[(k >= 0) & (k < len(bordi) - 1)], len(bordi) - 1)
    c = np.bincount(k[(k >= 0) & (k < len(bordi) - 1)], minlength=len(bordi) - 1)
    return s / np.maximum(c, 1), c


terr = riferimento_terreno()
print(f"== faccia {faccia}, etichetta {et}, rientro {M['rientro']:+.2f} m, griglia {I.shape}, punti {int(ok.sum())}")
for t, (m, md) in terr.items():
    print(f"   terreno {t}: intensita' media {m:.4g}, mediana {md:.4g}")

if faccia == "ovest":
    lato = H - z / K                                          # semi-larghezza della faccia a quella quota
    dentro = ok & (z >= 0) & (z <= TOP) & (np.abs(n) <= lato)
    med = float(np.median(I[dentro])); mea = media(dentro)
    print(f"   dentro la faccia: {int(dentro.sum())} punti, media {mea:.4g}, mediana {med:.4g}")
    for t, (m, md) in terr.items():
        print(f"   faccia su terreno {t}: media {db(mea / m):+.1f} dB, mediana {db(med / md):+.1f} dB")
    print("   fasce di altezza (media in dB sulla media della faccia; fra parentesi la meta' sud e la meta' nord):")
    for a, b in FASCE:
        f_ = dentro & (z >= a) & (z < b)
        print(f"     {a:6.1f}-{b:6.1f} m: {db(media(f_) / mea):+6.2f} dB  ({db(media(f_ & (n < 0)) / mea):+6.2f}, {db(media(f_ & (n >= 0)) / mea):+6.2f})  punti {int(f_.sum())}")
    print("   margini (media in dB sulla media della faccia):")
    zz_ok = (z >= 0) & (z <= TOP)
    print(f"     oltre lo spigolo nord-ovest (0-5 m): {db(media(ok & zz_ok & (n > lato)) / mea):+6.2f}")
    print(f"     oltre lo spigolo sud-ovest (0-5 m):  {db(media(ok & zz_ok & (n < -lato)) / mea):+6.2f}")
    print(f"     sotto la base (z da -4 a 0):          {db(media(ok & (z < 0) & (np.abs(n) <= lato)) / mea):+6.2f}")
    print(f"     sopra il tronco (z da 138,5 a 142):   {db(media(ok & (z > TOP)) / mea):+6.2f}")
    # profilo attraverso la base: per colonna di quota (una colonna = 1,60 m di quota)
    bz = np.arange(-4.0, 30.01, 1.6)
    p, c = profilo(z, ok & (np.abs(n) <= lato - 10), bz)
    print("   profilo attraverso la base (z del piano, dB sulla media della faccia), lontano 10 m dagli spigoli:")
    print("     " + " ".join(f"{0.5 * (bz[i] + bz[i + 1]):+5.1f}:{db(p[i] / mea):+5.1f}" for i in range(len(p))))
    # profili attraverso gli spigoli, per fascia: distanza orizzontale dallo spigolo lungo la faccia (positiva fuori)
    bd = np.arange(-20.0, 5.01, 1.0)
    for nome, d in (("nord-ovest", n - lato), ("sud-ovest", -n - lato)):
        print(f"   profilo attraverso lo spigolo {nome} (metri dallo spigolo di Petrie, positivi fuori; dB sulla media della faccia):")
        print("       fascia   " + " ".join(f"{0.5 * (bd[i] + bd[i + 1]):+6.1f}" for i in range(len(bd) - 1)))
        for a, b in FASCE:
            p, c = profilo(d, ok & (z >= a) & (z < b), bd)
            print(f"     {a:5.1f}-{b:5.1f} " + " ".join(f"{db(p[i] / mea):+6.1f}" if c[i] > 20 else "   .  " for i in range(len(p))))
    # punti brillanti: massimi locali su 25 righe x 3 colonne, contrasto sulla mediana entro +-50 righe e +-4 colonne
    Im = np.where(dentro, I, 0.0)
    mx = (Im == maximum_filter(Im, size=(25, 3))) & dentro
    rr, cc = np.nonzero(mx)
    o = np.argsort(-Im[rr, cc])[:400]
    riga = []
    for r, c_ in zip(rr[o], cc[o]):
        r0, r1 = max(0, r - 50), min(I.shape[0], r + 51); c0, c1 = max(0, c_ - 4), min(I.shape[1], c_ + 5)
        box = I[r0:r1, c0:c1]; bok = ok[r0:r1, c0:c1].copy()
        bok[max(0, r - 12 - r0):r + 13 - r0, max(0, c_ - 1 - c0):c_ + 2 - c0] = False
        fondo = float(np.median(box[bok])) if bok.sum() > 50 else float("nan")
        # larghezza a meta' potenza in righe (entro +-12 righe) e in colonne (entro +-3)
        col = I[max(0, r - 12):r + 13, c_]; wr = int((col > 0.5 * I[r, c_]).sum())
        row = I[r, max(0, c_ - 3):c_ + 4]; wc = int((row > 0.5 * I[r, c_]).sum())
        riga.append((r + M["riga0"], c_ + M["colonna0"], n[r, c_], z[r, c_], db(I[r, c_] / med), db(I[r, c_] / fondo), wr, wc))
    riga = np.array(riga)
    print(f"   punti brillanti: {len(rr)} massimi locali; i primi {len(riga)} per intensita'")
    for a, b in FASCE:
        s = riga[(riga[:, 3] >= a) & (riga[:, 3] < b)]
        print(f"     fascia {a:5.1f}-{b:5.1f}: {len(s)} dei primi {len(riga)}; contrasto mediano {np.median(s[:, 5]) if len(s) else float('nan'):+.1f} dB; "
              f"con contrasto oltre 15 dB: {int((s[:, 5] > 15).sum())}, oltre 20 dB: {int((s[:, 5] > 20).sum())}")
    print("     i primi 25: riga colonna | nord m | quota m | dB sulla mediana della faccia | contrasto dB | larghezza righe, colonne")
    for v in riga[:25]:
        print(f"       {int(v[0]):6d} {int(v[1]):5d} | {v[2]:+7.1f} | {v[3]:6.1f} | {v[4]:+5.1f} | {v[5]:+5.1f} | {int(v[6])}, {int(v[7])}")
    np.save(f"{DERIVATI}/faccia_{et}_brillanti.npy", riga)
    # figura
    nr = (I.shape[0] // 6) * 6
    def ml(a, w):
        s = (a[:nr] * w[:nr]).reshape(-1, 6, a.shape[1]).sum(1); c = w[:nr].reshape(-1, 6, a.shape[1]).sum(1)
        return np.where(c > 0, s / np.maximum(c, 1), np.nan)
    A = ml(I, ok.astype(float))
    S = np.abs(SLCReader().window(M["riga0"], I.shape[0], M["colonna0"], I.shape[1])).astype(np.float64) ** 2
    B = ml(S, np.ones_like(S))
    ext = [M["colonna0"] - 0.5, M["colonna0"] + I.shape[1] - 0.5, M["riga0"] + nr - 0.5, M["riga0"] - 0.5]
    fig, ax = plt.subplots(1, 2, figsize=(15, 12.5), dpi=110)
    for a_, im, tit in ((ax[0], A, f"mia, piano ovest, rientro {M['rientro']:+.2f} m"), (ax[1], B, "SLC Capella, stessa finestra")):
        ref = np.nanmedian(im)
        h = a_.imshow(db(im / ref), extent=ext, aspect="auto", cmap="gray", vmin=-12, vmax=22, interpolation="nearest")
        a_.set_title(tit); a_.set_xlabel("colonna SLC (distanza)"); a_.set_ylabel("riga SLC (azimut)")
        v = enu_to_rc(np.array([[-H, -H, 0], [-H, H, 0], [-H + TOP / K, TOP / K * 0 + (H - TOP / K), TOP], [-H + TOP / K, -(H - TOP / K), TOP], [-H, -H, 0]]))
        a_.plot(v[:, 1], v[:, 0], "-", color="orange", lw=0.8)
        for a, b in FASCE[1:]:
            w = enu_to_rc(np.array([[-H + a / K, -(H - a / K), a], [-H + a / K, H - a / K, a]]))
            a_.plot(w[:, 1], w[:, 0], "--", color="orange", lw=0.5)
        a_.set_xlim(ext[0], ext[1]); a_.set_ylim(ext[2], ext[3])
        plt.colorbar(h, ax=a_, fraction=0.04, label="dB sulla mediana")
    fig.tight_layout(); fig.savefig(f"{FIG}/faccia_{et}.png"); plt.close(fig)
    print(f"   figura: {FIG}/faccia_{et}.png")

else:
    lato = H - z / K
    dentro = ok & (np.abs(e) <= lato)
    med = float(np.median(I[dentro])); mea = media(dentro)
    print(f"   dentro la faccia: {int(dentro.sum())} punti, media {mea:.4g}, mediana {med:.4g}")
    for t, (m, md) in terr.items():
        print(f"   faccia su terreno {t}: media {db(mea / m):+.1f} dB, mediana {db(med / md):+.1f} dB")
    print("   fasce di altezza (media in dB sulla media della faccia; fra parentesi la meta' ovest e la meta' est):")
    for a, b in FASCE:
        f_ = dentro & (z >= a) & (z < b)
        print(f"     {a:6.1f}-{b:6.1f} m: {db(media(f_) / mea):+6.2f} dB  ({db(media(f_ & (e < 0)) / mea):+6.2f}, {db(media(f_ & (e >= 0)) / mea):+6.2f})  punti {int(f_.sum())}")
    bd = np.arange(-20.0, 5.01, 1.0)
    for nome, d in (("sud-ovest", -e - lato), ("sud-est", e - lato)):
        print(f"   profilo attraverso lo spigolo {nome} (metri dallo spigolo di Petrie, positivi fuori; dB sulla media della faccia):")
        print("       fascia   " + " ".join(f"{0.5 * (bd[i] + bd[i + 1]):+6.1f}" for i in range(len(bd) - 1)))
        for a, b in FASCE:
            p, c = profilo(d, ok & (z >= a) & (z < b), bd)
            print(f"     {a:5.1f}-{b:5.1f} " + " ".join(f"{db(p[i] / mea):+6.1f}" if c[i] > 20 else "   .  " for i in range(len(p))))
    nr = (I.shape[0] // 6) * 6
    w = ok.astype(float)
    s = (I[:nr] * w[:nr]).reshape(-1, 6, I.shape[1]).sum(1); c = w[:nr].reshape(-1, 6, I.shape[1]).sum(1)
    A = np.where(c > 0, s / np.maximum(c, 1), np.nan)
    ext = [M["riga0"] - 0.5, M["riga0"] + nr - 0.5, 0.0, I.shape[1] * M["passo_quota"]]
    fig, ax = plt.subplots(figsize=(16, 5.5), dpi=110)
    h = ax.imshow(db(A / np.nanmedian(A)).T, extent=ext, aspect="auto", origin="lower", cmap="gray", vmin=-12, vmax=22, interpolation="nearest")
    rr_ = M["riga0"] + np.arange(I.shape[0])
    for sg in (-1, 1):
        zz_ = np.linspace(0, TOP, 50); ee_ = sg * (H - zz_ / K)
        rc = enu_to_rc(np.stack([ee_, zz_ / K - H, zz_], axis=1))
        ax.plot(rc[:, 0], zz_, "-", color="orange", lw=0.8)
    for a, b in FASCE[1:]:
        ax.axhline(a, color="orange", lw=0.5, ls="--")
    ax.set_xlabel("riga SLC (azimut; ovest a destra)"); ax.set_ylabel("quota sulla faccia, m")
    ax.set_title(f"mia, piano sud, rientro {M['rientro']:+.2f} m")
    plt.colorbar(h, ax=ax, fraction=0.03, label="dB sulla mediana")
    fig.tight_layout(); fig.savefig(f"{FIG}/faccia_{et}.png"); plt.close(fig)
    print(f"   figura: {FIG}/faccia_{et}.png")
