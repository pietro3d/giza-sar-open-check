"""Traslazione sintetica nota sul look a 0 Hz del banco 44, soglia 0.005 px."""
import json
from scipy import fft
import numpy as np
from sorgenti import QUI, ORIG
from storico import SERI, leggi, scrivi
from varia_griglia import POS, registrazioni, VARIANTI, reg


def campioni(centri):
    prf = json.loads((ORIG / 'replica/ice/ice_slc.json').read_text())['properties']['iceye:processing_prf']
    # Le stesse frequenze intere del banco 44. Calcolo diretto del solo look centrale.
    f = np.arange(-886, 887)
    for az, rg in centri[POS]:
        sp, _ = reg.spettro_1hz(reg.leggi(rg-64, 128), f, prf)
        b = np.exp(2j*np.pi*np.outer(np.arange(az-64, az+64), f)/prf)/prf
        yield b @ sp


def misura():
    centri, _, _ = leggi(SERI[0])
    x = np.stack(list(campioni(centri)))
    sp = fft.fft2(x)
    w = 2*np.pi*fft.fftfreq(128)
    righe = []
    for asse, omega in enumerate((w[:, None], w[None, :])):
        for passo in (.004, -.004):
            y, z = (fft.ifft2(sp*np.exp(-1j*omega*passo*i)) for i in (1, 2))
            p, q, r = (registrazioni(a, b)[..., asse] for a, b in ((x, y), (y, z), (x, z)))
            for i, variante in enumerate(VARIANTI):
                righe.append(dict(asse=['azimut','range'][asse], passo=passo, versione=variante,
                                  n=len(POS), xy=np.median(p[:,i]), yz=np.median(q[:,i]),
                                  xz=np.median(r[:,i]), errore_xz_max=np.max(abs(r[:,i]-2*passo)),
                                  errore_additivo_mediano=np.median(r[:,i]-p[:,i]-q[:,i])))
    scrivi('taratura.csv', righe)


if __name__ == '__main__':
    misura()
