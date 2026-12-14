"""Passo 2g: lo scarto in distanza fra la mia immagine (dal grezzo) e la SLC di Capella, misurato al decimo di
colonna, con la coerenza complessa dopo l'allineamento. Usa i due file salvati dal passo 2f."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from comune import *

A = np.load(f"{DERIVATI}/prova_bp_srp.npy"); B = np.load(f"{DERIVATI}/prova_slc_srp_sottobanda.npy")
print("forme", A.shape, B.shape)
PASSO = 0.24982704840665435
nc = A.shape[1]; fc = np.fft.fftfreq(nc)


def sposta(b, s):
    """b spostata di s colonne verso le colonne crescenti (contenuto della colonna c -> colonna c + s)."""
    return np.fft.ifft(np.fft.fft(b, axis=1) * np.exp(-2j * np.pi * fc * s)[None], axis=1)


def coer(a, b, bordo=20, bc=24):
    a = a[bordo:-bordo, bc:-bc]; b = b[bordo:-bordo, bc:-bc]
    Pm = a * np.conj(b)
    Q = np.abs(np.fft.fft2(Pm)) / np.sqrt((np.abs(a) ** 2).sum() * (np.abs(b) ** 2).sum())
    i, j = np.unravel_index(np.argmax(Q), Q.shape)
    return Q.max(), np.fft.fftfreq(Q.shape[0])[i], np.fft.fftfreq(Q.shape[1])[j]


def cint(a, b, bordo=20, bc=24):
    a = np.abs(a[bordo:-bordo, bc:-bc]) ** 2; b = np.abs(b[bordo:-bordo, bc:-bc]) ** 2
    a = a - a.mean(); b = b - b.mean()
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))


print("scarto  corr.intensita'  coerenza  rampa(righe, colonne)")
best = None
for s in np.arange(10.0, 16.01, 0.25):
    Bs = sposta(B, s)
    ci = cint(A, Bs); q, fi, fj = coer(A, Bs)
    print(f"{s:6.2f}  {ci:6.3f}  {q:6.3f}  {fi:+.4f} {fj:+.4f}")
    if best is None or q > best[0]: best = (q, s, ci, fi, fj)
q, s0, ci, fi, fj = best
fine = [(coer(A, sposta(B, s))[0], s) for s in np.arange(s0 - 0.3, s0 + 0.301, 0.02)]
q1, s1 = max(fine)
print(f"massimo della coerenza {q1:.3f} a scarto {s1:.2f} colonne = {s1*PASSO:.3f} m lungo la linea di vista")
ci_fine = [(cint(A, sposta(B, s)), s) for s in np.arange(s0 - 1, s0 + 1.001, 0.02)]
c1, sc1 = max(ci_fine)
print(f"massimo della correlazione delle intensita' {c1:.3f} a scarto {sc1:.2f} colonne = {sc1*PASSO:.3f} m")
# uniformita': tre terzi lungo le righe
n = A.shape[0]
for k in range(3):
    sl = slice(k * n // 3, (k + 1) * n // 3)
    f = [(cint(A[sl], sposta(B[sl], s), bordo=4), s) for s in np.arange(s1 - 1.5, s1 + 1.501, 0.05)]
    print(f"  terzo {k} delle righe: massimo {max(f)[0]:.3f} a {max(f)[1]:.2f} colonne")
# conto del ritardo troposferico dichiarato nel grezzo
TD = 1.86151479e-08
print(f"TDTropoSRP dichiarato nel grezzo: {TD:.4e} s andata e ritorno = {TD*C/2:.3f} m = {TD*C/2/PASSO:.2f} colonne")
