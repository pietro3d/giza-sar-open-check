"""Passo 2i: confronto a piena apertura fra la mia immagine e la SLC di Capella sulla stessa griglia.
Spettro incrociato lungo l'azimut: modulo = coerenza per frequenza (cioe' per porzione di apertura), fase = differenza
di fase fra le due catene lungo l'apertura. Uso: passo2i_confronto_piena.py [etichetta] [scarto_colonne]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from comune import *

et = sys.argv[1] if len(sys.argv) > 1 else "srp"
SC = float(sys.argv[2]) if len(sys.argv) > 2 else 12.98
A = np.load(f"{DERIVATI}/piena_bp_{et}.npy"); B0 = np.load(f"{DERIVATI}/piena_slc_{et}.npy")
MARG = (B0.shape[1] - A.shape[1]) // 2
fc = np.fft.fftfreq(B0.shape[1])


def sposta(b, s):
    return np.fft.ifft(np.fft.fft(b, axis=1) * np.exp(-2j * np.pi * fc * s)[None], axis=1)


def taglia(b):
    return b[:, MARG:MARG + A.shape[1]]


def coer(a, b):
    Pm = a * np.conj(b)
    Q = np.abs(np.fft.fft2(Pm)) / np.sqrt((np.abs(a) ** 2).sum() * (np.abs(b) ** 2).sum())
    i, j = np.unravel_index(np.argmax(Q), Q.shape)
    return Q.max(), np.fft.fftfreq(Q.shape[0])[i], np.fft.fftfreq(Q.shape[1])[j]


def cint(a, b):
    a = np.abs(a) ** 2; b = np.abs(b) ** 2
    a = a - a.mean(); b = b - b.mean()
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))


print("forme", A.shape, B0.shape, "margine", MARG)
for lab, Bx in (("SLC com'e'", B0), ("SLC coniugata", np.conj(B0))):
    best = max((coer(A, taglia(sposta(Bx, s)))[0], s) for s in np.arange(SC - 1.0, SC + 1.001, 0.05))
    q, fi, fj = coer(A, taglia(sposta(Bx, best[1])))
    print(f"{lab}: coerenza massima {q:.3f} a scarto {best[1]:.2f} colonne, rampa residua {fi:+.4f} cicli/riga {fj:+.4f} cicli/colonna")
ci = max((cint(A, taglia(sposta(B0, s))), s) for s in np.arange(SC - 1.0, SC + 1.001, 0.05))
print(f"correlazione delle intensita' massima {ci[0]:.3f} a {ci[1]:.2f} colonne")

B = taglia(sposta(np.conj(B0), SC))
n = A.shape[0]
w = np.hanning(n)[:, None]
FA = np.fft.fftshift(np.fft.fft(A * w, axis=0), axes=0); FB = np.fft.fftshift(np.fft.fft(B * w, axis=0), axes=0)
f = np.fft.fftshift(np.fft.fftfreq(n))
PA = (np.abs(FA) ** 2).sum(1); PB = (np.abs(FB) ** 2).sum(1)


def sostegno(P):
    sm = np.convolve(P, np.ones(15) / 15, "same")
    ok = f[sm > 0.3 * np.median(sm[np.abs(f) < 0.2])]
    return ok.min(), ok.max()


print("sostegno in azimut (cicli/riga): mio %.3f..%.3f, SLC coniugata %.3f..%.3f" % (*sostegno(PA), *sostegno(PB)))
X = (FA * np.conj(FB)).sum(1)
K = 16                                              # bin di frequenza mediati
nb = n // K
Xb = X[:nb * K].reshape(nb, K).sum(1); PAb = PA[:nb * K].reshape(nb, K).sum(1); PBb = PB[:nb * K].reshape(nb, K).sum(1)
fb = f[:nb * K].reshape(nb, K).mean(1)
g = np.abs(Xb) / np.sqrt(PAb * PBb)
ph = np.angle(Xb)
print("freq  coerenza  fase(rad)  potenza mia/SLC (dB)")
for i in range(nb):
    print(f"{fb[i]:+.3f}  {g[i]:.3f}  {ph[i]:+.3f}  {10*np.log10(PAb[i]/PBb[i]):+.1f}")
ok = g > 0.5
if ok.sum() > 6:
    phu = np.unwrap(ph[ok]); x = fb[ok]
    for grado in (1, 2, 3):
        co = np.polyfit(x, phu, grado, w=g[ok])
        res = phu - np.polyval(co, x)
        print(f"polinomio di grado {grado}: coefficienti {np.array2string(co, precision=3)}; residuo rms {res.std():.3f} rad")
    co = np.polyfit(x, phu, 2, w=g[ok])
    xe = max(abs(x.min()), abs(x.max()))
    print(f"termine quadratico ai bordi del sostegno (|f|={xe:.3f}): {co[0]*xe**2:+.3f} rad; pendenza {co[1]:+.3f} rad per ciclo/riga = {co[1]/(2*np.pi):+.3f} righe di scarto in azimut")
