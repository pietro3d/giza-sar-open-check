"""Read only the documented PFA branch; do not apply RGZERO symmetries."""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path

import numpy as np
from numpy.polynomial import polynomial as poly

C_M_S = 299_792_458.0


@dataclass(frozen=True)
class PFAMetadata:
    path: Path
    data: dict

    @classmethod
    def read(cls, path: str | Path) -> "PFAMetadata":
        path = Path(path).resolve()
        result = cls(path, json.loads(path.read_text()))
        if result.image["algorithm"].lower() != "pfa":
            raise ValueError("This frontend accepts PFA images only")
        if result.geometry["type"].lower() != "pfa":
            raise ValueError("Missing PFA geometry")
        t = np.linspace(0.0, result.duration_s, 16385)
        derivative = poly.polyval(t, poly.polyder(result.alpha_coefficients))
        if not (np.all(derivative > 0) or np.all(derivative < 0)):
            raise ValueError("Polar angle is not monotone throughout collect")
        if result.range_spacing_m <= 0 or result.azimuth_spacing_m <= 0:
            raise ValueError("Nonpositive PFA spacing")
        return result

    @property
    def collect(self) -> dict:
        return self.data["collect"]

    @property
    def image(self) -> dict:
        return self.collect["image"]

    @property
    def geometry(self) -> dict:
        return self.image["image_geometry"]

    @property
    def duration_s(self) -> float:
        a = np.datetime64(self.collect["start_timestamp"].removesuffix("Z"), "ns")
        b = np.datetime64(self.collect["stop_timestamp"].removesuffix("Z"), "ns")
        return float((b - a) / np.timedelta64(1, "s"))

    @property
    def alpha_coefficients(self) -> np.ndarray:
        return np.array(self.geometry["polar_angle_polynomial"]["coefficients"])

    @property
    def sf_coefficients(self) -> np.ndarray:
        return np.array(self.geometry["spatial_frequency_scale_factor_polynomial"]["coefficients"])

    @property
    def fc_hz(self) -> float:
        return float(self.collect["radar"]["center_frequency"])

    @property
    def carrier_cycles_m(self) -> float:
        # The erroneous scalar SF_COA field is deliberately not used.
        return 2.0 * self.fc_hz / C_M_S * float(self.sf(0.0))

    @property
    def range_spacing_m(self) -> float:
        return float(self.geometry["row_sample_spacing"])

    @property
    def azimuth_spacing_m(self) -> float:
        return float(self.geometry["col_sample_spacing"])

    def alpha(self, time_s):
        return poly.polyval(time_s, self.alpha_coefficients)

    def sf(self, alpha_rad):
        return poly.polyval(alpha_rad, self.sf_coefficients)

    def time_at_alpha(self, alpha_rad) -> np.ndarray:
        """Invert on collect only; out-of-support arguments become NaN."""
        times = np.linspace(0.0, self.duration_s, 16385)
        angles = self.alpha(times)
        if angles[0] > angles[-1]:
            times, angles = times[::-1], angles[::-1]
        return np.interp(alpha_rad, angles, times, left=np.nan, right=np.nan)

    def description(self) -> dict:
        return {
            "metadata_path": str(self.path),
            "metadata_sha256": hashlib.sha256(self.path.read_bytes()).hexdigest(),
            "collect_start_timestamp": self.collect["start_timestamp"],
            "duration_s": self.duration_s,
            "product_version": self.data["product_version"],
            "raster_shape": [self.image["rows"], self.image["columns"]],
            "native_axis_order": "TIFF rows = PFA azimuth; TIFF columns = PFA range",
            "range_spacing_m": self.range_spacing_m,
            "azimuth_spacing_m": self.azimuth_spacing_m,
            "carrier_cycles_m": self.carrier_cycles_m,
            "carrier_status": "nominal 2*fc/c*SF(0); complex vendor sign not certified",
            "alpha_coefficients_ascending": self.alpha_coefficients.tolist(),
            "sf_coefficients_ascending": self.sf_coefficients.tolist(),
            "sf_argument": "polar angle, not time",
            "sf_coa_scalar_ignored": self.geometry["center_of_aperture"]["spatial_frequency_scale_factor"],
            "processed_range_bandwidth_hz": self.image["processed_range_bandwidth"],
        }
