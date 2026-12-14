"""Passo 2t (b): bordi, statistica e posizione assoluta della faccia ovest, nella mia immagine e nella SLC di Capella.

Solo intensita' di immagini a piena apertura (PASSO2_CATENA.md, paragrafi 9 e 10): nessuno spettro nel tempo lento,
nessuna correlazione lungo le righe oltre 50 righe di scarto, nessun lobo oltre +-50 righe dai punti brillanti.

La pila (passo2t_pila.py) ha mostrato che l'intensita' media non cambia col piano di fuoco: una macchia di granuli
(speckle) sfocata resta una macchia di granuli con la stessa media. La profondita' si legge solo dai bordi.
Coordinate apparenti: ogni pixel e' portato sul piano di Petrie lungo la normale al piano obliquo; (nord, z) sono le
coordinate di quel punto. Un riflettore vero a profondita' d sotto il piano compare a nord - 5,03 d, z - 6,46 d.

Stampa:
 1. statistica dei granuli sulla faccia e sul terreno (media/mediana, momento quarto, code, lunghezza di correlazione);
 2. livello dell'ombra (pixel oltre la base) rispetto a terreno e faccia;
 3. cresta dello spigolo sud-ovest, bordo nord-ovest e base, a passo fine, nella mia immagine e nella SLC;
 4. figura raddrizzata in (nord, z).
Uso: passo2t_bordi.py [figura.png]
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from comune import *
from leggi_slc import SLCReader

H, APEX, TOP = 230.35 / 2, 146.6, 138.5
K = APEX / H
dB = lambda v: 10 * np.log10(np.maximum(v, 1e-30))

z = np.load(f"{DERIVATI}/faccia_ovL_r0p00.npz")
I = np.abs(z["img"]) ** 2; ok = z["ok"]; x0 = z["enu"].astype(float)
G = np.abs(np.load(f"{DERIVATI}/faccia_suoloL_q0.npz")["img"]) ** 2
meta = json.load(open(f"{DERIVATI}/faccia_ovL_r0p00.json"))
r0, c0 = meta["riga0"], meta["colonna0"]
S = np.abs(SLCReader().window(r0, ok.shape[0], c0, ok.shape[1])) ** 2
nord, zp = x0[..., 1], x0[..., 2]
lato = np.maximum(H - np.maximum(zp, 0) / K, 0)
centro = ok & (zp >= 20) & (zp <= 120) & (np.abs(nord) <= lato - 20)
ombra = ok & (zp >= -55) & (zp <= -25) & (np.abs(nord) <= H - 20)
print(f"griglia {ok.shape}, riga0 {r0}, colonna0 {c0}; zona centrale {int(centro.sum())} pixel, ombra {int(ombra.sum())} pixel")

print("\n== 1. statistica dei granuli (per granuli puri: media/mediana 1,443, momento quarto 2, frazione oltre 5 volte la media 0,67%, oltre 10 volte 0,0045%)")


def stat(nome, a):
    m = a.mean()
    print(f"   {nome:28s} n {a.size:7d}  media {m:10.4g}  media/mediana {m / np.median(a):5.3f}  momento4 {(a ** 2).mean() / m ** 2:6.3f}"
          f"  oltre 5x {100 * (a > 5 * m).mean():6.3f}%  oltre 10x {100 * (a > 10 * m).mean():7.4f}%  massimo/media {a.max() / m:6.1f}")


for a_, b_ in ((20, 45), (45, 70), (70, 95), (95, 120)):
    for lab, mm in (("sud", nord < 0), ("nord", nord >= 0)):
        stat(f"faccia z {a_}-{b_} meta' {lab}", I[centro & (zp >= a_) & (zp < b_) & mm])
stat("faccia, zona centrale", I[centro]); stat("faccia a fuoco sul pavimento", G[centro]); stat("faccia nella SLC", S[centro])
stat("ombra (oltre la base)", I[ombra]); stat("ombra nella SLC", S[ombra])
terr = {}
for t in ("cimo_tcq", "piao_tcq", "cime_tcq"):
    a = np.abs(np.load(f"{DERIVATI}/piena_bp_{t}.npy")) ** 2; terr[t] = a.mean(); stat("terreno " + t, a.ravel())
    s = np.abs(np.load(f"{DERIVATI}/piena_slc_{t}.npy")) ** 2; stat("  stesso nella SLC", s.ravel()); terr[t + "_slc"] = s.mean()
T = np.mean([terr[t] for t in ("cimo_tcq", "piao_tcq", "cime_tcq")]); TS = np.mean([terr[t + "_slc"] for t in ("cimo_tcq", "piao_tcq", "cime_tcq")])

print("   correlazione dell'intensita' fra pixel vicini, zona centrale (granuli indipendenti darebbero 0):")
a = I - I[centro].mean()
for nome, asse in (("righe", 0), ("colonne", 1)):
    v = []
    for s in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48):
        b = np.roll(a, -s, axis=asse); m = centro & np.roll(centro, -s, axis=asse)
        v.append((a[m] * b[m]).mean() / (a[m] ** 2).mean())
    print(f"     lungo le {nome}, scarti 1 2 3 4 6 8 12 16 24 32 48: " + " ".join(f"{x:+.3f}" for x in v))

print("\n== 2. livelli")
print(f"   mia: faccia {dB(I[centro].mean() / T):+.2f} dB sul terreno, ombra {dB(I[ombra].mean() / T):+.2f} dB sul terreno, faccia su ombra {dB(I[centro].mean() / I[ombra].mean()):+.2f} dB")
print(f"   SLC: faccia {dB(S[centro].mean() / TS):+.2f} dB sul terreno, ombra {dB(S[ombra].mean() / TS):+.2f} dB sul terreno, faccia su ombra {dB(S[centro].mean() / S[ombra].mean()):+.2f} dB")

print("\n== 3. bordi a passo fine (dB sulla media della zona centrale della stessa immagine)")


def profilo(A, x, sel, bordi):
    rif = A[centro].mean()
    out = []
    for a_, b_ in zip(bordi[:-1], bordi[1:]):
        m = sel & (x >= a_) & (x < b_)
        out.append(dB(A[m].mean() / rif) if m.sum() >= 20 else np.nan)
    return np.array(out)


def soglia(xc, p, liv, verso):
    """Primo attraversamento del livello liv andando nel verso dato (interpolato)."""
    idx = range(len(p) - 1) if verso > 0 else range(len(p) - 1, 0, -1)
    for i in idx:
        j = i + 1 if verso > 0 else i - 1
        if np.isfinite(p[i]) and np.isfinite(p[j]) and (p[i] - liv) * (p[j] - liv) <= 0 and p[i] != p[j]:
            return xc[i] + (liv - p[i]) / (p[j] - p[i]) * (xc[j] - xc[i])
    return np.nan


xsw = -nord - lato; xnw = nord - lato
print("   Cresta sud-ovest: x = metri oltre lo spigolo sud-ovest di Petrie (positivo fuori), passo 0,25 m.")
bx = np.arange(-8, 8.01, 0.25); xc = 0.5 * (bx[:-1] + bx[1:])
for nome, A in (("mia", I), ("SLC", S)):
    for a_, b_ in ((10, 130), (10, 50), (50, 90), (90, 130)):
        p = profilo(A, xsw, ok & (zp >= a_) & (zp < b_), bx)
        i = int(np.nanargmax(p))
        meta_alt = p[i] - 3
        print(f"     {nome} z {a_:3d}-{b_:3d}: massimo {p[i]:+5.1f} dB a x = {xc[i]:+5.2f}; a -3 dB dal massimo: da {soglia(xc[:i + 1], p[:i + 1], meta_alt, -1):+5.2f} a {soglia(xc[i:], p[i:], meta_alt, +1):+5.2f};"
              f" fuori, fra +4 e +8: {np.nanmean(p[(xc > 4)]):+5.1f} dB; dentro, fra -8 e -4: {np.nanmean(p[(xc < -4)]):+5.1f} dB")
    p = profilo(A, xsw, ok & (zp >= 10) & (zp < 130), bx)
    print(f"     {nome}, profilo fra x = -4 e +4: " + " ".join(f"{v:+.0f}" for v in p[(xc > -4) & (xc < 4)]))
print("   Bordo nord-ovest: x = metri oltre lo spigolo nord-ovest di Petrie (positivo fuori), passo 0,5 m.")
bx = np.arange(-30, 20.01, 0.5); xc = 0.5 * (bx[:-1] + bx[1:])
for nome, A in (("mia", I), ("SLC", S)):
    for a_, b_ in ((20, 100), (20, 47), (47, 73), (73, 100)):
        p = profilo(A, xnw, ok & (zp >= a_) & (zp < b_), bx)
        pl = np.nanmean(p[(xc > -30) & (xc < -15)]); fo = np.nanmean(p[xc > 14])
        print(f"     {nome} z {a_:3d}-{b_:3d}: piano {pl:+5.2f} dB (fra -30 e -15), fondo {fo:+6.2f} (oltre +14); -3 dB dal piano a x = {soglia(xc, p, pl - 3, +1):+6.2f},"
              f" -6 dB a {soglia(xc, p, pl - 6, +1):+6.2f}, meta' fra piano e fondo in dB a {soglia(xc, p, 0.5 * (pl + fo), +1):+6.2f}")
print("   Base: z apparente sul piano di Petrie, passo 1,6 m (una colonna).")
bz = np.arange(-40, 48.01, 1.6); zc = 0.5 * (bz[:-1] + bz[1:])
for nome, A in (("mia", I), ("SLC", S)):
    for a_, b_ in ((-95, 95), (-95, -45), (-45, 0), (0, 45), (45, 95)):
        p = profilo(A, zp, ok & (nord >= a_) & (nord < b_), bz)
        pl = np.nanmean(p[(zc > 25) & (zc < 45)]); fo = np.nanmean(p[zc < -25])
        print(f"     {nome} nord {a_:+4d}..{b_:+4d}: piano {pl:+5.2f} dB (z 25-45), fondo {fo:+6.2f} (z sotto -25); salendo: -9 dB dal piano a z = {soglia(zc, p, pl - 9, +1):+6.1f},"
              f" -6 dB a {soglia(zc, p, pl - 6, +1):+6.1f}, -3 dB a {soglia(zc, p, pl - 3, +1):+6.1f}, -1 dB a {soglia(zc, p, pl - 1, +1):+6.1f}")
    p = profilo(A, zp, ok & (np.abs(nord) < 95), bz)
    print(f"     {nome}, profilo da z = -20 a +24: " + " ".join(f"{v:+.1f}" for v in p[(zc > -20) & (zc < 24)]))

if len(sys.argv) > 1:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    bn = np.arange(-135, 135.01, 1.0); bq = np.arange(-64, 166.01, 1.6)
    fig, ax = plt.subplots(1, 3, figsize=(27, 9), sharey=True)
    for a_, (nome, A, rif) in zip(ax, (("mia immagine, piano di Petrie", I, T), ("mia, a fuoco sul pavimento", G, T), ("SLC di Capella", S, TS))):
        num, _, _ = np.histogram2d(nord[ok], zp[ok], bins=(bn, bq), weights=A[ok])
        den, _, _ = np.histogram2d(nord[ok], zp[ok], bins=(bn, bq))
        im = a_.imshow(dB(np.where(den > 0, num / np.maximum(den, 1), np.nan) / rif).T, origin="lower", extent=[bn[0], bn[-1], bq[0], bq[-1]],
                       aspect="equal", cmap="gray", vmin=-6, vmax=22)
        a_.plot([-H, 0, H, -H], [0, APEX, 0, 0], "c-", lw=0.7); a_.set_title(nome + " (dB sul terreno)"); a_.set_xlabel("nord apparente (m)")
        plt.colorbar(im, ax=a_, fraction=0.03)
    ax[0].set_ylabel("z apparente sul piano di Petrie (m)")
    plt.tight_layout(); plt.savefig(sys.argv[1], dpi=75)
    print("   figura:", sys.argv[1])
