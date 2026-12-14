"""Catena "in stile Biondi" su Capella PFA: coppie R/O, registrazione complessa, archi, fit W25.

Riferimenti: BiondiProtocol v1.4 congelata e v1.7 (github BiondiProtocol, 17-23/9/2026), commento YouTube
attribuito a Biondi (Hamming, doppia precisione). Regole in 13_biondistyle_camere_20260923/PROTOCOLLO.md.
Nessuna coordinata di camera entra in questo modulo.
"""

from __future__ import annotations

import os
for _key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_key, "8")

import sys
from pathlib import Path

import numpy as np
from scipy import fft

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

from capella_pfa.extract import RasterWindow, prepare_strip
from capella_pfa.metadata import PFAMetadata
from capella_pfa.windows import build_grid
from capella_integrazione.projection import LocalPFAProjection
from geometria_v2.coordinates import PyramidFrame
from inversione_pubblica.geometry import CapellaOrbit

K = 50
W = 25
HALF_ROWS, HALF_COLS = 48, 8          # patch 96 x 16 pixel, circa 4 x 4 m
GRID_STEP = (48, 8)
ARC_RADIUS_M = 12.0
ARC_SAMPLES = 10
ARC_HALF_ANGLE_DEG = 72.0
ZETA_STEP = 0.5
ZETA_MAX = 1400.0
REFERENCE_HAE_M = 75.0
FFT_WORKERS = 16

SCENES = {
    "1004": {"slc": "/home/pietro/sar/data/slc_1004.tif", "meta": "/home/pietro/sar/data/meta_1004.json",
             "roi": (61664, 3104, 7280, 584)},
    "0916": {"slc": "/home/pietro/sar/data/slc_0916.tif", "meta": "/home/pietro/sar/data/meta_0916.json",
             "roi": (64560, 2880, 5400, 496)},
}
STRIP_GUARD_COLS = 256


# ---------------------------------------------------------------- coppie R/O

def bank_times(duration_s, name):
    """Centri nominali (s dall'inizio raccolta) di Riferimento e Offset per le K coppie."""
    t = float(duration_s)
    if name == "P1":
        shift = 0.024932 * t                       # 88,4242545 / 3546,677 Hz
        centers = t / 2 + np.linspace(-0.236044, 0.236044, K) * t   # 837,164 / 3546,677 Hz
        ref, off = centers - shift / 2, centers + shift / 2
    elif name == "P2":
        shift = t / 100
        ref = t / 4 + np.arange(K) * shift
        off = ref + shift
    else:
        raise ValueError("banco non dichiarato")
    half = t / 4
    if np.any(ref - half < -1e-9) or np.any(off + half > t + 1e-9):
        raise ValueError("sotto-apertura fuori raccolta")
    return ref, off, half


def hamming_weights(grid, center_s, half_s):
    relative = (grid.time_s - np.float32(center_s)) / np.float32(half_s)
    inside = grid.support & (relative >= -1) & (relative < 1)
    weights = np.zeros(relative.shape, dtype=np.float64)
    weights[inside] = 0.54 + 0.46 * np.cos(np.pi * relative[inside])
    return weights


class SceneLooks:
    """Spettro complex128 della striscia a tutta altezza azimutale; sotto-aperture ritagliate sulla ROI."""

    def __init__(self, scene, sign):
        spec = SCENES[scene]
        self.scene, self.sign = scene, int(sign)
        self.metadata = PFAMetadata.read(spec["meta"])
        row0, nrow, col0, ncol = spec["roi"]
        rows, cols = self.metadata.image["rows"], self.metadata.image["columns"]
        c0 = max(0, col0 - STRIP_GUARD_COLS)
        c1 = min(cols, col0 + ncol + STRIP_GUARD_COLS)
        self.read_window = RasterWindow(0, rows, c0, c1 - c0)
        self.roi = RasterWindow(row0, nrow, col0, ncol)
        source, spectrum, self.preparation = prepare_strip(Path(spec["slc"]), self.metadata, self.read_window,
                                                           range_tukey=0.5, azimuth_tukey=0.02, workers=2)
        del source
        self.spectrum = spectrum.astype(np.complex128)
        del spectrum
        self.grid = build_grid(self.metadata, self.spectrum.shape, self.sign)
        self.slices = self.roi.slices_inside(self.read_window)

    def look(self, center_s, half_s):
        weighted = self.spectrum * hamming_weights(self.grid, center_s, half_s)
        image = fft.ifft2(weighted, workers=FFT_WORKERS)
        return np.ascontiguousarray(image[self.slices])


