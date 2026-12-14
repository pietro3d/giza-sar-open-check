"""Explicit, parametric local geometry; this module does not detect cavities.

Petrie coordinates are converted to a local engineering ENU frame before ECEF.
The historical-to-modern alignment is an assumption unless independently surveyed.
No pavement ellipsoidal height, grid azimuth or datum conversion is implicit.
"""

from dataclasses import dataclass
import math
from typing import Iterable


WGS84_A_M = 6378137.0
WGS84_INV_F = 298.257223563
WGS84_F = 1.0 / WGS84_INV_F
WGS84_E2 = WGS84_F * (2.0 - WGS84_F)
INCH_TO_M = 0.0254
CHEOPE_CENTER_LAT_DEG = 29.97917982496438
CHEOPE_CENTER_LON_DEG = 31.134204028499084


def _finite(value: float, name: str) -> float:
    if value is None or isinstance(value, bool):
        raise ValueError(f"{name} must be an explicit finite number")
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be an explicit finite number")
    return number


def _triple(values: Iterable[float]) -> tuple[float, float, float]:
    result = tuple(_finite(value, "coordinate") for value in values)
    if len(result) != 3:
        raise ValueError("Exactly three coordinates are required")
    return result


def geodetic_to_ecef(lat_deg: float, lon_deg: float, hae_m: float):
    """WGS84 geodetic latitude, longitude and ellipsoidal height to ECEF, m."""
    lat = _finite(lat_deg, "latitude")
    lon = _finite(lon_deg, "longitude")
    hae = _finite(hae_m, "ellipsoidal height")
    if not -90 <= lat <= 90 or not -180 <= lon <= 180:
        raise ValueError("Latitude/longitude outside their degree domains")
    phi, lam = math.radians(lat), math.radians(lon)
    n = WGS84_A_M / math.sqrt(1.0 - WGS84_E2 * math.sin(phi) ** 2)
    return (
        (n + hae) * math.cos(phi) * math.cos(lam),
        (n + hae) * math.cos(phi) * math.sin(lam),
        (n * (1.0 - WGS84_E2) + hae) * math.sin(phi),
    )


def ecef_to_geodetic(x_m: float, y_m: float, z_m: float):
    """Inverse for terrestrial ECEF positions, returning degrees/degrees/metres."""
    x, y, z = _triple((x_m, y_m, z_m))
    p = math.hypot(x, y)
    if math.hypot(p, z) < 1.0e6:
        raise ValueError("ECEF inverse is intended for terrestrial positions")
    if p < 1.0e-9:
        b = WGS84_A_M * (1.0 - WGS84_F)
        return math.copysign(90.0, z), 0.0, abs(z) - b
    phi = math.atan2(z, p * (1.0 - WGS84_E2))
    for _ in range(20):
        n = WGS84_A_M / math.sqrt(1.0 - WGS84_E2 * math.sin(phi) ** 2)
        next_phi = math.atan2(z + WGS84_E2 * n * math.sin(phi), p)
        if abs(next_phi - phi) < 1.0e-15:
            phi = next_phi
            break
        phi = next_phi
    n = WGS84_A_M / math.sqrt(1.0 - WGS84_E2 * math.sin(phi) ** 2)
    hae = (
        p * math.cos(phi) + z * math.sin(phi)
        - n * (1.0 - WGS84_E2 * math.sin(phi) ** 2)
    )
    return math.degrees(phi), math.degrees(math.atan2(y, x)), hae


def enu_basis(lat_deg: float, lon_deg: float):
    """Return E,N,U unit vectors expressed in ECEF coordinates."""
    geodetic_to_ecef(lat_deg, lon_deg, 0.0)
    phi, lam = math.radians(lat_deg), math.radians(lon_deg)
    return (
        (-math.sin(lam), math.cos(lam), 0.0),
        (-math.sin(phi) * math.cos(lam), -math.sin(phi) * math.sin(lam), math.cos(phi)),
        (math.cos(phi) * math.cos(lam), math.cos(phi) * math.sin(lam), math.sin(phi)),
    )


def petrie_to_enu(east_m, north_m, z_m, *, grid_north_azimuth_deg):
    """Rotate Petrie horizontal axes by explicit clockwise azimuth from true N.

    An azimuth of 0 is an explicit approximate alignment, not a surveyed datum tie.
    """
    east, north, z = _triple((east_m, north_m, z_m))
    theta = math.radians(_finite(grid_north_azimuth_deg, "grid azimuth"))
    return (
        math.cos(theta) * east + math.sin(theta) * north,
        -math.sin(theta) * east + math.cos(theta) * north,
        z,
    )


@dataclass(frozen=True, kw_only=True)
class PyramidFrame:
    pavement_hae_m: float
    grid_north_azimuth_deg: float
    center_lat_deg: float = CHEOPE_CENTER_LAT_DEG
    center_lon_deg: float = CHEOPE_CENTER_LON_DEG

    def __post_init__(self):
        for name in ("pavement_hae_m", "grid_north_azimuth_deg", "center_lat_deg", "center_lon_deg"):
            object.__setattr__(self, name, _finite(getattr(self, name), name))
        geodetic_to_ecef(self.center_lat_deg, self.center_lon_deg, self.pavement_hae_m)

    @property
    def origin_ecef_m(self):
        return geodetic_to_ecef(self.center_lat_deg, self.center_lon_deg, self.pavement_hae_m)

    @property
    def basis_ecef(self):
        return enu_basis(self.center_lat_deg, self.center_lon_deg)

    def enu_to_ecef(self, east_m, north_m, up_m):
        enu = _triple((east_m, north_m, up_m))
        origin, basis = self.origin_ecef_m, self.basis_ecef
        return tuple(origin[i] + sum(enu[j] * basis[j][i] for j in range(3)) for i in range(3))

    def ecef_to_enu(self, x_m, y_m, z_m):
        ecef = _triple((x_m, y_m, z_m))
        delta = tuple(value - origin for value, origin in zip(ecef, self.origin_ecef_m))
        return tuple(sum(value * axis for value, axis in zip(delta, vector)) for vector in self.basis_ecef)

    def petrie_to_ecef(self, east_m, north_m, z_m):
        enu = petrie_to_enu(east_m, north_m, z_m, grid_north_azimuth_deg=self.grid_north_azimuth_deg)
        return self.enu_to_ecef(*enu)

    def petrie_to_geodetic(self, east_m, north_m, z_m):
        return ecef_to_geodetic(*self.petrie_to_ecef(east_m, north_m, z_m))

    def height_sensitivity_ecef(self):
        """Exact d(ECEF)/d(H0) for this fixed-lat/lon tangent-frame model."""
        return self.basis_ecef[2]


def orthometric_to_ellipsoidal(orthometric_m, geoid_undulation_m):
    """h=H+N; caller must establish compatible vertical datum and geoid model."""
    return _finite(orthometric_m, "orthometric height") + _finite(geoid_undulation_m, "geoid undulation")
