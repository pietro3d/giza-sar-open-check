"""Ablazione della griglia grossolana su 7 posizioni della prova 45. Unità in pixel."""
import json
from concurrent.futures import ProcessPoolExecutor
from scipy import fft
import numpy as np
from sorgenti import QUI, ORIG
from storico import SERI, leggi, scrivi, metriche, errore, rms
import copia42 as reg

POS = [0, 37, 74, 111, 131, 140, 148]
VARIANTI = ['storica', 'az_fine', 'az_spento', 'solo_nucleo', 'passo_grezzo']
NUCLEO = np.s_[:, 52:76, 48:80]


def registrazioni(a, b):
    """Come registrazione.py 98-112, con d variabile. Stessi dati e griglia fine."""
    af, bf = [fft.fft2(x, workers=1) for x in (a, b)]
    cross = bf * af.conj()
    d, _ = reg.picco_locale(cross, 0.01)
    d2, _ = reg.picco_locale(cross, 0.0001)
    az, rg, _, _ = reg.frequenze((128,128))
    fft_nucleo_conj = fft.fft2(a[NUCLEO], workers=1).conj()

    def comb(displ):
        bn = b[NUCLEO].copy()
        idx = np.any(displ != 0, axis=1)
        if idx.any():
            shift = (displ[idx, 0, None, None] * az[None, :, None]
                     + displ[idx, 1, None, None] * rg[None, None, :])
            bn[idx] = fft.ifft2(bf[idx] * np.exp(1j*shift), workers=1)[NUCLEO]
        fine, _ = reg.picco_locale(fft.fft2(bn, workers=1)*fft_nucleo_conj, 0.0001)
        return displ + fine

    az_fine = np.column_stack((d2[:, 0], d[:, 1]))
    az_spento = d * [0, 1]
    return np.stack((comb(d), comb(az_fine), comb(az_spento), comb(0*d), d), axis=1)


def una_posizione(centro):
    az, rg = centro
    prf = json.loads((ORIG / 'replica/ice/ice_slc.json').read_text())['properties']['iceye:processing_prf']
    # K=3360. Look da -1680 a +1680, semiampiezza 886.425 a passi interi.
    f = np.arange(-2566, 2567)
    sp, _ = reg.spettro_1hz(reg.leggi(rg-64, 128), f, prf)
    b = np.exp(2j*np.pi*np.outer(np.arange(az-64, az+64), f)/prf)/prf
    output = [np.empty((3361-gap, len(VARIANTI), 2)) for gap in (1, 2)]
    for i in range(0, 3360, 32):
        stop = min(3361, i+34)
        looks = np.empty((stop-i, 128, 128), complex)
        looks[0] = b[:, i:i+1773] @ sp[i:i+1773]
        for j in range(i, stop-1):
            looks[j-i+1] = looks[j-i] - np.outer(b[:, j], sp[j])
            looks[j-i+1] += np.outer(b[:, j+1773], sp[j+1773])
        for gap, serie in enumerate(output, 1):
            n = min(len(serie)-i, 32)
            serie[i:i+n] = registrazioni(looks[:n], looks[gap:gap+n])
    return output


def principale():
    centri, y1, y2 = leggi(SERI[0])
    with ProcessPoolExecutor(max_workers=2) as ex:
        coppie = list(ex.map(una_posizione, centri[POS]))
    uno, due = (np.stack(d, axis=1) for d in zip(*coppie))
    diff = max(abs(y[:, POS] - t[:, :, 0]).max() for y, t in zip((y1,y2), (uno,due)))
    if diff > 1e-10:
        raise ValueError(f'La ri-registrazione diverge da 44/45 di {diff} pixel')
    np.savez_compressed(QUI / 'ri_registrazione.npz', uno=uno, due=due, pos=POS, varianti=VARIANTI)
    analizza(uno, due, diff)


def analizza(uno, due, diff):
    righe = [metriche(nome, asse, uno[:, :, i], due[:, :, i])
             for i, nome in enumerate(VARIANTI[:-1]) for asse in (0,1)]
    scrivi('varianti.csv', righe)
    impatto = []
    for gap, t in enumerate((uno, due),1):
        d = t[:, :, -1, 0]
        sposta = d != 0
        delta = (t[:, :, 0, 0] - t[:, :, 2, 0])[sposta]
        guadagno = delta / d[sposta]
        impatto.append(dict(gap=gap, n=d.size, d_az_nonzero=sposta.sum(),
                            d_rg_nonzero=(t[:, :, -1, 1]!=0).sum(),
                            guadagno_mediano=np.median(guadagno), guadagno_p05=np.quantile(guadagno,.05),
                            guadagno_p95=np.quantile(guadagno,.95)))
    scrivi('impatto.csv', impatto)
    e = errore(uno, due)[..., 0]
    t = e[..., 0]
    d = e[..., -1]
    salti = abs(t) > 0.005
    grossi = abs(d) > 0.005
    scrivi('salti.csv', [dict(n=t.size, max_disaccordo_px=diff, salti=salti.sum(), salti_d=grossi.sum(),
                            diversi=np.sum(salti!=grossi), opposti=np.sum(t*d < -1e-5),
                            rms_e=rms(t), rms_e_meno_delta_d=rms(t-d),
                            mediana_rapporto=np.median(t[grossi]/d[grossi]))])
    scrivi('per_posizione.csv', [metriche(f'{nome}_P{p}', 0, uno[:, j:j+1, i], due[:, j:j+1, i])
                                 for j,p in enumerate(POS) for i,nome in enumerate(VARIANTI)])


if __name__ == '__main__':
    principale()
