"""Two-dimensional PFA windows, with explicit time and sign conventions."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.fft import fftfreq

from .metadata import C_M_S, PFAMetadata


@dataclass(frozen=True)
class LookSpec:
    center: float
    half_width: float
    domain: str = "time_s"
    shape: str = "hann"

    def __post_init__(self):
        if not np.isfinite(self.center) or not np.isfinite(self.half_width) or self.half_width <= 0:
            raise ValueError("Finite center and positive half width required")
        if self.domain not in ("time_s", "angle_rad"):
            raise ValueError("Window domain must be time_s or angle_rad")
        if self.shape not in ("hann", "rectangular"):
            raise ValueError("Window shape must be hann or rectangular")

    def center_time_s(self, metadata: PFAMetadata) -> float:
        if self.domain == "time_s":
            return float(self.center)
        return float(metadata.time_at_alpha(self.center))


@dataclass
class PolarGrid:
    time_s: np.ndarray
    alpha_rad: np.ndarray
    support: np.ndarray
    range_frequency_cycles_m: np.ndarray
    azimuth_frequency_cycles_m: np.ndarray
    frequency_axis_sign: int
    range_support_fraction: float | None

    def weights(self, spec: LookSpec) -> np.ndarray:
        coordinate = self.time_s if spec.domain == "time_s" else self.alpha_rad
        relative = (coordinate - spec.center) / spec.half_width
        inside = self.support & (relative >= -1) & (relative < 1)
        weights = np.zeros(relative.shape, dtype=np.float32)
        if spec.shape == "rectangular":
            weights[inside] = 1.0
        else:
            weights[inside] = 0.5 * (1.0 + np.cos(np.pi * relative[inside]))
        return weights


def build_grid(metadata: PFAMetadata, shape: tuple[int, int], frequency_axis_sign: int,
               range_support_fraction: float | None = None) -> PolarGrid:
    """Map baseband FFT bins to candidate polar coordinates, never to depth.

    Sign applies to both axes. It is an explicitly retained hypothesis about
    the vendor complex product, not estimated from desired cavity positions.
    """
    if frequency_axis_sign not in (-1, 1):
        raise ValueError("frequency_axis_sign must be +1 or -1")
    if range_support_fraction is not None and not 0 < range_support_fraction <= 1:
        raise ValueError("range_support_fraction must be in (0,1] or None")
    qa = fftfreq(shape[0], metadata.azimuth_spacing_m)
    qr = fftfreq(shape[1], metadata.range_spacing_m)
    kr = metadata.carrier_cycles_m + frequency_axis_sign * qr
    ka = frequency_axis_sign * qa
    alpha = np.arctan2(ka[:, None], kr[None, :])
    times = metadata.time_at_alpha(alpha)
    support = np.isfinite(times)
    if range_support_fraction is not None:
        half_band = metadata.image["processed_range_bandwidth"] / C_M_S
        support &= abs(qr)[None, :] <= half_band * range_support_fraction
    return PolarGrid(times.astype(np.float32), alpha.astype(np.float32), support,
                     kr, ka, frequency_axis_sign, range_support_fraction)


def make_specs(metadata: PFAMetadata, count: int = 17, half_width_s: float = 1.0,
               times_s: list[float] | None = None, angles_rad: list[float] | None = None,
               half_width_rad: float | None = None, shape: str = "hann") -> list[LookSpec]:
    if times_s is not None and angles_rad is not None:
        raise ValueError("Choose times or angles, not both")
    if angles_rad is not None:
        if half_width_rad is None:
            raise ValueError("Explicit angular half width required")
        specs = [LookSpec(a, half_width_rad, "angle_rad", shape) for a in angles_rad]
    else:
        if times_s is None:
            if count < 1 or 2 * half_width_s > metadata.duration_s:
                raise ValueError("Invalid default look count/width")
            times_s = np.linspace(half_width_s, metadata.duration_s - half_width_s, count).tolist()
        specs = [LookSpec(t, half_width_s, "time_s", shape) for t in times_s]
    if not specs:
        raise ValueError("At least one look required")
    for spec in specs:
        t = spec.center_time_s(metadata)
        if not np.isfinite(t) or not 0 <= t <= metadata.duration_s:
            raise ValueError("Look center outside collection")
    return specs


def weight_statistics(grid: PolarGrid, weights: np.ndarray, spectrum_power: np.ndarray) -> dict:
    """Flat and observed-power weights are separate, neither is a pulse record."""
    selected = weights > 0
    if not selected.any():
        raise ValueError("No spectral bins selected by this look")
    t = grid.time_s[selected].astype(np.float64)
    w = weights[selected].astype(np.float64)
    power_weights = w * w * spectrum_power[selected].astype(np.float64)
    flat_weights = w * w

    def moments(a):
        norm = a.sum()
        if norm <= 0:
            return [None, None]
        mean = float(np.dot(a, t) / norm)
        return [mean, float(np.sqrt(np.dot(a, (t - mean) ** 2) / norm))]

    flat, observed = moments(flat_weights), moments(power_weights)
    # Time spread for a fixed azimuth FFT bin exposes the range dependence.
    lo = np.min(np.where(selected, grid.time_s, np.inf), axis=1)
    hi = np.max(np.where(selected, grid.time_s, -np.inf), axis=1)
    spreads = (hi - lo)[np.isfinite(lo)]
    return {
        "selected_bins": int(selected.sum()),
        "flat_power_weight_time_mean_s": flat[0],
        "flat_power_weight_time_std_s": flat[1],
        "observed_power_weight_time_mean_s": observed[0],
        "observed_power_weight_time_std_s": observed[1],
        "selected_time_min_s": float(t.min()),
        "selected_time_max_s": float(t.max()),
        "max_time_spread_across_range_at_fixed_azimuth_bin_s": float(spreads.max()),
        "window_coherent_gain_full_grid": float(weights.sum(dtype=np.float64) / weights.size),
        "selected_spectrum_power_fraction": float(power_weights.sum() / spectrum_power.sum(dtype=np.float64)),
        "weight_sha256": None,
    }
