"""Passo 2r (b): parabola di fase residua lungo l'apertura, misurata dalla nitidezza, su finestre di terreno
retroproiettate alla quota del DEM (passo 2h). Seconda grandezza, indipendente dalla deriva del passo 2l.

Per ogni immagine si toglie una parabola k f^2 (f in cicli per riga) lungo l'azimut e si cerca il k che rende
l'immagine piu' nitida. Due misure di nitidezza: momento quarto normalizzato ed entropia dell'intensita'.
L'errore si stima dividendo le colonne in 4 strisce.
Atteso dalla regressione della deriva sul DEM (passo 2q, D0 = +1,17 m, 0,00976 m per f^2): mia con 'c' circa +120,
mia con 'tc' circa -33. Per la SLC: +37 piu' 3,01 f^2 per ogni metro di quota sopra il suo piano di fuoco (da
verificare: qui si assume il piano orizzontale per l'SCP).
Uso: passo2r_nitidezza.py etichetta[:quota_sopra_SCP] ...
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from comune import *

KS = np.arange(-320, 320.1, 5.0)


def momento4(x):
    p = np.abs(x) ** 2
    return float((p ** 2).mean() / p.mean() ** 2)


def entropia_neg(x):
    p = np.abs(x) ** 2; p = p / p.sum()
    return float((p * np.log(p + 1e-30)).sum())          # meno entropia: cresce con la nitidezza


def scan(x, misura):
    ff = np.fft.fftfreq(x.shape[0])
    X = np.fft.fft(x, axis=0)
    v = np.array([misura(np.fft.ifft(X * np.exp(-1j * k * ff ** 2)[:, None], axis=0)[48:-48]) for k in KS])
    i = int(np.argmax(v))
    if 0 < i < len(KS) - 1:
        d = v[i - 1] - 2 * v[i] + v[i + 1]
        kk = KS[i] + (0.5 * (v[i - 1] - v[i + 1]) / d * (KS[1] - KS[0]) if d != 0 else 0.0)
    else:
        kk = KS[i]
    return kk, v[i], v[len(KS) // 2], v


def sostegno(x):
    P = (np.abs(np.fft.fft(x, axis=0)) ** 2).sum(1); f = np.fft.fftfreq(x.shape[0])
    o = np.argsort(f); P = np.convolve(P[o], np.ones(15) / 15, "same"); f = f[o]
    ok = f[P > 0.3 * np.median(P[np.abs(f) < 0.2])]
    return ok.min(), ok.max()


for arg in sys.argv[1:]:
    et, _, q = arg.partition(":")
    A = np.load(f"{DERIVATI}/piena_bp_{et}.npy"); S = np.conj(np.load(f"{DERIVATI}/piena_slc_{et}.npy"))
    m = (S.shape[1] - A.shape[1]) // 2
    print(f"\n== {et}  mia {A.shape}, SLC {S.shape}" + (f", quota sopra l'SCP {float(q):+.2f} m" if q else ""))
    for nome, x in (("mia", A), ("SLC", S[:, m:m + A.shape[1]])):
        lo, hi = sostegno(x)
        riga = f"{nome:4s} sostegno {lo:+.3f}..{hi:+.3f}"
        for lab, mis in (("momento4", momento4), ("entropia", entropia_neg)):
            k, vmax, v0, v = scan(x, mis)
            n = x.shape[1] // 4
            ks = [scan(x[:, i * n:(i + 1) * n], mis)[0] for i in range(4)]
            riga += f" | {lab}: k = {k:+7.1f} (strisce {' '.join(f'{v_:+.0f}' for v_ in ks)}; media {np.mean(ks):+.1f} +- {np.std(ks, ddof=1) / 2:.1f}), valore {vmax:.4g} contro {v0:.4g} a k=0"
        print(riga)
