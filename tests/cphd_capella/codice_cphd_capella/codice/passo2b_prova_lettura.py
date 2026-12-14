"""Passo 2b: prima lettura del segnale. 4.096 impulsi al centro (0,4 s).
Controlli: velocita' di lettura, statistica dei campioni, dove sta l'energia in distanza, e la convenzione di segno
(il verso della deriva in distanza di cio' che ha Doppler positivo deve essere quello previsto dal modello
fase = +2 pi f dTOA, compressione con FFT diretta)."""
import sys, time
import numpy as np
from scipy import fft
from comune import *

P = PVP()
n0 = int(np.argmin(P.r_srp)); NB = 4096; a = n0 - NB // 2
t = time.time()
raw = np.fromfile(CPHD, dtype=">i2", count=NB * NS * 2, offset=SIGNAL_OFFSET + a * NS * 4).reshape(NB, NS, 2)
dt = time.time() - t
print(f"letti {raw.nbytes/1e6:.0f} MB in {dt:.1f} s ({raw.nbytes/1e6/dt:.0f} MB/s)")
print("campioni: min", raw.min(), "max", raw.max(), "valori distinti (su 1 impulso):", len(np.unique(raw[0])),
      "media I,Q:", raw[..., 0].mean().round(3), raw[..., 1].mean().round(3), "rms:", raw.std().round(2))
x = (raw[..., 0].astype(np.float32) + 1j * raw[..., 1].astype(np.float32)) * P.amp[a:a + NB, None].astype(np.float32)
del raw
pw_f = (np.abs(x) ** 2).mean(0)
print("potenza lungo la frequenza (20 blocchi, relativa):", np.round(pw_f.reshape(20, -1).mean(1) / pw_f.mean(), 2))
rc = fft.fftshift(fft.fft(x, axis=1, workers=16), axes=1)          # ritardo crescente con l'indice, 0 al centro
del x
prof = (np.abs(rc) ** 2).mean(0)
bins = np.arange(NS) - NS // 2
occ = prof > 0.1 * np.median(prof[np.abs(bins) < 5000])
print(f"energia fra i bin {bins[occ].min()} e {bins[occ].max()} (atteso circa +-7.050 = +-11,75 us); passo {C/2/(NS*SCSS):.5f} m")
blk = prof[NS // 2 - 7040: NS // 2 + 7040].reshape(16, -1).mean(1)
print("potenza in distanza, 16 blocchi dal vicino al lontano (dB sul massimo):", np.round(10 * np.log10(blk / blk.max()), 1))
for name, p in [("centro Cheope", (0, 0, 0)), ("cima", (0, 0, 138.5))]:
    d = P.dtoa(enu_to_ecef(p)[0], slice(a, a + NB))
    print(f"  {name}: bin atteso {d.mean()*NS*SCSS:8.1f}")
# segno: deriva in distanza contro Doppler
half = NB // 2
tt = P.t[a:a + NB]; dT = tt[half:].mean() - tt[:half].mean(); prf = 1 / np.diff(tt).mean()
sel = slice(NS // 2 - 6000, NS // 2 + 6000)
rd = [np.abs(fft.fftshift(fft.fft(rc[h][:, sel], axis=0, workers=16), axes=0)) ** 2 for h in (slice(0, half), slice(half, NB))]
fd = (np.arange(half) - half // 2) * prf / half
for lo, hi in [(600, 1400), (-1400, -600), (1400, 2400), (-2400, -1400), (-100, 100)]:
    m = (fd >= lo) & (fd < hi)
    A = rd[0][m] - rd[0][m].mean(1, keepdims=True); B = rd[1][m] - rd[1][m].mean(1, keepdims=True)
    xc = fft.irfft(np.conj(fft.rfft(A, axis=1)) * fft.rfft(B, axis=1), axis=1).sum(0)
    lags = np.r_[0:60, -60:0]; v = np.r_[xc[:60], xc[-60:]]
    k = int(np.argmax(v)); exp_ = fd[m].mean() * dT / FC * NS * SCSS
    print(f"  Doppler {lo:6d}..{hi:6d} Hz: deriva misurata {lags[k]:4d} bin, attesa {exp_:+6.1f} bin")
