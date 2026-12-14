"""Dai tasselli alle immagini e alle storie dei punti (retroproiezione).

Contenuto di un tassello (vedi tiles.py): Y[j, c], j tempo lento a FS, c cella di distanza, m = c - NR/2.
Un punto fermo P da':  Y[j, m] = a_P * exp(+j 2 pi SC0 dtau) * D(m - u),  u = dtau / DTAU,
dtau = ritardo andata e ritorno di P meno quello del centro del tassello, D nucleo di Dirichlet con fase
exp(j pi (NS-1)(u-m)/NS). Moltiplicando per exp(+j pi m (NS-1)/NS) il nucleo diventa reale e la fase del punto
vale 2 pi FC_EFF dtau, con FC_EFF = SC0 + (NS-1)/2 * SCSS (centro della banda).
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import scipy.fft as sfft
from comune import *

DTAU = 1.0 / (NS * SCSS)                  # s per cella di distanza (andata e ritorno): c*DTAU/2 = 0,24983 m
FC_EFF = SC0 + 0.5 * (NS - 1) * SCSS
LAM_EFF = C / FC_EFF
# Ritardo troposferico: il file dichiara TDTropoSRP = 1,8615e-8 s costante (2,790 m lungo la linea di vista al centro
# della ripresa). Qui lo si fa variare con l'elevazione, T_Z / sin(el): T_Z = 2,790 m * sin(51,421 gradi).
T_OBLIQUO_CENTRO = 1.8615e-8 * C / 2
T_Z = T_OBLIQUO_CENTRO * np.sin(np.radians(51.421))
# Termine EMPIRICO 'q' (10/11/2026), spento se non richiesto. Con le correzioni 't' e 'c' alla mia immagine resta una
# parabola di fase lungo l'apertura, uguale su tre finestre di terreno a quote e posizioni diverse:
# nitidezza -29 +- 2 (passo 2r), deriva fra sotto-aperture -33 +- 6 (passi 2l e 2q), in rad per (cicli per riga)^2,
# con le righe della SLC (0,04213720695 m). La causa non e' identificata. Si toglie cosi' com'e' misurata.
# E' un termine lento (meno di 0,1 Hz) e comune a tutti i punti: nella differenza piramide meno terreno si cancella.
K_RES = -29.0
PASSO_RIGA_M = 0.04213720695
E_AZ_ENU = np.array([-0.6209639, 0.7838392, 0.0000240])   # asse delle righe della SLC reso orizzontale, nel riferimento locale (da slcgeo, 10/11)

_P = None
def pvp():
    global _P
    if _P is None:
        _P = PVP()
    return _P


class Tassello:
    def __init__(self, nome, prefisso="tile_1004", j0=None, j1=None, dati=None):
        # dati: altro file con la stessa forma e la stessa geometria del tassello (per esempio solo un bersaglio finto)
        self.meta = json.load(open(f"{DERIVATI}/{prefisso}_meta.json"))
        self.z = np.load(dati or f"{DERIVATI}/{prefisso}_{nome}.npy", mmap_mode="r")
        tt = np.load(f"{DERIVATI}/{prefisso}_tempi.npy")
        sl = slice(j0, j1)
        self.z = self.z[sl]; self.t = tt[sl, 1]; self.w = tt[sl, 2]
        self.NR = self.z.shape[1]
        self.c_ecef = enu_to_ecef(np.array(self.meta["tiles_enu"][nome]))[0]
        P = pvp()
        self.tx = np.column_stack([np.interp(self.t, P.t, P.tx[:, i]) for i in range(3)])
        self.rc = np.column_stack([np.interp(self.t, P.t, P.rc[:, i]) for i in range(3)])
        self.r_c = np.linalg.norm(self.tx - self.c_ecef, axis=1) + np.linalg.norm(self.rc - self.c_ecef, axis=1)
        # velocita' radiale del centro (una via, m/s, positiva se il satellite si allontana) ed elevazione del satellite
        self.rdot = np.gradient(self.r_c / 2, self.t) if len(self.t) > 1 else np.zeros(len(self.t))
        s = 0.5 * (self.tx + self.rc) - self.c_ecef
        self.sin_el = (s / np.linalg.norm(s, axis=1)[:, None]) @ BASIS[2]
        self.afrr1 = float(np.median(P.afrr1))
        # frequenza di azimut a cui ogni impulso contribuisce nell'immagine (cicli per riga della SLC, col segno di
        # numpy.fft): f_j = (2 / lambda) * passo_riga * (l_j . e_az), l_j versore dal centro del tassello al satellite,
        # e_az direzione orizzontale delle righe. Vale zero dove la linea di vista e' perpendicolare alle righe.
        e_az = E_AZ_ENU @ BASIS
        self.f_az = (2.0 / LAM_EFF) * PASSO_RIGA_M * ((s / np.linalg.norm(s, axis=1)[:, None]) @ e_az)

    def ritardi(self, corr=""):
        """Ritardi per campione lento, in secondi: (comune a inviluppo e fase, solo inviluppo).
        't' = troposfera, 2 T_Z / (c sin el): l'eco vero arriva piu' tardi del ritardo geometrico.
        'c' = accoppiamento fra distanza e Doppler dell'impulso modulato in frequenza: l'eco di un bersaglio con
              velocita' radiale Rdot esce dal filtro adattato spostato di aFRR1 * Rdot (aFRR1 dal file, = (2/c) fc/K),
              senza che cambi la fase al centro banda. Misurato col passo 2l (10/11/2026)."""
        com = np.zeros(len(self.t)); inv = np.zeros(len(self.t))
        if "t" in corr:
            com = 2.0 * T_Z / (C * self.sin_el)
        if "c" in corr:
            inv = self.afrr1 * self.rdot
        return com, inv

    def fattore_q(self, corr=""):
        """Fattore di fase per campione lento. 'q' = toglie la parabola residua misurata sul terreno (K_RES, empirico)."""
        if "q" in corr:
            return np.exp(-1j * K_RES * self.f_az ** 2)
        return np.ones(len(self.t), np.complex128)

    def dtau(self, p_ecef, js=slice(None)):
        """(Np, Nj) ritardo relativo al centro del tassello, in secondi."""
        p = np.atleast_2d(p_ecef)
        tx, rc = self.tx[js], self.rc[js]
        r = np.linalg.norm(tx[None] - p[:, None], axis=2) + np.linalg.norm(rc[None] - p[:, None], axis=2)
        return (r - self.r_c[js][None]) / C

    def banda_base(self, js=slice(None), c0=0, c1=None):
        """Celle [c0, c1) con il nucleo reso reale. Ritorna (dati, m della prima cella)."""
        c1 = self.NR if c1 is None else c1
        m = np.arange(c0, c1) - self.NR // 2
        ph = 0.5 * m * (NS - 1) / NS
        return np.asarray(self.z[js, c0:c1]) * np.exp(2j * np.pi * (ph - np.rint(ph))).astype(np.complex64)[None], m[0]


def sovracampiona(yb, os_=8):
    """Interpolazione in distanza per riempimento di zeri. yb (Nj, n) -> (Nj, n*os_), passo 1/os_ cella."""
    n = yb.shape[1]
    a = sfft.ifft(sfft.ifftshift(yb, axes=1), axis=1)
    pad = np.zeros((yb.shape[0], n * os_), np.complex64)
    pad[:, :n // 2] = a[:, :n // 2]; pad[:, -(n - n // 2):] = a[:, n // 2:]
    return sfft.fftshift(sfft.fft(pad, axis=1), axes=1) * os_


def retroproietta(T, p_ecef, js=slice(None), os_=8, margine=24, blocco=4000, pesi=None, corr=""):
    """Immagine complessa nei punti p_ecef (Np, 3) usando i tempi js del tassello. Interpolazione lineare sul
    profilo sovracampionato. Somma semplice sui tempi (griglia uniforme), divisa per il numero di tempi."""
    p = np.atleast_2d(p_ecef)
    idx = np.arange(T.z.shape[0])[js]
    # celle necessarie: dai ritardi estremi
    d = T.dtau(p[:: max(1, len(p) // 400)], js) / DTAU
    d3 = T.dtau(p, idx[[0, len(idx) // 2, -1]]) / DTAU      # tutti i punti a inizio, meta' e fine (9/11: il sottocampione saltava gli angoli)
    com, inv = T.ritardi(corr)
    fq = T.fattore_q(corr)
    sh = (com + inv)[idx] / DTAU
    c0 = int(np.floor(min(d.min(), d3.min()) + sh.min())) + T.NR // 2 - margine; c1 = int(np.ceil(max(d.max(), d3.max()) + sh.max())) + T.NR // 2 + margine
    assert c0 >= 0 and c1 <= T.NR, f"punti fuori dal tassello: celle {c0}..{c1}"
    n = c1 - c0; n += n % 2; c1 = c0 + n
    out = np.zeros(len(p), np.complex128)
    w = np.ones(len(idx)) if pesi is None else pesi
    for a in range(0, len(idx), blocco):
        jj = idx[a:a + blocco]
        yb, m0 = T.banda_base(jj, c0, c1)
        g = sovracampiona(yb, os_)                       # (nj, n*os_): colonna q <-> m = m0 + q/os_ (dopo fftshift: vedi sotto)
        # dopo fftshift la colonna q corrisponde a m = m0 + n/2 + (q - n*os_/2)/os_
        for i, j in enumerate(jj):
            dt = T.dtau(p, [j])[:, 0] + com[j]
            q = ((dt + inv[j]) / DTAU - (m0 + n / 2)) * os_ + n * os_ / 2
            q0 = np.floor(q).astype(np.int64); f = (q - q0).astype(np.float32)
            row = g[i]
            v = row[q0] * (1 - f) + row[q0 + 1] * f
            x = FC_EFF * dt
            out += (w[a + i] * fq[j]) * v * np.exp(-2j * np.pi * (x - np.rint(x)))
    return out / w.sum()


def _contributi(T, p_ecef, js, os_, margine, blocco, corr):
    """Generatore: per ogni impulso j usato da' (j, contributo complesso di quell'impulso a ogni punto), con le stesse
    correzioni e la stessa interpolazione di retroproietta. La somma dei contributi divisa per il numero di impulsi e'
    l'immagine di retroproietta con pesi uniformi."""
    p = np.atleast_2d(p_ecef)
    idx = np.arange(T.z.shape[0])[js]
    d = T.dtau(p[:: max(1, len(p) // 400)], js) / DTAU
    d3 = T.dtau(p, idx[[0, len(idx) // 2, -1]]) / DTAU
    com, inv = T.ritardi(corr)
    fq = T.fattore_q(corr)
    sh = (com + inv)[idx] / DTAU
    c0 = int(np.floor(min(d.min(), d3.min()) + sh.min())) + T.NR // 2 - margine; c1 = int(np.ceil(max(d.max(), d3.max()) + sh.max())) + T.NR // 2 + margine
    assert c0 >= 0 and c1 <= T.NR, f"punti fuori dal tassello: celle {c0}..{c1}"
    n = c1 - c0; n += n % 2; c1 = c0 + n
    for a in range(0, len(idx), blocco):
        jj = idx[a:a + blocco]
        yb, m0 = T.banda_base(jj, c0, c1)
        g = sovracampiona(yb, os_)
        for i, j in enumerate(jj):
            dt = T.dtau(p, [j])[:, 0] + com[j]
            q = ((dt + inv[j]) / DTAU - (m0 + n / 2)) * os_ + n * os_ / 2
            q0 = np.floor(q).astype(np.int64); f = (q - q0).astype(np.float32)
            row = g[i]
            x = FC_EFF * dt
            yield j, fq[j] * (row[q0] * (1 - f) + row[q0 + 1] * f) * np.exp(-2j * np.pi * (x - np.rint(x)))


def retroproietta_pesi(T, p_ecef, W, js=slice(None), os_=8, margine=24, blocco=4000, corr=""):
    """Come retroproietta, ma con Nw serie di pesi complessi per impulso: W (Nw, numero di impulsi del tassello).
    Ritorna (Nw, Np), diviso per il numero di impulsi usati (non per la somma dei pesi, che puo' essere zero).
    Con W = exp(-2j pi f t) e' l'immagine spostata in azimut di f: la sagoma della copia di un moto a frequenza f."""
    W = np.atleast_2d(W)
    out = np.zeros((W.shape[0], len(np.atleast_2d(p_ecef))), np.complex128)
    nj = 0
    for j, c in _contributi(T, p_ecef, js, os_, margine, blocco, corr):
        out += W[:, j][:, None] * c[None]
        nj += 1
    return out / nj


def retroproietta_serie(T, p_ecef, nb=16, js=slice(None), os_=8, margine=24, blocco=4000, corr="", pesi=None):
    """Storia nel tempo lento di ogni punto, a blocchi di nb impulsi: (numero di blocchi, Np) complesso, piu' il tempo
    medio di ogni blocco. Ogni blocco e' la somma dei contributi dei suoi impulsi divisa per il numero TOTALE di impulsi:
    la somma sui blocchi e' l'immagine a piena apertura. Solo blocchi interi (la coda si scarta, e si dice quanta).
    NON usare su punti della piramide prima del secondo sigillo (PASSO2_CATENA.md, paragrafi 9 e 11)."""
    idx = np.arange(T.z.shape[0])[js]
    nbl = len(idx) // nb
    j0 = idx[0]
    out = np.zeros((nbl, len(np.atleast_2d(p_ecef))), np.complex64)
    for j, c in _contributi(T, p_ecef, js, os_, margine, blocco, corr):
        b = (j - j0) // nb
        if b < nbl:
            out[b] += c if pesi is None else pesi[j] * c      # pesi: un numero complesso per impulso (bersaglio finto a moto comune)
    tb = T.t[idx[: nbl * nb]].reshape(nbl, nb).mean(axis=1)
    return out / len(idx), tb, len(idx) - nbl * nb


def celle_necessarie(T, p_ecef, js=slice(None), margine=24, corr=""):
    """Intervallo di celle [c0, c1) che retroproietta usa per questi punti e questi tempi (stesso conto)."""
    p = np.atleast_2d(p_ecef)
    idx = np.arange(T.z.shape[0])[js]
    d = T.dtau(p[:: max(1, len(p) // 400)], js) / DTAU
    d3 = T.dtau(p, idx[[0, len(idx) // 2, -1]]) / DTAU
    com, inv = T.ritardi(corr)
    sh = (com + inv)[idx] / DTAU
    c0 = int(np.floor(min(d.min(), d3.min()) + sh.min())) + T.NR // 2 - margine; c1 = int(np.ceil(max(d.max(), d3.max()) + sh.max())) + T.NR // 2 + margine
    n = c1 - c0; n += n % 2; c1 = c0 + n
    assert c0 >= 0 and c1 <= T.NR, f"punti fuori dal tassello: celle {c0}..{c1}"
    return c0, c1


def proietta(T, p_ecef, val, js=slice(None), os_=8, celle=None, margine=24, blocco=500, corr=""):
    """Operatore aggiunto di retroproietta, senza la divisione per il numero di impulsi: dai valori complessi val (Np)
    nei punti p_ecef al loro contributo nel tassello, impulso per impulso. Ritorna (dY, c0, c1): dY (impulsi di js,
    c1 - c0) e' quello che va sommato a z[js, c0:c1]. Stesse correzioni, stessa interpolazione e stesso
    sovracampionamento di retroproietta, percorsi al contrario. Serve a mettere nel grezzo un bersaglio finto.
    NON usare su punti della piramide prima di averlo dichiarato in PASSO2_CATENA.md."""
    p = np.atleast_2d(p_ecef); val = np.asarray(val, np.complex128)
    idx = np.arange(T.z.shape[0])[js]
    c0, c1 = celle if celle is not None else celle_necessarie(T, p, js, margine, corr)
    n = c1 - c0; N = n * os_
    assert n % 2 == 0
    com, inv = T.ritardi(corr); fq = T.fattore_q(corr)
    m = np.arange(c0, c1) - T.NR // 2; m0 = m[0]
    ph = 0.5 * m * (NS - 1) / NS
    fase_m = np.exp(-2j * np.pi * (ph - np.rint(ph)))            # toglie il fattore messo da banda_base
    out = np.zeros((len(idx), n), np.complex64)
    for a in range(0, len(idx), blocco):
        jj = idx[a:a + blocco]
        acc = np.zeros((len(jj), N), np.complex128)
        for i, j in enumerate(jj):
            dt = T.dtau(p, [j])[:, 0] + com[j]
            q = ((dt + inv[j]) / DTAU - (m0 + n / 2)) * os_ + N / 2
            q0 = np.floor(q).astype(np.int64); f = q - q0
            assert q0.min() >= 0 and q0.max() < N - 1, "punti fuori dalle celle date"
            x = FC_EFF * dt
            c = np.conj(fq[j]) * val * np.exp(2j * np.pi * (x - np.rint(x)))
            w0 = c * (1 - f); w1 = c * f
            acc[i] = (np.bincount(q0, w0.real, N) + np.bincount(q0 + 1, w1.real, N)
                      + 1j * (np.bincount(q0, w0.imag, N) + np.bincount(q0 + 1, w1.imag, N)))
        u = sfft.ifft(sfft.ifftshift(acc, axes=1), axis=1) * (N * os_)       # aggiunto di sovracampiona
        a_ = np.concatenate([u[:, :n // 2], u[:, -(n - n // 2):]], axis=1)
        out[a:a + len(jj)] = (sfft.fftshift(sfft.fft(a_, axis=1), axes=1) / n) * fase_m[None]
    return out, c0, c1
