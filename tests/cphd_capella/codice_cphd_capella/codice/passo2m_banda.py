"""Passo 2m: quale parte dei 600 MHz del grezzo ha usato la SLC di Capella?
Usa i due file del passo 2f (2 s al centro della ripresa, coerenza 0,87 con la SLC). Le colonne hanno passo
c/(2 * 600 MHz), quindi lo spettro lungo le colonne copre esattamente 600 MHz.
Nella mia immagine la frequenza spaziale nu (cicli/colonna) corrisponde alla radiofrequenza FC_EFF - nu * 600 MHz
(la fase di un punto lungo le colonne e' exp(-j 2 pi f DTAU c), e FC_EFF * DTAU = 16 giri esatti per colonna).
Si allinea la SLC (coniugata, spostata di SC colonne, tolta la rampa residua lungo le colonne), poi per ogni nu:
potenza mia, potenza SLC, coerenza fra le due. La banda in cui la coerenza e' alta e' la banda vera della SLC,
espressa nelle radiofrequenze del grezzo.
Uso: passo2m_banda.py [scarto_colonne]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *

SC = float(sys.argv[1]) if len(sys.argv) > 1 else 12.98
A = np.load(f"{DERIVATI}/prova_bp_srp.npy"); B0 = np.load(f"{DERIVATI}/prova_slc_srp_sottobanda.npy")
nc = A.shape[1]; fc = np.fft.fftfreq(nc)
B = np.conj(np.fft.ifft(np.fft.fft(B0, axis=1) * np.exp(-2j * np.pi * fc * SC)[None], axis=1))
BW_COL = 1.0 / DTAU                                   # Hz coperti dallo spettro lungo le colonne
print(f"forme {A.shape} {B.shape}; banda coperta dalle colonne {BW_COL/1e6:.3f} MHz; FC_EFF*DTAU = {FC_EFF*DTAU:.6f} giri per colonna")
bordo, bc = 20, 24
a = A[bordo:-bordo, bc:-bc]; b = B[bordo:-bordo, bc:-bc]
Pm = a * np.conj(b)
NPAD = 4096
Q = np.abs(np.fft.fft(Pm.sum(0) * 0 + (Pm).sum(0), NPAD))    # rampa lungo le colonne (somma sulle righe, poi FFT)
# la rampa lungo le righe va tolta prima di sommare: si cerca in due dimensioni
Q2 = np.abs(np.fft.fft2(Pm, s=(Pm.shape[0] * 4, NPAD)))
i, j = np.unravel_index(np.argmax(Q2), Q2.shape)
fi = np.fft.fftfreq(Q2.shape[0])[i]; fj = np.fft.fftfreq(NPAD)[j]
coe = Q2.max() / np.sqrt((np.abs(a) ** 2).sum() * (np.abs(b) ** 2).sum())
print(f"coerenza {coe:.3f} con rampa residua {fi:+.5f} cicli/riga di griglia, {fj:+.5f} cicli/colonna (= {fj*BW_COL/1e6:+.2f} MHz)")
rr = np.arange(A.shape[0])[:, None]; cc = np.arange(nc)[None]
# B allineata nel contenuto: stessa rampa di A
Bc = B * np.exp(2j * np.pi * (fi * rr + fj * cc))
a = A[bordo:-bordo]; b = Bc[bordo:-bordo]
w = np.hanning(nc)[None]
FA = np.fft.fftshift(np.fft.fft(a * w, axis=1), axes=1); FB = np.fft.fftshift(np.fft.fft(b * w, axis=1), axes=1)
nu = np.fft.fftshift(fc)
PA = (np.abs(FA) ** 2).sum(0); PB = (np.abs(FB) ** 2).sum(0); X = (FA * np.conj(FB)).sum(0)
K = 4
nb = nc // K
r = lambda v: v[:nb * K].reshape(nb, K).sum(1)
nub = nu[:nb * K].reshape(nb, K).mean(1)
g = np.abs(r(X)) / np.sqrt(r(PA) * r(PB))
rf = (FC_EFF - nub * BW_COL) / 1e9
print("nu(cicli/col)  RF del grezzo (GHz)  potenza mia  potenza SLC  coerenza  fase")
pa = r(PA) / r(PA).max(); pb = r(PB) / r(PB).max()
for k in np.argsort(rf):
    print(f"{nub[k]:+.3f}  {rf[k]:.4f}  {pa[k]:.3f}  {pb[k]:.3f}  {g[k]:.3f}  {np.angle(r(X)[k]):+.2f}")


def bordi(v, x, frazione=0.5):
    o = np.argsort(x); x = x[o]; v = v[o]
    s = v > frazione * np.median(v[v > 0.5 * v.max()])
    return x[s].min(), x[s].max()


print("banda a meta' altezza, in RF del grezzo (GHz): mia %.4f-%.4f; SLC (potenza) %.4f-%.4f; coerenza %.4f-%.4f"
      % (*bordi(pa, rf), *bordi(pb, rf), *bordi(g, rf)))
# la stessa cosa senza togliere la rampa lungo le colonne: dove sta la potenza della SLC nelle sue colonne
FB0 = np.fft.fftshift(np.fft.fft(B[bordo:-bordo] * w, axis=1), axes=1); PB0 = r((np.abs(FB0) ** 2).sum(0)); PB0 /= PB0.max()
print("SLC coniugata com'e' (senza rampa): potenza a meta' altezza fra nu = %.3f e %.3f cicli/colonna" % bordi(PB0, nub))
