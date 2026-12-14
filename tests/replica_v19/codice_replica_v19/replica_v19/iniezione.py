"""Deposito del banco di moto sintetico nello spettro della SLC focalizzata."""

from functools import lru_cache
import json
from pathlib import Path
import sys

import numpy as np


ARCHIVIO = Path('/home/pietro/giza_sar_per_codex')
CAPELLA = Path('/home/pietro/sar/data')
BANCO_OVEST = ARCHIVIO / '25_iniezione_camere_20261117'
BANCO_EST = ARCHIVIO / '26_iceye_20261117'
FREQUENZA = 2.3
C = 299_792_458.0


def _scena(scene):
    nome = str(scene).lower()
    if nome in {'iceye', 'x50', '4806740'}:
        return 'x50'
    if nome in {'1004', '0916'}:
        return nome
    raise ValueError(f'Scena sconosciuta: {scene}')


@lru_cache(maxsize=3)
def _banco(scene):
    # I campionatori dell’archivio leggono il FEM già risolto. Disabilitiamo
    # la scrittura di cache Python anche se l'esecutore non la ha disabilitata.
    sys.dont_write_bytecode = True
    for directory in (BANCO_OVEST, BANCO_EST):
        if str(directory) not in sys.path:
            sys.path.insert(0, str(directory))
    from east_fem import points, sample_east
    from fem import sample_west

    punti = points()
    if scene == 'x50':
        campi = sample_east('fine', punti)[..., 2]
    else:
        punti[:, 0] *= -1
        campi = sample_west('fine', punti)[..., 2]
    return punti, campi[0], campi[1] - campi[0]


def _istante(timestamp, origine):
    a = np.datetime64(timestamp.removesuffix('Z'), 'ns')
    b = np.datetime64(origine.removesuffix('Z'), 'ns')
    return float((a - b) / np.timedelta64(1, 's'))


def _orbita_enu(scene, tempi, durata):
    _banco(scene)
    from east_layover import basis, origin

    if scene == 'x50':
        p = json.loads((BANCO_EST / 'ice_slc.json').read_text())['properties']
        t0 = p['start_datetime']
        t_sat = [_istante(stato['time'], t0) for stato in p['iceye:orbit_states']]
        pos = np.array([stato['position'] for stato in p['iceye:orbit_states']])
        durata_radar = _istante(p['end_datetime'], t0)
        # Il nucleo azimutale scelto è centrato sulla raccolta X50 completa.
        tempi = tempi + (durata_radar - durata) / 2
        pos = np.column_stack([np.interp(tempi, t_sat, v) for v in pos.T])
        segno = 1
        banda_range = 2 * p['iceye:processing_bandwidth_range'] * p['sar:pixel_spacing_range'] / C
    else:
        p = json.loads((CAPELLA / f'meta_{scene}.json').read_text())['collect']['image']
        geom = p['image_geometry']
        poly = geom['antenna_reference_point_polynomial']
        pos = np.column_stack([np.polynomial.polynomial.polyval(tempi, poly[a]['coefficients'])
                               for a in 'xyz'])
        segno = -1
        banda_range = 2 * p['processed_range_bandwidth'] * geom['row_sample_spacing'] / C
    return (pos - origin) @ basis.T, segno, banda_range


def _guadagni(slc, posizioni):
    az, rg = posizioni.T
    a0 = np.minimum(np.floor(az).astype(int), slc.shape[0] - 2)
    r0 = np.minimum(np.floor(rg).astype(int), slc.shape[1] - 2)
    da, dr = az - a0, rg - r0
    return ((1-da) * (1-dr) * slc[a0, r0] + (1-da) * dr * slc[a0, r0+1]
            + da * (1-dr) * slc[a0+1, r0] + da * dr * slc[a0+1, r0+1])


def copertura(scene, forma, proietta_locale):
    """Ritorna le coordinate frazionarie (azimut, range) e la relativa copertura."""
    punti, _, _ = _banco(_scena(scene))
    pixel = np.asarray(proietta_locale(punti.copy()), dtype=float)
    if pixel.shape != (len(punti), 2):
        raise ValueError('La proiezione deve restituire un array (24, 2) in azimut × range')
    coperto = np.all(np.isfinite(pixel) & (pixel >= 0) & (pixel <= np.asarray(forma)-1), axis=1)
    return pixel, coperto


