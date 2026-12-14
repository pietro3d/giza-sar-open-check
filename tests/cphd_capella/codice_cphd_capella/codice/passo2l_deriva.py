"""Passo 2l: la portante che uso nella retroproiezione e' quella giusta? Prova interna, senza la SLC.

Due sotto-aperture simmetriche (inizio e fine della ripresa, 3 s l'una) sulla stessa griglia orizzontale attorno al
centro di un tassello. Se la portante usata e' giusta, ogni punto del piano cade nello stesso posto nelle due
immagini. Se e' sbagliata di eps = df/f, in ogni sotto-apertura il punto si sposta lungo la direzione trasversale
alla linea di vista di quel momento, e la direzione ruota fra inizio e fine: resta uno scarto in distanza
proporzionale alla distanza in azimut del tassello dal punto di riferimento della ripresa (SRP).
Un errore di quota sposta invece in azimut, non in distanza (aperture simmetriche).

La previsione per un dato eps si calcola qui dalla geometria: Q - P = eps * (l'.P)/(l'.n) * n, con l versore
scena-satellite al centro della sotto-apertura, l' la sua derivata, n orizzontale e perpendicolare a l, P posizione
rispetto all'SRP.

Controllo positivo (df != 0): i dati del tassello vengono moltiplicati per exp(+j 2 pi df dTOA_centro), cioe' si
simula un grezzo con portante vera SC0 + df mentre la catena continua a usare SC0. L'approssimazione e' che il
fattore valga per tutto il tassello come per il suo centro (errore: una scala eps attorno al centro, media nulla).

Uso: passo2l_deriva.py tassello [quota_m] [df_Hz] [etichetta o -] [correzioni: t, c, tc]
"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import scipy.fft as sfft
from scipy.ndimage import uniform_filter
from bp import *
from slcgeo import AX, UP

nome = sys.argv[1]
quota = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
df = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
corr = sys.argv[5] if len(sys.argv) > 5 else ""
et = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "-" else f"{nome}_q{quota:g}_df{df / 1e6:g}" + (f"_{corr}" if corr else "")
JA, JB = (1000, 4000), (28865, 31865)
L_AZ, L_GR, D_AZ, D_GR = 120.0, 120.0, 0.25, 0.20
MAX_AZ, MAX_GR = 25.0, 8.0                      # ricerca dello scarto, metri

e_az = AX[0] - (AX[0] @ UP) * UP; e_az /= np.linalg.norm(e_az)          # azimut, orizzontale (meno la velocita')
e_gr = AX[1] - (AX[1] @ UP) * UP; e_gr /= np.linalg.norm(e_gr)          # distanza al suolo, lontano dal radar
assert abs(e_az @ e_gr) < 1e-4

a = (np.arange(int(L_AZ / D_AZ)) - int(L_AZ / D_AZ) // 2) * D_AZ
g = (np.arange(int(L_GR / D_GR)) - int(L_GR / D_GR) // 2) * D_GR
aa, gg = np.meshgrid(a, g, indexing="ij")


def immagine(j0, j1):
    T = Tassello(nome, "tile_1004", j0, j1)
    p = T.c_ecef + quota * UP + aa.ravel()[:, None] * e_az + gg.ravel()[:, None] * e_gr
    if df != 0.0:
        r_srp = np.linalg.norm(T.tx - SRP_ECF, axis=1) + np.linalg.norm(T.rc - SRP_ECF, axis=1)
        x = df * (T.r_c - r_srp) / C
        T.z = (np.asarray(T.z) * np.exp(2j * np.pi * (x - np.rint(x)))[:, None]).astype(np.complex64)
    img = retroproietta(T, p, corr=corr).reshape(aa.shape)
    # geometria della sotto-apertura vista dal centro del tassello
    c = T.c_ecef + quota * UP
    s = 0.5 * (T.tx + T.rc) - c
    l = s / np.linalg.norm(s, axis=1)[:, None]
    lm = l[len(l) // 2]; dl = (l[-1] - l[0]) / (T.t[-1] - T.t[0])
    n = np.cross(UP, lm); n /= np.linalg.norm(n)
    P = c - SRP_ECF
    k = (dl @ P) / (dl @ n)                       # spostamento per unita' di eps, lungo n (metri)
    squint = np.degrees(np.arctan2(lm @ e_az, -(lm @ AX[1])))
    return img, k * n, squint, (T.t[0], T.t[-1])


def prepara(img, modo):
    i = uniform_filter(np.abs(img) ** 2, 5)
    return np.sqrt(i) if modo == "amp" else np.log(i + 1e-3 * np.median(i))


def scarto(A, B, ma, mg):
    """Spostamento d (pixel: azimut, distanza) tale che B(y) ~ A(y - d). Picco della correlazione, parabola."""
    x = A - A.mean(); y = B - B.mean()
    w = np.hanning(A.shape[0])[:, None] * np.hanning(A.shape[1])[None]
    x = x * w; y = y * w
    cc = sfft.ifft2(sfft.fft2(y) * np.conj(sfft.fft2(x))).real / np.sqrt((x ** 2).sum() * (y ** 2).sum())
    cc = np.fft.fftshift(cc)
    cy, cx = A.shape[0] // 2, A.shape[1] // 2
    ma = min(ma, cy - 2); mg = min(mg, cx - 2)
    sub = cc[cy - ma:cy + ma + 1, cx - mg:cx + mg + 1]
    i, j = np.unravel_index(np.argmax(sub), sub.shape)
    def par(m, c, p):
        d = m - 2 * c + p
        return 0.0 if d == 0 else 0.5 * (m - p) / d
    di = par(sub[i - 1, j], sub[i, j], sub[i + 1, j]) if 0 < i < sub.shape[0] - 1 else 0.0
    dj = par(sub[i, j - 1], sub[i, j], sub[i, j + 1]) if 0 < j < sub.shape[1] - 1 else 0.0
    return i - ma + di, j - mg + dj, float(sub[i, j])


t0 = time.time()
IA, dA, sqA, tA = immagine(*JA)
IB, dB, sqB, tB = immagine(*JB)
np.save(f"{DERIVATI}/deriva_{et}_A.npy", IA.astype(np.complex64)); np.save(f"{DERIVATI}/deriva_{et}_B.npy", IB.astype(np.complex64))
T0 = Tassello(nome, "tile_1004", 0, 2)
P = T0.c_ecef + quota * UP - SRP_ECF
ris = dict(tassello=nome, quota=quota, df=df, corr=corr, x_az=float(P @ e_az), y_gr=float(P @ e_gr), squint=[float(sqA), float(sqB)],
           tempi=[list(map(float, tA)), list(map(float, tB))], secondi=round(time.time() - t0, 1))
# previsione per unita' di eps (B meno A), in metri al suolo
dd = dB - dA
ris["previsto_per_eps"] = [float(dd @ e_az), float(dd @ e_gr)]
eps = df / FC_EFF
ris["previsto_controllo"] = [float(dd @ e_az) * eps, float(dd @ e_gr) * eps]
ris["previsto_eps_0052"] = [float(dd @ e_az) * 0.0052, float(dd @ e_gr) * 0.0052]
ma, mg = int(MAX_AZ / D_AZ), int(MAX_GR / D_GR)
for modo in ("amp", "log"):
    A, B = prepara(IA, modo), prepara(IB, modo)
    da, dg, pk = scarto(A, B, ma, mg)
    ris[modo] = dict(az_m=da * D_AZ, gr_m=dg * D_GR, picco=pk)
    # quattro quadranti, dopo aver tolto lo scarto intero globale
    ia, ig = int(round(da)), int(round(dg))
    na, ng = A.shape[0] // 2, A.shape[1] // 2
    q = []
    for qa in (0, 1):
        for qg in (0, 1):
            a0, g0 = qa * na, qg * ng
            a1, g1 = a0 + ia, g0 + ig
            if a1 < 0 or g1 < 0 or a1 + na > A.shape[0] or g1 + ng > A.shape[1]:
                lo_a, lo_g = max(0, -ia), max(0, -ig)
                hi_a, hi_g = min(A.shape[0], A.shape[0] - ia), min(A.shape[1], A.shape[1] - ig)
                a0 = min(max(a0, lo_a), hi_a - na); g0 = min(max(g0, lo_g), hi_g - ng)
                a1, g1 = a0 + ia, g0 + ig
            ra, rg, pq = scarto(A[a0:a0 + na, g0:g0 + ng], B[a1:a1 + na, g1:g1 + ng], 40, 20)
            q.append([(ia + ra) * D_AZ, (ig + rg) * D_GR, pq])
    q = np.array(q)
    ris[modo]["quadranti_az_m"] = [round(float(v), 3) for v in q[:, 0]]
    ris[modo]["quadranti_gr_m"] = [round(float(v), 3) for v in q[:, 1]]
    ris[modo]["quadranti_picco"] = [round(float(v), 3) for v in q[:, 2]]
json.dump(ris, open(f"{DERIVATI}/deriva_{et}.json", "w"), indent=1)
print(json.dumps(ris))
