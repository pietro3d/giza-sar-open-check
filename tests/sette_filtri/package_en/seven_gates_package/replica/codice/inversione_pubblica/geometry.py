"""Geometria Capella PFA per un test condizionale della matrice pubblicata."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicHermiteSpline


def elapsed_seconds(timestamp, origin):
    a = np.datetime64(timestamp.removesuffix("Z"), "ns")
    b = np.datetime64(origin.removesuffix("Z"), "ns")
    return float((a-b)/np.timedelta64(1, "s"))


def unit(vector):
    vector = np.asarray(vector, dtype=float)
    length = np.linalg.norm(vector, axis=-1, keepdims=True)
    if np.any(length == 0):
        raise ValueError("vettore nullo")
    return vector/length


class CapellaOrbit:
    """ARP polynomial: i tempi sono secondi relativi a collect.start_timestamp."""

    def __init__(self, path):
        self.path = Path(path)
        self.collect = json.loads(self.path.read_text())["collect"]
        self.image = self.collect["image"]
        self.geometry = self.image["image_geometry"]
        if self.geometry["type"].lower() != "pfa":
            raise ValueError("metadata non PFA")
        self.start_timestamp = self.collect["start_timestamp"]
        self.duration_s = elapsed_seconds(self.collect["stop_timestamp"], self.start_timestamp)
        self.coefficients = np.asarray([self.geometry["antenna_reference_point_polynomial"][axis]["coefficients"]
                                        for axis in "xyz"], dtype=float).T
        self.up = unit(self.geometry["ground_plane_normal"])
        self.slant_normal = unit(self.geometry["slant_plane_normal"])
        if np.dot(self.up, self.slant_normal) < 0:
            self.slant_normal *= -1
        self.scene_point = np.asarray(self.geometry["scene_reference_point_ecef"], dtype=float)

    def positions_at(self, times_s):
        times = np.asarray(times_s, dtype=float)
        if times.ndim != 1 or not np.isfinite(times).all():
            raise ValueError("i tempi devono essere un vettore finito")
        if np.any((times < 0) | (times > self.duration_s)):
            raise ValueError("vietata extrapolazione fuori dalla raccolta Capella")
        return np.polynomial.polynomial.polyval(times, self.coefficients).T

    def audit(self):
        times = np.linspace(0, self.duration_s, 65)
        positions = self.positions_at(times)
        states = self.collect["state"]["state_vectors"]
        state_times = np.asarray([elapsed_seconds(s["time"], self.start_timestamp) for s in states])
        spline = CubicHermiteSpline(state_times, np.asarray([s["position"] for s in states]),
                                   np.asarray([s["velocity"] for s in states]), extrapolate=False)
        residual = positions-spline(times)
        coa = self.geometry["center_of_aperture"]
        coa_error = self.positions_at([coa["time"]])[0]-np.asarray(coa["antenna_reference_point"])
        return {
            "metadata_path": str(self.path), "start_timestamp": self.start_timestamp,
            "duration_s": self.duration_s, "coordinate_system": self.collect["state"]["coordinate_system"],
            "time_convention": "seconds relative to collect.start_timestamp, as PFA geometry parameters; no fitted time shift",
            "center_of_aperture_polynomial_residual_m": coa_error.tolist(),
            "polynomial_vs_utc_state_vectors_residual_norm_min_max_m":
                [float(np.min(np.linalg.norm(residual, axis=1))), float(np.max(np.linalg.norm(residual, axis=1)))],
            "polynomial_vs_utc_state_vectors_mean_residual_ecef_m": np.mean(residual, axis=0).tolist(),
            "state_residual_limit": "The offset between two vendor representations is recorded, not arbitrarily corrected. PFA front-end and inversion must use the same time convention.",
            "up_dot_slant_normal": float(np.dot(self.up, self.slant_normal)),
            "height_axis_ecef_per_vertical_m": (self.slant_normal/np.dot(self.up, self.slant_normal)).tolist(),
        }


def baseline_geometry(positions, point, up, slant_normal, reference_index=0):
    """Quota a indici PFA fissi, distinta dalla norma del baseline ortogonale alla LOS.

    La fase radar di riferimento e -4*pi*R/lambda. Ne segue il segno positivo
    della derivata di fase rispetto alla posizione del bersaglio.
    """
    positions, point = np.asarray(positions, dtype=float), np.asarray(point, dtype=float)
    up, normal = unit(up), unit(slant_normal)
    if positions.ndim != 2 or positions.shape[1] != 3 or point.shape != (3,):
        raise ValueError("dimensioni geometriche non valide")
    dot_up = float(np.dot(normal, up))
    if dot_up < 0:
        normal, dot_up = -normal, -dot_up
    if dot_up < 1e-5:
        raise ValueError("quota PFA degenere: normale slant quasi orizzontale")
    delta = positions-point
    ranges = np.linalg.norm(delta, axis=1)
    los = unit(delta)
    baseline = positions-positions[reference_index]
    los_ref = los[reference_index]
    perpendicular = baseline-(baseline@los_ref)[:, None]*los_ref
    baseline_norm = np.linalg.norm(perpendicular, axis=1)
    baseline_signed = baseline@normal
    # Algebra esatta della differenza LOS; tiene conto di n_slant dot LOS_ref non nullo.
    baseline_effective = baseline_signed-np.dot(los_ref, normal)*(ranges-ranges[reference_index])
    height_axis = normal/dot_up
    los_difference = los-los_ref
    geometric_factor = 4*np.pi*(los_difference@height_axis)
    incidence = np.arccos(np.clip(los_ref@up, -1, 1))
    if np.sin(incidence) < 1e-5:
        raise ValueError("geometria quasi nadir")
    graphic_factor = 4*np.pi*baseline_norm/(ranges*np.sin(incidence))
    return {
        "ranges_m": ranges, "los_unit": los, "baseline_ecef_m": baseline,
        "baseline_height_signed_m": baseline_signed,
        "baseline_height_effective_m": baseline_effective,
        "baseline_los_perpendicular_norm_m": baseline_norm,
        "height_axis_ecef_per_vertical_m": height_axis,
        "vertical_column_axis_ecef_per_vertical_m": up,
        "geometric_factor_rad": geometric_factor,
        "graphic_factor_rad": graphic_factor,
        "vertical_column_factor_rad": 4*np.pi*(los_difference@up),
        "incidence_reference_rad": float(incidence),
        "up_dot_slant_normal": dot_up,
        "reference_index": int(reference_index),
    }


def wavenumbers(geometry, sound_speed_m_s, frequency_hz, hypothesis="slant_plane_elevation"):
    if sound_speed_m_s <= 0 or frequency_hz <= 0:
        raise ValueError("v e f devono essere positive")
    names = {"slant_plane_elevation": "geometric_factor_rad",
             "los_perpendicular_baseline_norm": "graphic_factor_rad"}
    if hypothesis not in names:
        raise ValueError("ipotesi geometrica non dichiarata")
    return geometry[names[hypothesis]]*(frequency_hz/sound_speed_m_s)


def exact_geometric_phase(positions, point, height_axis, heights_m, wavelength_m, reference_index=0):
    """Differenza di fase geometrica, calcolata senza sottrarre due distanze di 650 km."""
    positions, point, q = np.asarray(positions), np.asarray(point), np.asarray(height_axis)
    z = np.asarray(heights_m)
    distance = positions-point
    reference_range = np.linalg.norm(distance, axis=1)
    shifted_range = np.linalg.norm(distance[:, None, :]-z[None, :, None]*q, axis=2)
    numerator = -2*(distance@q)[:, None]*z + np.dot(q, q)*z**2
    difference = numerator/(shifted_range+reference_range[:, None])
    return -4*np.pi/wavelength_m*(difference-difference[reference_index])


def geocode_height_axis(points_ecef, heights_m, slant_normal, up):
    """Non appende colonne verticali: conserva gli indici PFA e cambia quota."""
    normal, up = unit(slant_normal), unit(up)
    q = normal/np.dot(normal, up)
    return np.asarray(points_ecef)[..., None, :]+np.asarray(heights_m)[..., None]*q


def voxel_to_reference_plane(voxels_ecef, plane_origin_ecef, slant_normal, up):
    normal, up = unit(slant_normal), unit(up)
    height = (np.asarray(voxels_ecef)-np.asarray(plane_origin_ecef))@up
    points = np.asarray(voxels_ecef)-height[..., None]*normal/np.dot(normal, up)
    return points, height
