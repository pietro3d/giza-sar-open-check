"""Geometria e lettura a finestra, con scene complesse in ordine azimut × range."""
from datetime import datetime
import json
from pathlib import Path
import sys

import numpy as np
import rasterio
from rasterio.windows import Window
from scipy import fft
from scipy.signal.windows import tukey

ARCHIVIO = Path('/home/pietro/giza_sar_per_codex')
CODICE = ARCHIVIO / '03_codice/cheope_calibrazione'
ICE = ARCHIVIO / '26_iceye_20261117'
DATI = Path('/mnt/d/giza_sar_dati')
sys.path[:0] = [str(CODICE), str(ICE)]
from capella_pfa.metadata import PFAMetadata
from capella_integrazione.projection import LocalPFAProjection
from geometria_v2.coordinates import PyramidFrame, geodetic_to_ecef
from inversione_pubblica.geometry import CapellaOrbit

FRAME = PyramidFrame(pavement_hae_m=75., grid_north_azimuth_deg=0.)
ORIGINE = np.array(FRAME.origin_ecef_m)
BASE = np.array(FRAME.basis_ecef)
LAMBDA = .0807


def enu(lat, lon, hae):
    return (np.array(geodetic_to_ecef(lat, lon, hae))-ORIGINE)@BASE.T


class Scena:
    def __init__(self, nome):
        self.nome = nome
        if nome == 'X50':
            import east_layover
            self.proietta = lambda enu_: east_layover.to_raster(enu_)[:, ::-1]
            p = json.loads((ICE/"ice_slc.json").read_text())["properties"]
            self.passo = np.array([p['sar:pixel_spacing_azimuth'], p['sar:pixel_spacing_range']])
            self.prf = p['iceye:processing_prf']
            self.banda = .746*self.prf
            self.T = 16.193
            self.fc = p['sar:center_frequency']
            self.limiti = np.array([[0, 12800], [76182, 14336]])
            utc = lambda t: datetime.fromisoformat(t.replace('Z', '+00:00')).timestamp()
            stati = p['iceye:orbit_states']
            centro = (utc(p['start_datetime'])+utc(p['end_datetime']))/2
            tempo = [utc(s['time'])-centro+self.T/2 for s in stati]
            pos = np.array([s['position'] for s in stati])
            self.posizioni = lambda t: np.stack([np.interp(t, tempo, v) for v in pos.T], axis=-1)
        else:
            meta = Path(f'/home/pietro/sar/data/meta_{nome}.json')
            self.meta = PFAMetadata.read(meta)
            proiezione = LocalPFAProjection(self.meta)
            self.proietta = lambda enu_: proiezione.ecef_to_row_col(ORIGINE+enu_@BASE)
            self.tif = DATI / f'capella/slc_{nome}.tif'
            self.T = self.meta.duration_s
            self.banda = self.meta.image['processed_azimuth_bandwidth']
            self.fc = self.meta.fc_hz
            self.passo = proiezione.spacing
            self.limiti = np.array([[0, 0], [self.meta.image['rows'], self.meta.image['columns']]])
            self.posizioni = CapellaOrbit(meta).positions_at

    def leggi(self, inizio, fine):
        a, r = inizio
        na, nr = fine-inizio
        if self.nome != 'X50':
            with rasterio.Env(GDAL_CACHEMAX=64*1024**2):
                with rasterio.open(self.tif) as ds:
                    complesso = ds.read(1, window=Window(r, a, nr, na), out_dtype='complex64')
            return complesso.astype(np.complex128)*self.meta.image['scale_factor']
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

    def tempi_spettrali(self, shape):
        fa = fft.fftfreq(shape[0])
        if self.nome == 'X50':
            t = np.linspace(0, self.T, 8001)
            pos = (self.posizioni(t)-ORIGINE)@BASE.T
            los = pos/np.linalg.norm(pos, axis=1, keepdims=True)
            az = np.cross(los[len(t)//2], [0., 0., 1.])
            az /= np.linalg.norm(az)
            curva = 2*self.fc/299792458.*self.passo[0]*(los@az)
            curva -= curva[len(t)//2]
            assert np.all(np.diff(curva) > 0)
            tempo = np.interp(-fa[:, None], curva, t, left=-1., right=self.T+1.)
            valido = (np.abs(fa[:, None]) <= .373) & (tempo >= 0) & (tempo <= self.T)
            return tempo, valido
        fr = fft.fftfreq(shape[1], self.passo[1])
        alpha = np.arctan2(-fa[:, None]/self.passo[0], self.meta.carrier_cycles_m-fr[None, :])
        t = self.meta.time_at_alpha(alpha)
        return np.nan_to_num(t), np.isfinite(t)

    def verso_range(self, centro):
        test = np.asarray(centro)+np.array([[0., 0., 0.], [1., 0., 0.], [0., 1., 0.]])
        rc = self.proietta(test)
        da = rc[1:, 0]-rc[0, 0]
        dr = rc[1:, 1]-rc[0, 1]
        verso = np.array([-da[1], da[0]])
        verso /= np.linalg.norm(verso)
        return verso if verso@dr > 0 else -verso

    def kz(self, punti, tempi):
        medio = self.T/2
        p = self.posizioni(np.array([medio]))[0]
        v = np.diff(self.posizioni(np.array([medio-.05, medio+.05])), axis=0)[0]/.1
        sito = ORIGINE+punti@BASE
        los = p-sito
        los /= np.linalg.norm(los, axis=1, keepdims=True)
        ea = v-(los@v)[:, None]*los
        ea /= np.linalg.norm(ea, axis=1, keepdims=True)
        pos = self.posizioni(tempi)
        bp = ea@(pos-p).T
        r = np.linalg.norm(pos[None, :, :]-sito[:, None, :], axis=-1)
        sint = np.sqrt(1-(los@BASE[2])**2)
        return (4*np.pi/LAMBDA)*bp/(r*sint[:, None])


def limiti_tile(scena, centri):
    margine = np.array([256, 160])
    inz = np.maximum(scena.limiti[0], centri.min(axis=0)-margine)
    fin = np.minimum(scena.limiti[1], centri.max(axis=0)+margine+1)
    return inz, fin


def prepara(scena, centri):
    inz, fin = limiti_tile(scena, centri)
    a = scena.leggi(inz, fin)
    if not np.isfinite(a).all() or not a.any():
        raise ValueError('Tassello SLC mancante, nullo o non finito')
    rastrema = [tukey(n, alpha) for n, alpha in zip(a.shape, (.12, .25))]
    a *= rastrema[0][:, None]*rastrema[1][None, :]
    a = np.pad(a, [(0, fft.next_fast_len(n)-n) for n in a.shape])
    sp = fft.fft2(a, workers=2)
    t, valido = scena.tempi_spettrali(a.shape)
    return inz, a, sp, t, valido