def aggiunta(scene, tempo, slc, proietta_locale, amp_um, fase_rad, banda_valida, fc_hz,
             *, monoeco=False):
    """Spettro FFT2 additivo del moto a 2,3 Hz, sul reticolo azimut × range.

    Il modo ordinario aggiunge il campo differenziale Re meno pieno, normalizzato
    al massimo LOS della camera sui 24 punti, su basamento pieno a 1 µm. Il modo
    monoeco usa il punto 0 della griglia e massimo LOS direttamente pari ad amp_um.
    In entrambi i modi amp_um=0 designa il controllo senza alcuna aggiunta.
    """
    scene = _scena(scene)
    slc = np.asarray(slc)
    tempo = np.asarray(tempo)
    amp = float(amp_um) * 1e-6
    if slc.ndim != 2 or min(slc.shape) < 2:
        raise ValueError('SLC attesa in due dimensioni azimut × range')
    if tempo.shape not in {(slc.shape[0],), (slc.shape[0], 1), slc.shape}:
        raise ValueError('Tempo atteso su azimut o sullo spettro bidimensionale')
    if not (np.isfinite(amp) and 0 <= amp <= .003 and np.isfinite(fase_rad)
            and np.isfinite(fc_hz) and fc_hz > 0):
        raise ValueError('Ampiezza, fase o frequenza RF fuori dominio')
    spettro = np.zeros(slc.shape, dtype=np.complex128)
    if amp == 0:
        return spettro

    if tempo.ndim == 1:
        tempo = tempo[:, None]
    validi = np.broadcast_to(np.asarray(banda_valida, dtype=bool).reshape(-1, 1)
                            if np.ndim(banda_valida) == 1 else banda_valida, slc.shape)
    punti, pieno, differenza = _banco(scene)
    pixel, coperto = copertura(scene, slc.shape, proietta_locale)
    if monoeco:
        coperto[1:] = False
    if not coperto.any():
        raise ValueError('Nessun riflettore prescritto coperto dal ritaglio SLC')

    # Valutiamo il campo LOS su tutta la raccolta, prima di scartare eventuali
    # punti esterni. Interpoliamo solo il campo meccanico, non il tono a 2,3 Hz.
    durate = {'1004': 32.868617740, '0916': 31.847119489, 'x50': 16.193}
    durata = durate[scene]
    t_los = np.linspace(0, durata, 1025)
    pos, segno, banda_range = _orbita_enu(scene, t_los, durata)
    los = pos[:, None, :] - punti
    los /= np.linalg.norm(los, axis=-1, keepdims=True)
    comune = np.einsum('tjd,jd->tj', los, pieno)
    delta = np.einsum('tjd,jd->tj', los, differenza)
    campo = np.full_like(delta, amp) if monoeco else comune*1e-6 + delta*(amp/np.abs(delta).max())
    if np.abs(campo).max() > .003:
        raise ValueError('Moto sintetico oltre 3 mm di picco LOS')
    pixel, campo = pixel[coperto], campo[:, coperto]
    freq_a = np.fft.fftfreq(slc.shape[0])
    freq_r = np.fft.fftfreq(slc.shape[1])
    passaggio_r = np.abs(freq_r) <= banda_range / 2
    frazione = np.count_nonzero(validi[:, passaggio_r]) / validi.size
    if not frazione:
        raise ValueError('Nessun bin nella banda valida')

    # Il guadagno statico di ciascun punto sintetico è il campione complesso
    # bilineare nella SLC. Il fattore corregge la risposta al centro di un
    # singolo impulso per la frazione del reticolo effettivamente in banda.
    guadagni = _guadagni(slc, pixel) / frazione
    fase_a = np.exp(-2j * np.pi * freq_a[:, None] * pixel[None, :, 0])
    fase_r = np.exp(-2j * np.pi * pixel[:, 1, None] * freq_r)
    fase_r[:, ~passaggio_r] = 0
    k_radar = segno * 4 * np.pi * float(fc_hz) / C
    for inizio in range(0, slc.shape[0], 512):
        righe = slice(inizio, inizio+512)
        valido = validi[righe] & passaggio_r[None, :]
        if not np.any(valido):
            continue
        t = tempo[righe].astype(float, copy=True)
        if t.shape[1] == 1:
            dominio = np.any(valido, axis=1, keepdims=True)
        else:
            dominio = valido
        if not np.isfinite(t[dominio]).all():
            raise ValueError('Tempo non finito in banda')
        t[~dominio] = 0
        oscillazione = np.exp(1j * (2*np.pi*FREQUENZA*(t-durata/2) + fase_rad))
        delta_s = np.zeros(valido.shape, dtype=np.complex128)
        for j, gain in enumerate(guadagni):
            inviluppo = np.interp(t, t_los, campo[:, j])
            moto = (inviluppo * oscillazione).real
            modulazione = np.expm1(1j * k_radar * moto)
            delta_s += (gain * fase_a[righe, j, None] * modulazione) * fase_r[j]
        spettro[righe] = np.where(valido, delta_s, 0)
    return spettro
