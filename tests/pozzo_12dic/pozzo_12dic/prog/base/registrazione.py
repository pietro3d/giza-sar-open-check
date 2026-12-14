"""Coregistrazione complessa del riquadro e del nucleo centrali."""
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
    from biondistyle_20260923.chain import _upsampled
    return _upsampled(cross, center, step, 21)


def registra(riferimento, mobile, centri, passo_grosso=.01):
    risultato = []
    for partenza in range(0, len(centri), 32):
        c = centri[partenza:partenza+32]
        r = c[:, 0, None, None]+np.arange(-64, 64)[None, :, None]
        s = c[:, 1, None, None]+np.arange(-64, 64)[None, None, :]
        a, b = riferimento[r, s], mobile[r, s]
        af, bf = [fft.fft2(x, workers=1) for x in (a, b)]
        d, _ = picco_locale(bf * af.conj(), passo_grosso)
        nucleo = (slice(None), slice(52, 76), slice(48, 80))
        an, bn = a[nucleo], b[nucleo].copy()
        cambia = np.any(d != 0, axis=1)
        if cambia.any():
            az, rg, _, _ = frequenze((128, 128))
            correzione = np.exp(1j*(d[cambia, 0, None, None]*az[None, :, None]
                                     + d[cambia, 1, None, None]*rg[None, None, :]))
            bn[cambia] = fft.ifft2(bf[cambia]*correzione, workers=1)[nucleo]
        a2, b2 = [fft.fft2(x, workers=1) for x in (an, bn)]
        residuo, peak = picco_locale(b2*a2.conj(), .0001)
        energia = 24*32*np.sqrt(np.sum(abs(an)**2, axis=(1, 2))*np.sum(abs(bn)**2, axis=(1, 2)))
        qualita = np.divide(peak, energia, out=np.zeros_like(peak), where=energia > 0)
        risultato.append(np.column_stack((d+residuo, qualita, d)))
    return np.concatenate(risultato)
