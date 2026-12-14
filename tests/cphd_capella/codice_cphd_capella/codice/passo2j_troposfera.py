"""Passo 2j: la differenza di fase quadratica fra la mia immagine a piena apertura e la SLC e' il ritardo
troposferico che cambia con l'elevazione lungo l'apertura? Tre controlli:
1) quale delle due immagini e' piu' nitida, e se la mia migliora togliendo la parabola misurata;
2) la parabola prevista da un modello 1/sin(elevazione) calcolato con le posizioni vere del satellite;
3) se la differenza cambia con la posizione dentro la finestra (4 blocchi di righe, 2 di colonne)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *
from slcgeo import *

et = sys.argv[1] if len(sys.argv) > 1 else "srp"
SC = 12.98
A = np.load(f"{DERIVATI}/piena_bp_{et}.npy"); B0 = np.load(f"{DERIVATI}/piena_slc_{et}.npy")
MARG = (B0.shape[1] - A.shape[1]) // 2
fc = np.fft.fftfreq(B0.shape[1])
B = np.fft.ifft(np.fft.fft(np.conj(B0), axis=1) * np.exp(-2j * np.pi * fc * SC)[None], axis=1)[:, MARG:MARG + A.shape[1]]
n = A.shape[0]; f = np.fft.fftfreq(n)


def nitidezza(x):
    p = np.abs(x) ** 2
    return float((p ** 2).mean() / p.mean() ** 2), float(np.sort(p.ravel())[-20:].mean() / p.mean())


def fase_az(x, coef):
    return np.fft.ifft(np.fft.fft(x, axis=0) * np.exp(-1j * coef * f ** 2)[:, None], axis=0)


print("1) nitidezza (momento quarto normalizzato; media dei 20 pixel piu' forti sulla media)")
print("   mia com'e'            %.2f  %.0f" % nitidezza(A))
print("   SLC                   %.2f  %.0f" % nitidezza(B))
for k in (40, 60, 70, 76, 80, 82.5, 85, 88, 92, 100, 120):
    print("   mia, tolta %6.1f f^2  %.2f  %.0f" % (k, *nitidezza(fase_az(A, k))))
print("   SLC, aggiunta 82.5 f^2 %.2f  %.0f" % nitidezza(fase_az(B, -82.5)))

# 2) modello
P = pvp()
scp_enu_up = UP
t = P.t[::200]; tx = P.tx[::200]
los = tx - SCP; R = np.linalg.norm(los, axis=1); u = los / R[:, None]
sin_el = u @ UP
ic = np.argmin(R)
print(f"\n2) elevazione all'SCP: centro {np.degrees(np.arcsin(sin_el[ic])):.3f} gradi (t={t[ic]:.3f} s), inizio {np.degrees(np.arcsin(sin_el[0])):.3f}, fine {np.degrees(np.arcsin(sin_el[-1])):.3f}")
# frequenza d'azimut di ogni istante: componente del versore lungo l'asse delle righe della SLC
kaz = (2 / LAM_EFF) * (u @ AX[0]) * SP[0]            # cicli per riga (segno da verificare coi dati)
print(f"   frequenza d'azimut prevista: da {kaz[0]:+.4f} a {kaz[-1]:+.4f} cicli/riga")
m = 1 / sin_el - 1 / sin_el[ic]
print(f"   1/sin(el) - valore al centro: inizio {m[0]:.5f}, fine {m[-1]:.5f}")
for Tc in (2.790, 3.243):
    Tz = Tc * sin_el[ic]
    ph = 4 * np.pi / LAM_EFF * Tz * m
    co = np.polyfit(kaz, ph, 2)
    print(f"   ritardo obliquo al centro {Tc:.3f} m (zenitale {Tz:.3f} m): fase ai bordi {ph[0]:+.2f} / {ph[-1]:+.2f} rad, parabola {co[0]:.1f} f^2 {co[1]:+.2f} f")
np.save(f"{DERIVATI}/tropo_modello.npy", np.column_stack([t, kaz, m, sin_el]))

# misura: spettro incrociato a bin, srotolato seguendo la parabola
w = np.hanning(n)[:, None]
def incrociato(a, b, K=16):
    FA = np.fft.fftshift(np.fft.fft(a * np.hanning(a.shape[0])[:, None], axis=0), axes=0)
    FB = np.fft.fftshift(np.fft.fft(b * np.hanning(a.shape[0])[:, None], axis=0), axes=0)
    ff = np.fft.fftshift(np.fft.fftfreq(a.shape[0]))
    X = (FA * np.conj(FB)).sum(1); PA = (np.abs(FA) ** 2).sum(1); PB = (np.abs(FB) ** 2).sum(1)
    nb = len(ff) // K
    r = lambda v: v[:nb * K].reshape(nb, K).sum(1)
    return ff[:nb * K].reshape(nb, K).mean(1), r(X), np.abs(r(X)) / np.sqrt(r(PA) * r(PB))


def parabola(a, b, K=16, soglia=0.2):
    fb, X, g = incrociato(a, b, K)
    ok = (g > soglia) & (np.abs(fb) < 0.41)
    best = None
    for k in np.arange(40, 130, 0.25):
        z = (X[ok] * np.exp(-1j * k * fb[ok] ** 2))
        # tolta anche una rampa lineare: si cerca col massimo della somma coerente su una griglia di pendenze
        for s in np.arange(-3, 3.01, 0.1):
            v = np.abs((z * np.exp(-1j * s * fb[ok])).sum())
            if best is None or v > best[0]: best = (v, k, s)
    v, k, s = best
    z = X[ok] * np.exp(-1j * (k * fb[ok] ** 2 + s * fb[ok]))
    res = np.angle(z * np.exp(-1j * np.angle(z.sum())))
    return k, s, float(np.sqrt((res ** 2 * g[ok]).sum() / g[ok].sum())), int(ok.sum())


k, s, rms, nok = parabola(A, B)
print(f"\n   misura su tutta la finestra: parabola {k:.2f} f^2, pendenza {s:+.2f} rad per ciclo/riga, residuo {rms:.3f} rad su {nok} bin")
print("3) per blocchi")
for i in range(4):
    sl = slice(i * n // 4, (i + 1) * n // 4)
    k, s, rms, nok = parabola(A[sl], B[sl], K=8)
    print(f"   righe {sl.start:3d}-{sl.stop:3d}: parabola {k:6.2f}, pendenza {s:+.2f}, residuo {rms:.3f} ({nok} bin)")
nc = A.shape[1]
for i in range(2):
    sl = slice(i * nc // 2, (i + 1) * nc // 2)
    k, s, rms, nok = parabola(A[:, sl], B[:, sl])
    print(f"   colonne {sl.start:2d}-{sl.stop:2d}: parabola {k:6.2f}, pendenza {s:+.2f}, residuo {rms:.3f} ({nok} bin)")
# coerenza dopo aver tolto la parabola dalla mia
k, s, rms, nok = parabola(A, B)
Ac = fase_az(A, k)
fb, X, g = incrociato(Ac, B)
print("\n   coerenza per frequenza dopo la correzione:", " ".join(f"{x:.2f}" for x in g[3:-3]))
q = np.abs((Ac * np.conj(B)).sum()) / np.sqrt((np.abs(Ac) ** 2).sum() * (np.abs(B) ** 2).sum())
print(f"   coerenza complessiva dopo la correzione: {q:.3f}")
