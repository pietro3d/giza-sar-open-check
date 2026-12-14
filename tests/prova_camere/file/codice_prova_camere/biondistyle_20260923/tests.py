"""Controlli sintetici prima dei dati reali (PROTOCOLLO.md, sezione 'Controlli sintetici')."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from biondistyle_20260923 import chain


def fourier_shift(image, dy, dx):
    fy = np.fft.fftfreq(image.shape[0])[:, None]
    fx = np.fft.fftfreq(image.shape[1])[None, :]
    return np.fft.ifft2(np.fft.fft2(image) * np.exp(-2j * np.pi * (fy * dy + fx * dx)))


def _speckle(shape, seed):
    rng = np.random.default_rng(seed)
    speckle = rng.normal(size=shape) + 1j * rng.normal(size=shape)
    fy = np.abs(np.fft.fftfreq(shape[0]))[:, None]
    fx = np.abs(np.fft.fftfreq(shape[1]))[None, :]
    return np.fft.ifft2(np.fft.fft2(speckle) * ((fy < .3) & (fx < .3)))


def test_registration():
    """Algoritmo: spostamento circolare della singola patch, errore <= 0,01 px e segno giusto."""
    speckle = _speckle((400, 160), 1)
    centers, _, _ = chain.grid_centers(speckle.shape)
    reference = chain._patches(speckle, centers)
    worst = 0.0
    for dy, dx in ((0.37, -0.21), (-1.63, 0.84), (2.05, -0.02), (0.004, 0.003)):
        moved = np.array([fourier_shift(p, dy, dx) for p in reference])
        cross = np.fft.fft2(moved) * np.conj(np.fft.fft2(reference))
        n, nr, nc = cross.shape
        coarse = np.abs(np.fft.ifft2(cross))
        iy, ix = np.unravel_index(coarse.reshape(n, -1).argmax(axis=1), (nr, nc))
        start = np.column_stack((np.where(iy >= nr // 2, iy - nr, iy), np.where(ix >= nc // 2, ix - nc, ix))).astype(float)
        first, _ = chain._upsampled(cross, start, 0.1, 21)
        final, _ = chain._upsampled(cross, first, 0.01, 21)
        error = np.abs(final - [dy, dx]).max()
        worst = max(worst, error)
        assert error <= 0.01, (dy, dx, error)
    return worst


def edge_bias():
    """Diagnostica, senza soglia: spostamento dell'intera immagine, patch non finestrate."""
    speckle = _speckle((400, 160), 1)
    centers, _, _ = chain.grid_centers(speckle.shape)
    rows = []
    for dy, dx in ((0.37, -0.21), (-1.63, 0.84), (0.5, 0.5)):
        shifts, _ = chain.register(speckle, fourier_shift(speckle, dy, dx), centers)
        rows.append({"vero": [dy, dx], "medio": shifts.mean(axis=0).round(4).tolist(),
                     "rapporto_medio": (shifts.mean(axis=0) / [dy, dx]).round(3).tolist()})
    return rows


def test_depth():
    rng = np.random.default_rng(2)
    zeta = chain.zeta_axis()
    scale = np.linspace(-1.7, 1.7, chain.K) + rng.normal(scale=0.005, size=chain.K)
    zeta0 = 312.3
    phase = scale * zeta0
    q = np.column_stack((0.8 * np.cos(phase) + 0.3 * np.sin(phase), -0.5 * np.cos(phase) + 0.6 * np.sin(phase)))
    q += rng.normal(scale=0.2, size=q.shape)
    focus, _ = chain.w25_focus(q, scale, zeta)
    peak = zeta[np.nanargmax(focus)]
    resolution = 2 * np.pi / np.ptp(scale[:chain.W])
    assert abs(peak - zeta0) <= resolution, (peak, zeta0, resolution)
    return peak, zeta0, resolution


def test_nuisance():
    rng = np.random.default_rng(3)
    field = rng.normal(size=(chain.K, 20, 25, 2))
    constant = np.array([0.7, -0.3])
    offsets = chain.arc_offsets(2.0, 2.0)
    g = chain.nuisance(field * 0 + constant, offsets)
    inside = np.isfinite(g[..., 0])
    assert inside.any()
    assert np.allclose(g[inside], constant)
    q = (field + constant) - chain.nuisance(field + constant, offsets)
    q0 = field - chain.nuisance(field, offsets)
    assert np.allclose(q[np.isfinite(q)], q0[np.isfinite(q0)])
    return int(inside.sum())


if __name__ == "__main__":
    print("registrazione (circolare): errore massimo px", test_registration())
    print("compressione ai bordi (diagnostica):", edge_bias())
    print("profondita: picco, vero, risoluzione", test_depth())
    print("disturbo: nodi validi", test_nuisance())
    print("TUTTI I CONTROLLI SINTETICI SUPERATI")
