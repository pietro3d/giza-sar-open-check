"""Passo 2n: conto esatto delle due parabole di fase lungo l'apertura attorno all'SCP, con le posizioni vere.
B = ritardo troposferico che cambia con l'elevazione, 2 T_Z / sin(el), rispetto al suo valore al centro.
A = effetto geometrico di mettere a fuoco un bersaglio nel pixel sbagliato: se il ritardo vero e' piu' lungo di
    T0 costante e non lo si corregge, il bersaglio cade T0 piu' lontano, e la storia di distanza di quel pixel ha
    una curvatura diversa.
Si esprime tutto in rad contro la frequenza d'azimut f in cicli per riga della SLC, come fa il passo 2i.
Poi la nitidezza delle tre immagini (mia senza correzioni, mia con tc, SLC) al variare di una parabola aggiunta."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *
from slcgeo import *

P = pvp()
sl = slice(None, None, 100)
t = P.t[sl]; tx = P.tx[sl]; rc = P.rc[sl]
R0, C0 = 59452, 6214


def geom(p):
    return np.linalg.norm(tx - p, axis=1) + np.linalg.norm(rc - p, axis=1)       # andata e ritorno, metri


p0 = rc_to_ecef(R0, C0, UP, 0.0)
s = 0.5 * (tx + rc) - p0; rng = np.linalg.norm(s, axis=1); u = s / rng[:, None]
sin_el = u @ BASIS[2]
ic = np.argmin(rng)
trop = 2.0 * T_Z / sin_el                                                         # andata e ritorno, metri
print(f"SCP: distanza minima {rng[ic]:.1f} m a t = {t[ic]:.3f} s; elevazione centro {np.degrees(np.arcsin(sin_el[ic])):.3f}, bordi {np.degrees(np.arcsin(sin_el[0])):.3f} / {np.degrees(np.arcsin(sin_el[-1])):.3f} gradi")
print(f"troposfera andata e ritorno: centro {trop[ic]:.4f} m, bordi +{(trop[0]-trop[ic])*100:.2f} / +{(trop[-1]-trop[ic])*100:.2f} cm")
# frequenza d'azimut di ogni istante nel pixel: derivata del ritardo lungo le righe (differenza finita di 1 riga)
p_r = rc_to_ecef(R0 + 1, C0, UP, 0.0)
f = -(geom(p_r) - geom(p0)) / LAM_EFF                                             # cicli per riga
f = f - f[ic]
print(f"frequenza d'azimut: da {f[0]:+.4f} a {f[-1]:+.4f} cicli/riga")
K = 2 * np.pi / LAM_EFF


def fit(ph, lim, nome):
    ok = np.abs(f) <= lim
    co = np.polyfit(f[ok], ph[ok], 2)
    res = ph[ok] - np.polyval(co, f[ok])
    print(f"   {nome:34s} |f|<={lim:.2f}: parabola {co[0]:+8.2f} f^2, pendenza {co[1]:+7.3f} rad per ciclo/riga, residuo {res.std():.3f} rad")
    return co[0]


phB = K * (trop - trop[ic])
col_T0 = (T_OBLIQUO_CENTRO) / SP[1]
print(f"T0 = {T_OBLIQUO_CENTRO:.4f} m = {col_T0:.3f} colonne")
ris = {}
for lim in (0.20, 0.30, 0.41):
    b = fit(phB, lim, "B troposfera variabile")
    for ncol, nome in ((col_T0, "A spostamento di T0"), (11.12, "A spostamento di 11,12 colonne"), (1.86, "spostamento di 1,86 colonne"), (-1.86, "spostamento di -1,86 colonne")):
        p1 = rc_to_ecef(R0, C0 + ncol, UP, 0.0)
        d = geom(p0) - geom(p1); d = d - d[ic]
        a = fit(K * d, lim, nome)
        ris[(lim, nome)] = a
    ris[(lim, "B")] = b
    print(f"   somma A(T0) + B = {ris[(lim, 'A spostamento di T0')] + b:+.2f}")
# deriva in azimut fra le due sotto-aperture del passo 2l (centri a 2,504 e 30,369 s), per A + B
p1 = rc_to_ecef(R0, C0 + col_T0, UP, 0.0)
d = geom(p0) - geom(p1); phAB = K * (d - d[ic]) + phB
for nome, ph in (("A + B", phAB), ("solo B", phB), ("solo A", phAB - phB)):
    sh = []
    for tc_ in (2.504, 30.369):
        ok = np.abs(t - tc_) <= 1.5
        co = np.polyfit(f[ok], ph[ok], 1)
        sh.append(co[0] / (2 * np.pi) * SP[0])                                    # metri lungo le righe
    print(f"deriva in azimut prevista fra inizio e fine per {nome}: {sh[1] - sh[0]:+.3f} m (in valore assoluto, sul piano obliquo)")

# nitidezza
def nitidezza(x):
    p = np.abs(x) ** 2
    return float((p ** 2).mean() / p.mean() ** 2)


def con_parabola(x, k):
    ff = np.fft.fftfreq(x.shape[0])
    return np.fft.ifft(np.fft.fft(x, axis=0) * np.exp(-1j * k * ff ** 2)[:, None], axis=0)


ks = np.arange(-200, 200.1, 10)
print("\nnitidezza (momento quarto normalizzato) al variare della parabola k f^2 tolta dall'immagine")
imm = {"mia senza": np.load(f"{DERIVATI}/piena_bp_srp.npy"), "mia tc": np.load(f"{DERIVATI}/piena_bp_srp_tc.npy"),
       "SLC coniugata": np.conj(np.load(f"{DERIVATI}/piena_slc_srp.npy"))}
print("k      " + "  ".join(f"{n:>13s}" for n in imm))
tab = {n: [nitidezza(con_parabola(x, k)) for k in ks] for n, x in imm.items()}
for i, k in enumerate(ks):
    print(f"{k:+6.0f} " + "  ".join(f"{tab[n][i]:13.3f}" for n in imm))
for n in imm:
    i = int(np.argmax(tab[n])); print(f"{n}: massimo {tab[n][i]:.3f} a k = {ks[i]:+.0f}; a k = 0 vale {tab[n][len(ks)//2]:.3f}")
