"""Passo 2r (c): differenza di parabola fra la mia immagine e la SLC di Capella sulle finestre di terreno del
passo 2r, dallo spettro incrociato in azimut. Terza grandezza, per controllare i valori di nitidezza (mia meno SLC).

Per ogni etichetta: scarto in colonne dalla correlazione delle intensita', poi ricerca di scarto in righe d e
parabola k che rendono massima |somma_f X(f) exp(-j 2 pi f d) exp(-j k f^2)|, con X lo spettro incrociato sommato
sulle colonne. k e' la parabola della mia immagine meno quella della SLC (stessa convenzione di passo2r_nitidezza).
L'errore viene da 4 strisce di colonne.
Uso: passo2r_incrociato.py etichetta ...
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.ndimage import uniform_filter
from comune import *

DS = np.arange(-6, 6.001, 0.05)
KS = np.arange(-340, 340.1, 2.0)


def allinea(A, B0):
    """Scarto in righe (intero) e in colonne (frazionario) fra la mia immagine e la SLC, dalla correlazione delle
    intensita' lisciate lungo le righe (le due immagini hanno fuochi diversi). Lo scarto in righe c'e' perche' le
    due catene hanno scale in azimut diverse dello 0,52%: cresce con la distanza in azimut dall'SCP.
    Ritorna (righe, colonne, correlazione, A ritagliata, SLC allineata e ritagliata)."""
    marg = (B0.shape[1] - A.shape[1]) // 2
    a = uniform_filter(np.abs(A) ** 2, (15, 1)); b = uniform_filter(np.abs(B0) ** 2, (15, 1))
    best = (-2, 0, 0)
    for dr in range(-90, 91):
        r0, r1 = max(0, -dr), min(A.shape[0], A.shape[0] - dr)
        x = a[r0:r1]; x = x - x.mean(); nx = np.sqrt((x * x).sum())
        for dc in range(-marg + 2, marg - 1):
            y = b[r0 + dr:r1 + dr, marg + dc:marg + dc + A.shape[1]]; y = y - y.mean()
            v = float((x * y).sum() / (nx * np.sqrt((y * y).sum())))
            if v > best[0]: best = (v, dr, dc)
    _, dr, dc = best
    r0, r1 = max(0, -dr), min(A.shape[0], A.shape[0] - dr)
    Ac = A[r0:r1]; Bc = B0[r0 + dr:r1 + dr]
    fc = np.fft.fftfreq(B0.shape[1]); FB = np.fft.fft(Bc, axis=1)
    x = uniform_filter(np.abs(Ac) ** 2, (15, 1)); x = x - x.mean()
    fine = (-2, 0.0)
    for s in np.arange(-dc - 1.5, -dc + 1.501, 0.05):       # la traslazione di Fourier sposta nel verso opposto al ritaglio
        y = uniform_filter(np.abs(np.fft.ifft(FB * np.exp(-2j * np.pi * fc * s)[None], axis=1)[:, marg:marg + A.shape[1]]) ** 2, (15, 1))
        y = y - y.mean()
        v = float((x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum()))
        if v > fine[0]: fine = (v, s)
    B = np.fft.ifft(FB * np.exp(-2j * np.pi * fc * fine[1])[None], axis=1)[:, marg:marg + A.shape[1]]
    return dr, fine[1], fine[0], Ac, B


def stima(a, b):
    m = a.shape[0]; w = np.hanning(m)[:, None]
    FA = np.fft.fft(a * w, axis=0); FB = np.fft.fft(b * w, axis=0); ff = np.fft.fftfreq(m)
    ok = np.abs(ff) < 0.40
    X = (FA * np.conj(FB)).sum(1)[ok]; f = ff[ok]
    Z = X[None] * np.exp(-1j * KS[:, None] * f[None] ** 2)                 # (k, f)
    E = np.exp(-2j * np.pi * f[None] * DS[:, None])                        # (d, f)
    V = np.abs(Z @ E.T)                                                    # (k, d)
    i, j = np.unravel_index(np.argmax(V), V.shape)
    k = KS[i]
    if 0 < i < len(KS) - 1:
        d2 = V[i - 1, j] - 2 * V[i, j] + V[i + 1, j]
        if d2 != 0: k += 0.5 * (V[i - 1, j] - V[i + 1, j]) / d2 * (KS[1] - KS[0])
    g = V[i, j] / np.sqrt((np.abs(FA[ok]) ** 2).sum() * (np.abs(FB[ok]) ** 2).sum())
    return DS[j], k, g


for et in sys.argv[1:]:
    A = np.load(f"{DERIVATI}/piena_bp_{et}.npy"); B0 = np.conj(np.load(f"{DERIVATI}/piena_slc_{et}.npy"))
    dr, sc, ci, A, B = allinea(A, B0)
    d, k, g = stima(A, B)
    n = A.shape[1] // 4
    ks = [stima(A[:, i * n:(i + 1) * n], B[:, i * n:(i + 1) * n])[1] for i in range(4)]
    print(f"{et:8s} scarto {sc:+6.2f} colonne, {dr:+4d} {d:+5.2f} righe (correlazione intensita' {ci:.3f}); mia meno SLC k = {k:+7.1f}"
          f" (strisce {' '.join(f'{v:+.0f}' for v in ks)}; media {np.mean(ks):+.1f} +- {np.std(ks, ddof=1) / 2:.1f}); coerenza {g:.3f}")
