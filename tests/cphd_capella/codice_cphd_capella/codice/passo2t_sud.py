"""Passo 2t (c): pila della faccia sud (PASSO2_CATENA.md, paragrafo 10, punto 3).

Solo intensita' di immagini a piena apertura (paragrafi 9 e 10): nessuno spettro nel tempo lento, nessuna correlazione
lungo le righe oltre 50 righe di scarto, nessun lobo oltre +-50 righe dai punti brillanti.

Cosa c'e' nei dati: 31 immagini sulla griglia (riga della SLC, quota), 4161 righe per 28 quote (2,5...137,5 m, passo 5),
una per ogni rientro d da -1,0 a +5,0 m (passo 0,2). Il punto (riga, quota, d) sta sul piano parallelo a quello di Petrie,
d metri piu' dentro lungo la normale alla faccia. La faccia sud contiene la normale al piano obliquo (entro 0,23 gradi):
- cambiare d a riga e quota fisse sposta il punto in distanza obliqua di 1,277 d (0,2 m di rientro = 1,02 colonne):
  il profilo in d e' un taglio in distanza attraverso la linea su cui cade la faccia, e il suo massimo dice a che
  profondita' sotto il piano di Petrie sta chi riflette;
- cambiare quota a riga e d fissi non cambia il pixel, cambia solo il fuoco (3 dB su 10 m di quota per un punto solo).
Il terreno a g metri a sud della base cade a d = -0,786 g.

Stampa:
 1. profilo in d di tutta la faccia, per fascia di altezza del protocollo e per quota;
 2. profondita' del massimo per blocchi di righe e fascia (quanto e' piana la superficie che riflette);
 3. statistica dei granuli sulla linea;
 4. punti brillanti (massimi locali in riga, quota e d): dove stanno, quanto escono, a che quota vanno a fuoco;
 5. figura.
Uso: passo2t_sud.py [figura.png]
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.ndimage import maximum_filter, uniform_filter1d
from comune import *

H, APEX, TOP = 230.35 / 2, 146.6, 138.5
K = APEX / H
dB = lambda v: 10 * np.log10(np.maximum(v, 1e-30))
II = list(range(-5, 26))
D = np.array([i * 0.2 for i in II])
NOMI = [f"sudP_{'m' if i < 0 else 'p'}{abs(i) * 20:03d}" for i in II]

I = []; OK = None
for nome in NOMI:
    z = np.load(f"{DERIVATI}/faccia_{nome}.npz")
    I.append((np.abs(z["img"]) ** 2).astype(np.float32))
    OK = z["ok"] if OK is None else (OK & z["ok"])
    if nome == "sudP_p000":
        x0 = z["enu"].astype(float); meta = json.load(open(f"{DERIVATI}/faccia_{nome}.json"))
I = np.array(I)                                   # (d, riga, quota)
est, zq = x0[..., 0], x0[..., 2]
quote = zq[0]; r0 = meta["riga0"]; righe = r0 + np.arange(I.shape[1])
T = np.mean([(np.abs(np.load(f"{DERIVATI}/piena_bp_{t}.npy")) ** 2).mean() for t in ("cimo_tcq", "piao_tcq", "cime_tcq")])
print(f"pila {I.shape} (rientro, riga, quota), riga0 {r0}, quote {quote[0]}...{quote[-1]}; punti comuni a tutti i piani {int(OK.sum())}"
      f" (a rientro 0: {int(np.load(f'{DERIVATI}/faccia_sudP_p000.npz')['ok'].sum())}); terreno medio {T:.4g}")
FASCE = [(0, TOP / 4), (TOP / 4, TOP / 2), (TOP / 2, 3 * TOP / 4), (3 * TOP / 4, TOP)]


def taglio(m):
    """Profilo in d: media dell'intensita' sui punti della maschera m (riga, quota), in dB sul terreno."""
    return dB(np.array([I[k][m].mean() for k in range(len(D))]) / T)


def attraversa(x, p, liv, i, verso):
    """Dal campione i, andando nel verso dato, primo attraversamento del livello liv (interpolato)."""
    j = i
    while 0 <= j + verso < len(p):
        if (p[j] - liv) * (p[j + verso] - liv) <= 0 and p[j] != p[j + verso]:
            return x[j] + (liv - p[j]) / (p[j + verso] - p[j]) * (x[j + verso] - x[j])
        j += verso
    return np.nan


def cima(p):
    """Massimo con interpolazione a parabola sui dB: (d del massimo, valore, campione)."""
    i = int(np.argmax(p))
    if 0 < i < len(p) - 1:
        c = p[i - 1] - 2 * p[i] + p[i + 1]
        if c < 0:
            s = 0.5 * (p[i - 1] - p[i + 1]) / c
            return D[i] + s * (D[1] - D[0]), p[i] - 0.25 * (p[i - 1] - p[i + 1]) * s, i
    return D[i], p[i], i


def riga_profilo(nome, m):
    p = taglio(m); d0, v, i = cima(p)
    a, b = attraversa(D, p, v - 3, i, -1), attraversa(D, p, v - 3, i, +1)
    print(f"   {nome:22s} n {int(m.sum()):6d}  massimo {v:+6.2f} dB a d = {d0:+5.2f} m; a -3 dB da {a:+5.2f} a {b:+5.2f} (largo {b - a:4.2f});"
          f" a d = -1,0: {p[0]:+6.2f}; a +3,0: {p[20]:+6.2f}; a +5,0: {p[-1]:+6.2f}")
    return p


print("\n== 1. profilo in d (dB sul terreno); un punto solo sarebbe largo 0,17 m a -3 dB")
ptot = riga_profilo("tutta la faccia", OK)
print("   d:        " + " ".join(f"{v:+5.1f}" for v in D))
print("   profilo:  " + " ".join(f"{v:+5.1f}" for v in ptot))
pf = []
for a_, b_ in FASCE:
    for lab, mm in (("ovest", est < 0), ("est", est >= 0)):
        pf.append(riga_profilo(f"z {a_:5.1f}-{b_:5.1f} {lab}", OK & (zq >= a_) & (zq < b_) & mm))
print("   per quota (massimo dB, d del massimo, larghezza a -3 dB):")
for q in range(len(quote)):
    m = OK & (zq == quote[q])
    if m.sum() < 200: continue
    p = taglio(m); d0, v, i = cima(p)
    a, b = attraversa(D, p, v - 3, i, -1), attraversa(D, p, v - 3, i, +1)
    print(f"     z {quote[q]:5.1f}: n {int(m.sum()):5d}  {v:+6.2f} dB a d = {d0:+5.2f}, largo {b - a:4.2f}, a d = -1,0: {p[0]:+6.2f}, a +5,0: {p[-1]:+6.2f}")

print("\n== 2. d del massimo per blocchi di 260 righe (11 m lungo la linea) e fascia; '.' = meno di 300 punti")
NB = I.shape[1] // 260
print("     righe (dalla prima)   est medio   " + "  ".join(f"fascia {k + 1}" for k in range(4)) + "   tutte le quote: massimo dB, largo")
tutti = []
for b in range(NB):
    sl = np.zeros(I.shape[1], bool); sl[b * 260:(b + 1) * 260] = True
    mb = OK & sl[:, None]
    if mb.sum() < 300: continue
    v = []
    for a_, b_ in FASCE:
        m = mb & (zq >= a_) & (zq < b_)
        v.append(f"{cima(taglio(m))[0]:+7.2f}" if m.sum() >= 300 else "      .")
    p = taglio(mb); d0, vm, i = cima(p); tutti.append(d0)
    print(f"     {b * 260:5d}-{(b + 1) * 260:5d}        {est[mb].mean():+7.1f}    " + "   ".join(v)
          + f"     {d0:+5.2f}  {vm:+6.2f}  {attraversa(D, p, vm - 3, i, +1) - attraversa(D, p, vm - 3, i, -1):4.2f}")
tutti = np.array(tutti)
print(f"   d del massimo sui blocchi: mediana {np.median(tutti):+.2f}, da {tutti.min():+.2f} a {tutti.max():+.2f}, scarto tipo {tutti.std(ddof=1):.2f} m")

print("\n== 3. statistica dei granuli (granuli puri: media/mediana 1,443, momento quarto 2, oltre 5 volte la media 0,67%)")
kd = int(np.argmax(ptot))
for nome, k in (("al massimo", kd), ("0,4 m piu' fuori", kd - 2), ("0,4 m piu' dentro", kd + 2), ("a d = -1,0", 0), ("a d = +5,0", len(D) - 1)):
    a = I[k][OK]; m = a.mean()
    print(f"   {nome:20s} d = {D[k]:+4.1f}: media {dB(m / T):+6.2f} dB sul terreno, media/mediana {m / np.median(a):5.3f}, momento4 {(a ** 2).mean() / m ** 2:6.3f},"
          f" oltre 5x {100 * (a > 5 * m).mean():5.2f}%, oltre 20x {100 * (a > 20 * m).mean():6.3f}%, massimo/media {a.max() / m:7.1f}")
print("   stessa cosa per quota, al massimo (il pixel e' lo stesso, cambia il fuoco):")
for q in range(0, len(quote), 3):
    m = OK[:, q]
    if m.sum() < 200: continue
    a = I[kd][:, q][m]; mm = a.mean()
    print(f"     z {quote[q]:5.1f}: media {dB(mm / T):+6.2f} dB, media/mediana {mm / np.median(a):5.3f}, momento4 {(a ** 2).mean() / mm ** 2:6.3f}, massimo/media {a.max() / mm:7.1f}")

print("\n== 4. punti brillanti: massimi locali su 5 passi di d, 25 righe e 5 quote; contrasto sulla media di +-50 righe alla stessa quota e allo stesso d")
J = np.where(OK[None], I, 0.0)
mx = (J == maximum_filter(J, size=(5, 25, 5))) & OK[None] & (J > 0)
mx[[0, -1]] = False
loc = uniform_filter1d(J, 101, axis=1) / np.maximum(uniform_filter1d(OK[None].astype(np.float32), 101, axis=1), 1e-6)
idx = np.argwhere(mx); val = J[mx]; con = val / loc[mx]
print(f"   massimi locali {len(val)}; sul terreno: oltre 20 dB {int((dB(val / T) > 20).sum())}, oltre 25 dB {int((dB(val / T) > 25).sum())}, oltre 30 dB {int((dB(val / T) > 30).sum())};"
      f" sul vicinato: oltre 10 dB {int((dB(con) > 10).sum())}, oltre 15 dB {int((dB(con) > 15).sum())}, oltre 20 dB {int((dB(con) > 20).sum())}")
ordine = np.argsort(-val)[:30]
print("    n   riga   est     nord    quota    d    dB terreno  dB vicinato  largo in quota (m)  largo in d (m)  largo in righe")
for n_, o in enumerate(ordine):
    k, r, q = idx[o]
    pq = dB(np.maximum(J[k, r, :], 1e-30)); pd_ = dB(np.maximum(J[:, r, q], 1e-30)); pr = dB(np.maximum(J[k, max(r - 50, 0):r + 51, q], 1e-30))
    lq = attraversa(quote, pq, pq[q] - 3, q, +1) - attraversa(quote, pq, pq[q] - 3, q, -1)
    ld = attraversa(D, pd_, pd_[k] - 3, k, +1) - attraversa(D, pd_, pd_[k] - 3, k, -1)
    ir = min(r, 50); xr = np.arange(len(pr), dtype=float)
    lr = attraversa(xr, pr, pr[ir] - 3, ir, +1) - attraversa(xr, pr, pr[ir] - 3, ir, -1)
    xx = np.load(f"{DERIVATI}/faccia_{NOMI[k]}.npz")["enu"][r, q]
    print(f"   {n_ + 1:2d}  {righe[r]:5d}  {xx[0]:+7.1f} {xx[1]:+7.1f}  {quote[q]:5.1f}  {D[k]:+4.1f}   {dB(val[o] / T):+6.1f}      {dB(con[o]):+6.1f}        {lq:6.1f}            {ld:5.2f}          {lr:5.1f}")
sel = dB(con) > 15
if sel.sum():
    print(f"   i {int(sel.sum())} punti oltre 15 dB sul vicinato: per fascia di altezza " + " ".join(str(int((sel & (quote[idx[:, 2]] >= a_) & (quote[idx[:, 2]] < b_)).sum())) for a_, b_ in FASCE)
          + f"; d mediano {np.median(D[idx[sel, 0]]):+.2f} (da {D[idx[sel, 0]].min():+.1f} a {D[idx[sel, 0]].max():+.1f})")

if len(sys.argv) > 1:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 3, figsize=(27, 9))
    den = np.maximum(OK.sum(1), 1)[None]
    A = np.where(OK.any(1)[None], (J.sum(2) / den), np.nan)                 # (d, riga): media sulle quote
    im = ax[0].imshow(dB(A / T), origin="lower", aspect="auto", cmap="gray", vmin=-6, vmax=26, extent=[righe[0], righe[-1], D[0] - 0.1, D[-1] + 0.1])
    ax[0].set_xlabel("riga della SLC"); ax[0].set_ylabel("rientro d sotto il piano di Petrie (m)"); ax[0].set_title("taglio in distanza lungo la linea, media sulle quote (dB sul terreno)")
    plt.colorbar(im, ax=ax[0], fraction=0.03)
    B = np.where(OK, J[kd], np.nan)
    im = ax[1].imshow(dB(uniform_filter1d(np.nan_to_num(B), 15, axis=0) / T).T, origin="lower", aspect="auto", cmap="gray", vmin=0, vmax=26,
                      extent=[righe[0], righe[-1], quote[0] - 2.5, quote[-1] + 2.5])
    ax[1].set_xlabel("riga della SLC"); ax[1].set_ylabel("quota di fuoco (m)"); ax[1].set_title(f"d = {D[kd]:+.1f} m, media su 15 righe (dB sul terreno)")
    plt.colorbar(im, ax=ax[1], fraction=0.03)
    ax[2].plot(D, ptot, "k-", lw=2, label="tutta la faccia")
    for p, (a_, b_), c in zip(pf[::2], FASCE, ("C0", "C1", "C2", "C3")):
        ax[2].plot(D, p, c + "-", label=f"z {a_:.0f}-{b_:.0f} ovest")
    for p, c in zip(pf[1::2], ("C0", "C1", "C2", "C3")):
        ax[2].plot(D, p, c + "--")
    ax[2].set_xlabel("rientro d (m)"); ax[2].set_ylabel("dB sul terreno"); ax[2].grid(alpha=0.3); ax[2].legend(); ax[2].set_title("profilo in d (tratteggio: meta' est)")
    plt.tight_layout(); plt.savefig(sys.argv[1], dpi=75)
    print("   figura:", sys.argv[1])
