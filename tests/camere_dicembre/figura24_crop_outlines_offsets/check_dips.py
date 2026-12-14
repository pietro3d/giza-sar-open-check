"""Reproduces the 52 px (horizontal) and 18 px (vertical) minima from campo24.npz alone. Needs numpy and scipy."""
import numpy as np
from scipy.fft import rfft, irfft

def series(q, mask, kmax):
    # normalised correlation of first differences along axis 0, mean of each transition removed, masked cells excluded
    d = np.diff(q, axis=0)
    ok = mask[1:] & mask[:-1]
    d = (d - (d * ok).sum(axis=1, keepdims=True) / np.maximum(1, ok.sum(axis=1, keepdims=True))) * ok
    n = len(d)
    c = irfft((abs(rfft(d, n=2 * n, axis=0)) ** 2).sum(axis=1), n=2 * n)[:kmax + 1]
    return c / c[0]

f = np.load('campo24.npz')
v, ok = f['v'], f['valido'].astype(bool)          # colour-bar value 0..1, True where no ink or label covers the colours
h = series(v.T, ok.T, 90); w = series(v, ok, 40)
print('horizontal minimum at lag', int(h[2:].argmin()) + 2, round(float(h[2:].min()), 3))
print('vertical minimum at lag', int(w[2:].argmin()) + 2, round(float(w[2:].min()), 3))
print('vertical curve, lags 12-28:', ' '.join(f'{k}:{w[k]:+.3f}' for k in range(12, 29)))
