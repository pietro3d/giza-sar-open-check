"""Copia per il riesame, FFT a 1 thread. Rimossi gli import esterni al calcolo."""
from scipy.signal import ZoomFFT


# replica/registrazione.py righe 2-88
from functools import lru_cache

import numpy as np
from scipy import fft


@lru_cache
def frequenze(shape):
    az, rg = [2 * np.pi * fft.fftfreq(n) for n in shape]
    a, b = np.broadcast_arrays(az[:, None], rg[None, :])
    # Coefficienti di Taylor della DFT locale fino al quarto ordine.
    potenze = [(i, d-i) for d in range(5) for i in range(d+1)]
    import math
    matrice = np.stack([
        ((1j*a)**i * (1j*b)**j / (math.factorial(i)*math.factorial(j))).ravel()
        for i, j in potenze
    ], axis=1)
    return az, rg, np.asarray(potenze), np.ascontiguousarray(matrice)


def picco_locale(cross, step):
    """Massimo DFT circolare, poi quantizzazione con confronto locale esatto."""
    n, na, nr = cross.shape
    az, rg, potenze, matrice = frequenze((na, nr))
    intero = np.abs(fft.ifft2(cross, workers=1)).reshape(n, -1).argmax(axis=1)
    row, col = np.divmod(intero, nr)
    centro = np.stack(((row+na//2) % na-na//2, (col+nr//2) % nr-nr//2), axis=1)
    if np.any(centro):
        cross = cross * np.exp(1j*(centro[:, 0, None, None]*az[None, :, None]
                                   + centro[:, 1, None, None]*rg[None, None, :]))
    coefficienti = cross.reshape(n, -1) @ matrice

    def valori(delta, derivata=(0, 0)):
        ridotte = potenze-np.asarray(derivata)
        use = np.all(ridotte >= 0, axis=1)
        peso = np.ones(use.sum())
        for asse, ordine in enumerate(derivata):
            for k in range(ordine):
                peso *= potenze[use, asse]-k
        return np.sum(coefficienti[:, use]*peso *
                      np.prod(delta[:, None, :]**ridotte[None, use, :], axis=-1), axis=1)

    delta = np.zeros((n, 2))
    for _ in range(3):
        f = valori(delta)
        dy, dx = valori(delta, (1, 0)), valori(delta, (0, 1))
        gy, gx = (d*f.conj() for d in (dy, dx))
        hyy = (valori(delta, (2, 0))*f.conj()+dy*dy.conj()).real
        hxx = (valori(delta, (0, 2))*f.conj()+dx*dx.conj()).real
        hyx = (valori(delta, (1, 1))*f.conj()+dy*dx.conj()).real
        det = hyy*hxx-hyx*hyx
        ok = (det > 0) & (hyy < 0)
        corr = np.stack((hxx*gy.real-hyx*gx.real, hyy*gx.real-hyx*gy.real), axis=-1)
        nuovo = delta-np.divide(corr, det[:, None], out=np.zeros_like(corr), where=ok[:, None])
        delta = np.clip(nuovo, -.75, .75)

    base = np.rint(delta / step)*step
    risultato = np.empty_like(base)
    qualita = np.empty(n)
    # Verifica DFT diretta su 25 nodi della griglia attorno alla stima.
    offset = np.arange(-2, 3)*step
    for i in range(0, n, 32):
        sl = slice(i, i+32)
        a = np.exp(1j*(base[sl, 0, None, None]+offset[None, :, None])*az)
        b = np.exp(1j*(base[sl, 1, None, None]+offset[None, :, None])*rg)
        val = np.abs((a @ cross[sl]) @ b.transpose(0, 2, 1))
        ind = val.reshape(len(val), -1).argmax(axis=1)
        iy, ix = np.divmod(ind, 5)
        risultato[sl] = base[sl]+np.stack((offset[iy], offset[ix]), axis=-1)
        qualita[sl] = val[np.arange(len(val)), iy, ix]
        # Picchi lontani o con verifica al bordo: ricerca DFT gerarchica completa.
        fallback = (np.max(np.abs(delta[sl]), axis=1) > .09) | (iy % 4 == 0) | (ix % 4 == 0)
        if fallback.any():
            idx = i+np.flatnonzero(fallback)
            pos, peak = griglia(cross[idx], np.zeros((len(idx), 2)), .1)
            for fine in (.01, .001, .0001):
                if fine < step:
                    break
                pos, peak = griglia(cross[idx], pos, fine)
            risultato[idx], qualita[idx] = pos, peak
    return centro+risultato, qualita


def griglia(cross, center, step):
    """Raffinamento DFT della cartella 13, con passi decimali successivi."""
    return _upsampled(cross, center, step, 21)


# replica/codice/biondistyle_20260923/chain.py righe 124-137
def _upsampled(cross, center, step, count):
    """Correlazione valutata su una griglia fine attorno a center (pixel, per patch)."""
    n, nr, nc = cross.shape
    offsets = (np.arange(count) - count // 2) * step
    fr, fc = np.fft.fftfreq(nr), np.fft.fftfreq(nc)
    ys = center[:, 0, None] + offsets[None, :]
    xs = center[:, 1, None] + offsets[None, :]
    er = np.exp(2j * np.pi * ys[:, :, None] * fr[None, None, :])
    ec = np.exp(2j * np.pi * xs[:, :, None] * fc[None, None, :])
    values = np.einsum("nyk,nkl,nxl->nyx", er, cross, ec, optimize=True)
    magnitude = np.abs(values)
    iy, ix = np.unravel_index(magnitude.reshape(n, -1).argmax(axis=1), magnitude.shape[1:])
    batch = np.arange(n)
    return np.column_stack((ys[batch, iy], xs[batch, ix])), magnitude[batch, iy, ix]


# traccia.py righe 48-60
def spettro_1hz(slc, frequenze, prf):
    zoom = ZoomFFT(len(slc), (frequenze[0], frequenze[-1]+1), m=len(frequenze), fs=prf)
    spettro = np.empty((len(frequenze), slc.shape[1]), complex)
    for i in range(0, slc.shape[1], 16):
        spettro[:, i:i+16] = zoom(slc[:, i:i+16], axis=0)
    bin_test = np.array([0, len(frequenze)//2, len(frequenze)-1])
    colonne = [0, slc.shape[1]//2, slc.shape[1]-1]
    funzioni = np.exp(-2j*np.pi*frequenze[bin_test, None]*np.arange(len(slc))/prf)
    diretto = funzioni @ slc[:, colonne]
    errore = float(np.linalg.norm(spettro[np.ix_(bin_test, colonne)] - diretto)/np.linalg.norm(diretto))
    if not errore < 2e-8:
        raise ValueError(f"DFT a 1 Hz, errore relativo {errore}")
    return spettro, errore

from pathlib import Path
DATI = Path('ARCHIVIO/42_sette_filtri_20261201/input')

def leggi(r, nr):
    a, na = 0, 76182


    # replica/scene.py righe 73-83
    raw = np.empty((nr, na, 2), dtype=np.uint16)
    for tr in range(r//512, (r+nr-1)//512+1):
        r0, r1 = max(r, tr*512), min(r+nr, (tr+1)*512)
        for tc in range(a//2048, (a+na-1)//2048+1):
            a0, a1 = max(a, tc*2048), min(a+na, (tc+1)*2048)
            c = 4*tc
            tile = np.load(DATI/f'iceye/4806740/ice_r{tr}_c{c}-{min(c+4,149)}.npy', mmap_mode='r')
            raw[r0-r:r1-r, a0-a:a1-a] = tile[r0-tr*512:r1-tr*512, a0-tc*2048:a1-tc*2048]
    amp = (raw[..., 0]*0.00039535450282336611)**4
    fase = raw[..., 1]*9.5875262183254544e-05-np.pi
    return (amp*np.exp(1j*fase)).T.copy()
