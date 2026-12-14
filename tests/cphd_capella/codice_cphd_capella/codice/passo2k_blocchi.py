"""Passo 2k: dopo aver tolto dalla mia immagine la parabola troposferica, come cambia la differenza con la SLC
dentro la finestra? Per blocchi di righe: scarto in azimut (righe) e parabola residua.
Uso: passo2k_blocchi.py [etichetta] [parabola] [scarto_colonne] [blocchi]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from comune import *

et = sys.argv[1] if len(sys.argv) > 1 else "srp"
K2 = float(sys.argv[2]) if len(sys.argv) > 2 else 82.5
SC = float(sys.argv[3]) if len(sys.argv) > 3 else 12.98
NB = int(sys.argv[4]) if len(sys.argv) > 4 else 8
A = np.load(f"{DERIVATI}/piena_bp_{et}.npy"); B0 = np.load(f"{DERIVATI}/piena_slc_{et}.npy")
MARG = (B0.shape[1] - A.shape[1]) // 2
fc = np.fft.fftfreq(B0.shape[1])
B = np.fft.ifft(np.fft.fft(np.conj(B0), axis=1) * np.exp(-2j * np.pi * fc * SC)[None], axis=1)[:, MARG:MARG + A.shape[1]]
n = A.shape[0]; f = np.fft.fftfreq(n)
A = np.fft.ifft(np.fft.fft(A, axis=0) * np.exp(-1j * K2 * f ** 2)[:, None], axis=0)


def stima(a, b):
    """Scarto in righe e parabola residua fra a e b (stesse dimensioni), dal loro spettro incrociato in azimut."""
    m = a.shape[0]; w = np.hanning(m)[:, None]
    FA = np.fft.fft(a * w, axis=0); FB = np.fft.fft(b * w, axis=0); ff = np.fft.fftfreq(m)
    X = (FA * np.conj(FB)).sum(1)
    ok = np.abs(ff) < 0.40
    best = None
    for d in np.arange(-6, 6.001, 0.05):               # scarto in righe
        z = X[ok] * np.exp(-2j * np.pi * ff[ok] * d)
        for k in np.arange(-40, 40.01, 2.0):
            v = np.abs((z * np.exp(-1j * k * ff[ok] ** 2)).sum())
            if best is None or v > best[0]: best = (v, d, k)
    v, d, k = best
    g = v / np.sqrt((np.abs(FA[ok]) ** 2).sum() * (np.abs(FB[ok]) ** 2).sum())
    return d, k, g


d, k, g = stima(A, B)
print(f"tutta la finestra: scarto {d:+.2f} righe, parabola residua {k:+.1f}, coerenza {g:.3f}")
print("blocco di righe  scarto(righe)  parabola residua  coerenza")
cen, sc = [], []
for i in range(NB):
    sl = slice(i * n // NB, (i + 1) * n // NB)
    d, k, g = stima(A[sl], B[sl])
    cen.append(0.5 * (sl.start + sl.stop) - n / 2); sc.append(d)
    print(f"  {sl.start:4d}-{sl.stop:4d}   {d:+.2f}   {k:+6.1f}   {g:.3f}")
co = np.polyfit(cen, sc, 1)
print(f"scarto in funzione della riga: {co[0]*1000:+.3f} righe ogni 1000 righe (fattore di scala {1+co[0]:.6f}), al centro {co[1]:+.3f}")
nc = A.shape[1]
for i in range(4):
    sl = slice(i * nc // 4, (i + 1) * nc // 4)
    d, k, g = stima(A[:, sl], B[:, sl])
    print(f"  colonne {sl.start:2d}-{sl.stop:2d}: scarto {d:+.2f} righe, parabola {k:+.1f}, coerenza {g:.3f}")
