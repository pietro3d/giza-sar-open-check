"""Passo 2t: lettura della pila della faccia ovest (stessi pixel, 8 rientri) e del piano del pavimento.

Solo intensita' di immagini a piena apertura. Rispetta il paragrafo 9 di PASSO2_CATENA.md: nessuno spettro nel tempo
lento, nessuna correlazione lungo le righe a scarti di 65-117 righe, nessun lobo oltre +-50 righe dai punti brillanti.

Per ogni pixel (riga, colonna) la pila da' l'intensita' in funzione del rientro d del piano di fuoco (profondita' di
fuoco 1,54 m). Un pixel e' una retta lungo la normale al piano obliquo: cambiare d sposta il punto messo a fuoco di
10,36 m per metro di rientro lungo quella retta (verso l'alto, nord ed est per d positivo). Il terreno che cade nello
stesso pixel sta dalla parte opposta, a d equivalente = -0,155 * quota del punto sul piano di Petrie.

Cosa stampa:
 A. media e mediana dell'intensita' per piano, nella zona centrale della faccia e per fascia di altezza;
 B. rientro di massimo per pixel (intensita' lisciata su 61 righe x 5 colonne, parabola sui dB), per fascia;
 C. faccia contro pavimento: rapporto fra l'intensita' al rientro migliore e quella a fuoco sul pavimento;
 D. profili della base e degli spigoli per piano;
 E. punti brillanti sul massimo lungo d, col loro rientro e il rapporto col pavimento.
Uso: passo2t_pila.py [figura.png]
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.ndimage import uniform_filter, maximum_filter, median_filter
from comune import *

H, APEX, TOP = 230.35 / 2, 146.6, 138.5
K = APEX / H
N_ENU = np.array([0.6127, 0.4854, 0.6237])          # normale al piano obliquo nel riferimento locale (misurata sulla griglia)
PER_M = 10.36                                        # metri lungo la normale per metro di rientro
ET = [("rm0p75", -0.75), ("r0p00", 0.0), ("r0p75", 0.75), ("r1p50", 1.5), ("r2p25", 2.25), ("r3p00", 3.0),
      ("r3p75", 3.75), ("r4p50", 4.5)]
D = np.array([d for _, d in ET])

pila = []
for et, d in ET:
    z = np.load(f"{DERIVATI}/faccia_ovL_{et}.npz")
    pila.append(np.abs(z["img"]) ** 2)
    ok = z["ok"]; x0 = z["enu"].astype(float)
I = np.array(pila)                                   # (8, righe, colonne)
G = np.abs(np.load(f"{DERIVATI}/faccia_suoloL_q0.npz")["img"]) ** 2
meta = json.load(open(f"{DERIVATI}/faccia_ovL_r0p00.json"))
r0, c0 = meta["riga0"], meta["colonna0"]
nord, zp = x0[..., 1], x0[..., 2]
lato = np.maximum(H - np.maximum(zp, 0) / K, 0)
print(f"== pila ovest: {I.shape}, pixel validi {int(ok.sum())}, riga0 {r0}, colonna0 {c0}")

terr = {}
for t in ("cimo_tcq", "piao_tcq", "cime_tcq"):
    a = np.abs(np.load(f"{DERIVATI}/piena_bp_{t}.npy")) ** 2
    terr[t] = (float(a.mean()), float(np.median(a)))
T_MEDIA = np.mean([v[0] for v in terr.values()])
print("   terreno (3 finestre): media delle medie %.0f" % T_MEDIA)

FASCE = [(i * TOP / 4, (i + 1) * TOP / 4) for i in range(4)]
centro = ok & (zp >= 0) & (zp <= TOP) & (np.abs(nord) <= lato - 20)
dB = lambda v: 10 * np.log10(v)

print("\n== A. intensita' media per piano, zona centrale (a piu' di 20 m dagli spigoli di Petrie), in dB sul terreno")
print("   rientro    tutta   " + "  ".join(f"{a:5.1f}-{b:5.1f}" for a, b in FASCE) + "   | mediana tutta")
for k, d in enumerate(D):
    riga = f"   {d:+5.2f}   {dB(I[k][centro].mean() / T_MEDIA):+6.2f}   "
    riga += "  ".join(f"{dB(I[k][centro & (zp >= a) & (zp < b)].mean() / T_MEDIA):+11.2f}" for a, b in FASCE)
    print(riga + f"   | {dB(np.median(I[k][centro]) / T_MEDIA):+6.2f}")
print(f"   pavim.  {dB(G[centro].mean() / T_MEDIA):+6.2f}   " + "  ".join(f"{dB(G[centro & (zp >= a) & (zp < b)].mean() / T_MEDIA):+11.2f}" for a, b in FASCE)
      + f"   | {dB(np.median(G[centro]) / T_MEDIA):+6.2f}")

print("\n== B. rientro di massimo per pixel (intensita' lisciata 61 righe x 5 colonne)")
okf = ok.astype(float)
peso = uniform_filter(okf, (61, 5))
Is = np.array([uniform_filter(np.where(ok, I[k], 0.0), (61, 5)) / np.maximum(peso, 1e-6) for k in range(len(D))])
Gs = uniform_filter(np.where(ok, G, 0.0), (61, 5)) / np.maximum(peso, 1e-6)
km = Is.argmax(0)
L = 10 * np.log10(np.maximum(Is, 1e-3))
kk = np.clip(km, 1, len(D) - 2)
rr, cc = np.indices(km.shape)
a, b, c = L[kk - 1, rr, cc], L[kk, rr, cc], L[kk + 1, rr, cc]
den = a - 2 * b + c
dhat = D[kk] + np.where(den < 0, 0.5 * (a - c) / np.where(den == 0, 1, den), 0.0) * (D[1] - D[0])
dhat = np.where(km == 0, D[0], np.where(km == len(D) - 1, D[-1], dhat))
bordo = (km == 0) | (km == len(D) - 1)
Imax = Is.max(0)
print("   fascia (z sul piano di Petrie)   pixel   al bordo basso  al bordo alto   mediana d   quartili        meta' sud / nord")
for a_, b_ in FASCE:
    m = centro & (zp >= a_) & (zp < b_) & (peso > 0.99)
    v = dhat[m]; mm = m & ~bordo
    q = np.percentile(dhat[mm], [25, 50, 75])
    print(f"   {a_:5.1f}-{b_:5.1f}                  {m.sum():7d}      {100 * (km[m] == 0).mean():5.1f}%        {100 * (km[m] == len(D) - 1).mean():5.1f}%"
          f"       {q[1]:+5.2f}    {q[0]:+5.2f} {q[2]:+5.2f}     {np.median(dhat[mm & (nord < 0)]):+5.2f} / {np.median(dhat[mm & (nord >= 0)]):+5.2f}")
print("   per strisce di quota di 10 m (mediana del rientro, esclusi i pixel al bordo della pila; guadagno del massimo sul piano 0):")
for z0 in np.arange(-60, 140, 10.0):
    m = ok & (zp >= z0) & (zp < z0 + 10) & (np.abs(nord) <= lato - 20) & (peso > 0.99)
    if m.sum() < 500: continue
    mm = m & ~bordo
    print(f"     z {z0:+6.0f}..{z0 + 10:+6.0f}: pixel {m.sum():6d}, al bordo basso {100 * (km[m] == 0).mean():5.1f}%, alto {100 * (km[m] == len(D) - 1).mean():5.1f}%,"
          f" d mediano {np.median(dhat[mm]) if mm.sum() else np.nan:+5.2f}, massimo {dB(Imax[m].mean() / T_MEDIA):+6.2f} dB sul terreno,"
          f" piano 0 {dB(Is[1][m].mean() / T_MEDIA):+6.2f}, pavimento {dB(Gs[m].mean() / T_MEDIA):+6.2f}")

print("\n== C. faccia contro pavimento: intensita' al rientro migliore diviso intensita' a fuoco sul pavimento (dB)")
print("   Atteso se nel pixel c'e' solo faccia: la risposta fuori fuoco, +4,6 dB a 10 m lungo la normale, +10,1 a 20 m, circa +11,8 oltre 40 m.")
print("   Atteso se c'e' solo pavimento: gli stessi valori col segno meno. Distanza lungo la normale fra piano e pavimento: z / 0,624 + 10,36 d.")
for z0 in np.arange(0, 140, 10.0):
    m = centro & (zp >= z0) & (zp < z0 + 10) & (peso > 0.99)
    if m.sum() < 500: continue
    rap = Imax[m] / np.maximum(Gs[m], 1e-3)
    print(f"     z {z0:5.0f}..{z0 + 10:5.0f}: mediana {dB(np.median(rap)):+6.2f} dB, quartili {dB(np.percentile(rap, 25)):+6.2f} {dB(np.percentile(rap, 75)):+6.2f};"
          f" rapporto delle medie {dB(Imax[m].mean() / Gs[m].mean()):+6.2f}; distanza lungo la normale {(z0 + 5) / 0.624 + PER_M * np.median(dhat[m]):5.1f} m")

print("\n== D. profili per piano (dB sulla media della zona centrale dello stesso piano)")
print("   attraverso la base, z sul piano di Petrie (pixel a piu' di 20 m dagli spigoli):")
zb = np.arange(-60, 40.1, 4.0)
print("   rientro " + " ".join(f"{z:+6.0f}" for z in zb[:-1]))
for k, d in list(enumerate(D)) + [(-1, None)]:
    A = I[k] if k >= 0 else G
    rif = A[centro].mean()
    v = [dB(A[ok & (zp >= z) & (zp < z + 4) & (np.abs(nord) <= H - 20)].mean() / rif) for z in zb[:-1]]
    print(("   %+5.2f   " % d if k >= 0 else "   pavim.  ") + " ".join(f"{x:+6.1f}" for x in v))
for nome, segno in (("sud-ovest", -1), ("nord-ovest", +1)):
    print(f"   attraverso lo spigolo {nome}, fra z = 20 e 100 m: metri dallo spigolo di Petrie, positivi fuori")
    xb = np.arange(-30, 15.1, 2.5)
    print("   rientro " + " ".join(f"{x:+6.1f}" for x in xb[:-1]))
    fuori = segno * nord - lato
    for k, d in list(enumerate(D)) + [(-1, None)]:
        A = I[k] if k >= 0 else G
        rif = A[centro].mean()
        v = [dB(A[ok & (zp >= 20) & (zp < 100) & (fuori >= x) & (fuori < x + 2.5)].mean() / rif) for x in xb[:-1]]
        print(("   %+5.2f   " % d if k >= 0 else "   pavim.  ") + " ".join(f"{x:+6.1f}" for x in v))

print("\n== E. punti brillanti sul massimo lungo d (massimi locali 25 righe x 3 colonne, dentro il contorno di Petrie)")
M = I.max(0); kM = I.argmax(0)
M = np.where(ok, M, 0.0)
loc = (M == maximum_filter(M, (25, 3))) & ok & (zp >= 0) & (zp <= TOP) & (np.abs(nord) <= lato)
fondo = median_filter(M, size=(101, 9))             # mediana entro +-50 righe, +-4 colonne
ri, ci = np.nonzero(loc)
contr = M[ri, ci] / np.maximum(fondo[ri, ci], 1e-3)
# rientro del punto: parabola sui dB dei tre piani attorno al massimo
kk = np.clip(kM[ri, ci], 1, len(D) - 2)
a, b, c = (10 * np.log10(np.maximum(I[kk + s, ri, ci], 1e-3)) for s in (-1, 0, 1))
den = a - 2 * b + c
dp = D[kk] + np.where(den < 0, 0.5 * (a - c) / np.where(den == 0, 1, den), 0.0) * (D[1] - D[0])
dp = np.clip(dp, D[0], D[-1])
alb = (kM[ri, ci] == 0) | (kM[ri, ci] == len(D) - 1)
rg = M[ri, ci] / np.maximum(G[ri, ci], 1e-3)
vera = x0[ri, ci] + (PER_M * dp)[:, None] * N_ENU[None]
ordine = np.argsort(-M[ri, ci])
print(f"   {len(ri)} massimi locali; contrasto mediano {dB(np.median(contr)):+.1f} dB; oltre 10 dB: {(contr > 10).sum()}, oltre 15 dB (x31,6): {(contr > 31.6).sum()}, oltre 20 dB: {(contr > 100).sum()}")
for nome, sel in (("tutti", np.ones(len(ri), bool)), ("contrasto oltre 10 dB", contr > 10), ("contrasto oltre 13 dB", contr > 20)):
    print(f"   {nome}: {sel.sum()} punti; al bordo della pila {alb[sel].sum()}; rientro mediano {np.median(dp[sel & ~alb]):+.2f} (quartili {np.percentile(dp[sel & ~alb], 25):+.2f} {np.percentile(dp[sel & ~alb], 75):+.2f});"
          f" sul pavimento: mediana {dB(np.median(rg[sel])):+.1f} dB, sotto 3 dB {(rg[sel] < 2).sum()}")
    print("      per fascia di quota vera: " + ", ".join(f"{a_:.0f}-{b_:.0f} m: {(sel & (vera[:, 2] >= a_) & (vera[:, 2] < b_)).sum()}" for a_, b_ in FASCE)
          + f"; sotto 0: {(sel & (vera[:, 2] < 0)).sum()}; sopra {TOP}: {(sel & (vera[:, 2] >= TOP)).sum()}")
print("   i primi 25: riga colonna | nord, quota sul piano di Petrie | rientro | quota vera | dB sul terreno | contrasto dB | sul pavimento dB")
for i in ordine[:25]:
    print(f"      {ri[i] + r0:6d} {ci[i] + c0:5d} | {nord[ri[i], ci[i]]:+7.1f} {zp[ri[i], ci[i]]:6.1f} | {dp[i]:+5.2f}{'*' if alb[i] else ' '} | {vera[i, 2]:6.1f} |"
          f" {dB(M[ri[i], ci[i]] / T_MEDIA):+5.1f} | {dB(contr[i]):+5.1f} | {dB(rg[i]):+5.1f}")
np.save(f"{DERIVATI}/pila_ovest_punti.npy", np.column_stack([ri + r0, ci + c0, dp, alb, M[ri, ci], contr, rg, vera]))
np.savez(f"{DERIVATI}/pila_ovest_mappe.npz", dhat=dhat.astype(np.float32), bordo=bordo, Imax=Imax.astype(np.float32),
         Gs=Gs.astype(np.float32), M=M.astype(np.float32), kM=kM.astype(np.int8), ok=ok)

if len(sys.argv) > 1:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 4, figsize=(22, 13), sharey=True)
    est = [c0, c0 + ok.shape[1], r0 + ok.shape[0], r0]
    def contorno(a, d=0.0):
        for s in (-1, 1):
            z = np.linspace(0, TOP, 50)
            pts = np.column_stack([-H + z / K, s * (H - z / K), z])
            from slcgeo import enu_to_rc
            rc = enu_to_rc(pts)
            a.plot(rc[:, 1], rc[:, 0], "c-", lw=0.6)
    im = ax[0].imshow(np.where(ok, 10 * np.log10(np.maximum(M, 1) / T_MEDIA), np.nan), extent=est, aspect="auto", cmap="gray", vmin=-5, vmax=25)
    ax[0].set_title("massimo lungo il rientro, dB sul terreno"); plt.colorbar(im, ax=ax[0], fraction=0.05)
    im = ax[1].imshow(np.where(ok & (peso > 0.99), dhat, np.nan), extent=est, aspect="auto", cmap="turbo", vmin=D[0], vmax=D[-1])
    ax[1].set_title("rientro di massimo (m), lisciato"); plt.colorbar(im, ax=ax[1], fraction=0.05)
    im = ax[2].imshow(np.where(ok & (peso > 0.99), 10 * np.log10(np.maximum(Imax, 1) / np.maximum(Gs, 1)), np.nan), extent=est, aspect="auto", cmap="RdBu_r", vmin=-12, vmax=12)
    ax[2].set_title("rientro migliore su pavimento, dB"); plt.colorbar(im, ax=ax[2], fraction=0.05)
    im = ax[3].imshow(np.where(ok, 10 * np.log10(np.maximum(G, 1) / T_MEDIA), np.nan), extent=est, aspect="auto", cmap="gray", vmin=-5, vmax=25)
    ax[3].set_title("a fuoco sul pavimento, dB sul terreno"); plt.colorbar(im, ax=ax[3], fraction=0.05)
    for a_ in ax:
        contorno(a_); a_.set_xlabel("colonna SLC")
    ax[0].set_ylabel("riga SLC (nord in basso)")
    plt.tight_layout(); plt.savefig(sys.argv[1], dpi=70)
    print("   figura:", sys.argv[1])