# ---------------------------------------------------------------- registrazione

def grid_centers(shape):
    rows = np.arange(HALF_ROWS, shape[0] - HALF_ROWS + 1, GRID_STEP[0])
    cols = np.arange(HALF_COLS, shape[1] - HALF_COLS + 1, GRID_STEP[1])
    rr, cc = np.meshgrid(rows, cols, indexing="ij")
    return np.column_stack((rr.ravel(), cc.ravel())), rows, cols


def _patches(image, centers):
    r = centers[:, 0, None, None] + np.arange(-HALF_ROWS, HALF_ROWS)[None, :, None]
    c = centers[:, 1, None, None] + np.arange(-HALF_COLS, HALF_COLS)[None, None, :]
    return image[r, c]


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


def register(reference, moving, centers):
    """Spostamento (righe, colonne) del contenuto di moving rispetto a reference, a 1/100 di pixel.

    Correlazione complessa non normalizzata; primo stadio +-1 px a 1/10, secondo +-0,1 px a 1/100.
    """
    a = _patches(reference, centers).astype(np.complex128)
    b = _patches(moving, centers).astype(np.complex128)
    cross = np.fft.fft2(b) * np.conj(np.fft.fft2(a))
    coarse = np.abs(np.fft.ifft2(cross))
    n, nr, nc = cross.shape
    iy, ix = np.unravel_index(coarse.reshape(n, -1).argmax(axis=1), (nr, nc))
    start = np.column_stack((np.where(iy >= nr // 2, iy - nr, iy), np.where(ix >= nc // 2, ix - nc, ix))).astype(float)
    first, _ = _upsampled(cross, start, 0.1, 21)
    final, peak = _upsampled(cross, first, 0.01, 21)
    energy = np.sqrt(np.sum(np.abs(a) ** 2, axis=(1, 2)) * np.sum(np.abs(b) ** 2, axis=(1, 2)))
    quality = np.divide(peak, nr * nc * energy, out=np.zeros_like(peak), where=energy > 0)
    return final, quality


# ---------------------------------------------------------------- archi di disturbo

def arc_offsets(row_step_m, col_step_m):
    angles = np.deg2rad(np.linspace(-ARC_HALF_ANGLE_DEG, ARC_HALF_ANGLE_DEG, ARC_SAMPLES))
    d_row = np.rint(ARC_RADIUS_M * np.cos(angles) / row_step_m).astype(int)
    d_col = np.rint(ARC_RADIUS_M * np.sin(angles) / col_step_m).astype(int)
    return [np.column_stack((d_row, d_col)), np.column_stack((-d_row, d_col))]


def geometric_median(points, iterations=100):
    """points (..., m, 2) -> (..., 2), Weiszfeld."""
    estimate = points.mean(axis=-2)
    for _ in range(iterations):
        distance = np.linalg.norm(points - estimate[..., None, :], axis=-1)
        weights = 1.0 / np.maximum(distance, 1e-12)
        estimate = (weights[..., None] * points).sum(axis=-2) / weights.sum(axis=-1)[..., None]
    return estimate


def nuisance(field, offsets):
    """field (K, Ni, Nj, 2) -> G (K, Ni, Nj, 2), NaN dove un arco esce dalla griglia."""
    k, ni, nj, _ = field.shape
    ii, jj = np.meshgrid(np.arange(ni), np.arange(nj), indexing="ij")
    medians = []
    for flank in offsets:
        rows = ii[..., None] + flank[:, 0]
        cols = jj[..., None] + flank[:, 1]
        valid = (rows >= 0) & (rows < ni) & (cols >= 0) & (cols < nj)
        samples = field[:, np.clip(rows, 0, ni - 1), np.clip(cols, 0, nj - 1), :]
        median = geometric_median(samples)
        median[:, ~valid.all(axis=-1), :] = np.nan
        medians.append(median)
    return (medians[0] + medians[1]) / 2


# ---------------------------------------------------------------- geometria Kz

def steering_scale(scene, pair_times_s, rows_native, cols_native):
    """s_k per nodo: Kz_k = s_k / lambda_eff. Restituisce (Ni, Nj, K) rad/m * m."""
    metadata = PFAMetadata.read(SCENES[scene]["meta"])
    orbit = CapellaOrbit(SCENES[scene]["meta"])
    projection = LocalPFAProjection(metadata)
    frame = PyramidFrame(pavement_hae_m=REFERENCE_HAE_M, grid_north_azimuth_deg=0.0)
    up = np.asarray(frame.basis_ecef[2], dtype=float)
    rr, cc = np.meshgrid(rows_native, cols_native, indexing="ij")
    points = projection.row_col_to_plane(np.column_stack((rr.ravel(), cc.ravel())).astype(float),
                                         np.asarray(frame.origin_ecef_m), up)
    t_ref = orbit.duration_s / 2
    p_ref = orbit.positions_at([t_ref])[0]
    velocity = (orbit.positions_at([t_ref + .05])[0] - orbit.positions_at([t_ref - .05])[0]) / .1
    positions = orbit.positions_at(np.asarray(pair_times_s, dtype=float))
    los = p_ref - points
    los /= np.linalg.norm(los, axis=1, keepdims=True)
    e_a = velocity[None, :] - (los @ velocity)[:, None] * los
    e_a /= np.linalg.norm(e_a, axis=1, keepdims=True)
    b_perp = np.einsum("kc,pc->pk", positions - p_ref, e_a)
    ranges = np.linalg.norm(positions[None, :, :] - points[:, None, :], axis=2)
    sin_theta = np.sqrt(1 - np.clip(los @ up, -1, 1) ** 2)
    scale = 4 * np.pi * b_perp / (ranges * sin_theta[:, None])
    return scale.reshape(rr.shape + (len(pair_times_s),)), points.reshape(rr.shape + (3,))


# ---------------------------------------------------------------- fit W25

def zeta_axis():
    return np.arange(0.0, ZETA_MAX + ZETA_STEP / 2, ZETA_STEP)


def w25_focus(q, scale, zeta):
    """q (K, 2) metri, scale (K,), zeta (Z,) -> max_w adjR2 (Z,), finestra vincente (Z,).

    Modello X=[cos(s z), sin(s z)] senza costante, SST centrato, n=50, p=4 (eq. 36-44 BiondiProtocol).
    """
    if not np.isfinite(q).all():
        return np.full(len(zeta), np.nan), np.full(len(zeta), -1)
    phase = np.outer(zeta, scale)
    c, s = np.cos(phase), np.sin(phase)

    def window_sum(values):
        cumulative = np.concatenate((np.zeros(values.shape[:-1] + (1,)), np.cumsum(values, axis=-1)), axis=-1)
        return cumulative[..., W:] - cumulative[..., :-W]

    scc, sss, scs = window_sum(c * c), window_sum(s * s), window_sum(c * s)
    det = scc * sss - scs * scs
    sse = 0.0
    sst = 0.0
    for comp in range(2):
        y = q[:, comp]
        syc, sys_ = window_sum(c * y[None, :]), window_sum(s * y[None, :])
        syy = window_sum((y * y)[None, :])[0]
        sy = window_sum(y[None, :])[0]
        with np.errstate(divide="ignore", invalid="ignore"):
            b1 = (sss * syc - scs * sys_) / det
            b2 = (scc * sys_ - scs * syc) / det
        explained = b1 * syc + b2 * sys_
        sse = sse + (syy[None, :] - explained)
        sst = sst + (syy - sy * sy / W)[None, :]
    n, p = 2 * W, 4
    with np.errstate(divide="ignore", invalid="ignore"):
        r2 = 1 - sse / sst
        adjusted = 1 - (1 - r2) * (n - 1) / (n - p - 1)
    adjusted[~np.isfinite(adjusted)] = np.nan
    degenerate = det < 1e-9 * np.maximum(scc * sss, 1e-300)
    adjusted[degenerate] = np.nan
    best = np.nanargmax(np.where(np.isfinite(adjusted), adjusted, -np.inf), axis=1)
    focus = adjusted[np.arange(len(zeta)), best]
    focus[~np.isfinite(adjusted).any(axis=1)] = np.nan
    return focus, best
