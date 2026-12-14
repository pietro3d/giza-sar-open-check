"""Passo 2f: il tassello di prova (2 s al centro della ripresa, attorno al punto di riferimento) rimesso a fuoco
da me e confrontato con la SLC di Capella ristretta alla stessa porzione di apertura.
Serve a confermare segno, geometria e tempi prima di usare i tasselli completi."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *
from slcgeo import *
from leggi_slc import SLCReader

prefisso = sys.argv[1] if len(sys.argv) > 1 else "tileprova_1004"
T = Tassello("srp", prefisso) if prefisso.startswith("tileprova") else Tassello("srp", prefisso, 15432, 17432)
print("tempi", T.t[0], T.t[-1], "centro", T.t.mean(), "n", len(T.t))
R0, C0 = 59452, 6214
HR, HC, STEP = 1200, 128, 8
rows = np.arange(R0 - HR, R0 + HR + 1, STEP); cols = np.arange(C0 - HC, C0 + HC + 1)
rr, cc = np.meshgrid(rows, cols, indexing="ij")
t0 = time.time()
risultati = {}
for quota in (0.0,):
    p = rc_to_ecef(rr.ravel(), cc.ravel(), UP, quota)
    chk = ecef_to_rc(p); assert np.abs(chk - np.column_stack([rr.ravel(), cc.ravel()])).max() < 1e-6
    img = retroproietta(T, p).reshape(rr.shape)
    risultati[quota] = img
    print(f"retroproiezione quota {quota}: {time.time() - t0:.0f} s, |img| medio {np.abs(img).mean():.4g}")
img = risultati[0.0]

S = SLCReader().window(R0 - HR, 2 * HR + 1, C0 - HC, 2 * HC + 1)
F = np.fft.fft(S, axis=0)
prof = (np.abs(F) ** 2).mean(1)
fr = np.fft.fftfreq(S.shape[0])                       # cicli per campione
ps = np.fft.fftshift(prof); fs = np.fft.fftshift(fr)
sm = np.convolve(ps, np.ones(41) / 41, "same")
sopra = fs[sm > 0.5 * np.median(sm[np.abs(fs) < 0.2])]
print(f"spettro in azimut della SLC: sostegno a meta' altezza da {sopra.min():.4f} a {sopra.max():.4f} cicli/campione, centro {0.5*(sopra.min()+sopra.max()):.4f}")
# porzione di apertura dei miei 2 s: angolo spazzato in quei tempi, dalle posizioni vere
u = T.tx - enu_to_ecef(ecef_to_enu(SCP)[0])[0]; u /= np.linalg.norm(u, axis=1)[:, None]
dth = np.arccos(np.clip(u[0] @ u[-1], -1, 1))
semi = dth / LAM_EFF * SP[0]                           # meta' banda in cicli per campione: (2*dth/lam)/2 * passo
centro = 0.5 * (sopra.min() + sopra.max())
print(f"angolo spazzato nei 2 s: {np.degrees(dth):.4f} gradi -> banda {2*semi:.5f} cicli/campione ({2*semi*S.shape[0]:.0f} campioni di spettro)")


def sottobanda(ctr):
    mask = (np.abs(((fr - ctr + 0.5) % 1.0) - 0.5) <= semi)
    return np.fft.ifft(F * mask[:, None], axis=0)[::STEP]


def corr_int(a, b, bordo=20):
    A = np.abs(a[bordo:-bordo, 8:-8]) ** 2; B = np.abs(b[bordo:-bordo, 8:-8]) ** 2
    A = A - A.mean(); B = B - B.mean()
    return float((A * B).sum() / np.sqrt((A * A).sum() * (B * B).sum()))


def picco_xcorr(a, b, bordo=20):
    A = np.abs(a[bordo:-bordo, 8:-8]) ** 2; B = np.abs(b[bordo:-bordo, 8:-8]) ** 2
    A = A - A.mean(); B = B - B.mean()
    X = np.fft.ifft2(np.fft.fft2(A) * np.conj(np.fft.fft2(B))).real / np.sqrt((A * A).sum() * (B * B).sum())
    i, j = np.unravel_index(np.argmax(X), X.shape)
    di = i if i < X.shape[0] // 2 else i - X.shape[0]; dj = j if j < X.shape[1] // 2 else j - X.shape[1]
    return X.max(), di, dj


for nome, ctr in (("centrata sul sostegno", centro), ("centrata a zero", 0.0)):
    Ss = sottobanda(ctr)
    c0 = corr_int(img, Ss)
    cx, di, dj = picco_xcorr(img, Ss)
    print(f"SLC {nome}: correlazione delle intensita' a scarto zero {c0:.3f}; massimo {cx:.3f} a scarto ({di*STEP} righe, {dj} colonne)")
    for lab, B in (("stessa fase", Ss), ("coniugata", np.conj(Ss))):
        Pm = img[20:-20, 8:-8] * np.conj(B[20:-20, 8:-8])
        Q = np.abs(np.fft.fft2(Pm)) / np.sqrt((np.abs(img[20:-20, 8:-8]) ** 2).sum() * (np.abs(B[20:-20, 8:-8]) ** 2).sum())
        i, j = np.unravel_index(np.argmax(Q), Q.shape)
        fi = np.fft.fftfreq(Q.shape[0])[i]; fj = np.fft.fftfreq(Q.shape[1])[j]
        print(f"    coerenza complessa ({lab}): {Q.max():.3f} con rampa residua {fi:+.4f} cicli/riga di griglia, {fj:+.4f} cicli/colonna")
# controlli negativi: la mia immagine ribaltata
Ss = sottobanda(centro)
print("controlli negativi (devono essere vicini a zero):",
      f"righe ribaltate {corr_int(img[::-1], Ss):.3f}, colonne ribaltate {corr_int(img[:, ::-1], Ss):.3f}, entrambe {corr_int(img[::-1, ::-1], Ss):.3f}")
np.save(f"{DERIVATI}/prova_bp_srp.npy", img); np.save(f"{DERIVATI}/prova_slc_srp_sottobanda.npy", Ss)
