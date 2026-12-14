"""Local PFA image-plane projection, with explicit reference and approximations."""

from __future__ import annotations

import numpy as np


class LocalPFAProjection:
    def __init__(self, metadata):
        self.metadata = metadata
        g = metadata.geometry
        self.scp = np.asarray(g["scene_reference_point_ecef"], dtype=float)
        self.scp_row_col = np.asarray(g["scene_reference_point_row_col"], dtype=float)[::-1]
        self.axes = np.asarray([g["col_direction"], g["row_direction"]], dtype=float)
        self.spacing = np.array([metadata.azimuth_spacing_m, metadata.range_spacing_m])
        self.normal = np.asarray(g["slant_plane_normal"], dtype=float)
        if not np.allclose(self.axes @ self.axes.T, np.eye(2), atol=1e-8):
            raise ValueError("PFA image axes are not orthonormal")
        if not np.allclose(self.axes @ self.normal, 0, atol=1e-8):
            raise ValueError("PFA normal does not preserve the two image coordinates")

    def ecef_to_row_col(self, points):
        points = np.asarray(points, dtype=float)
        return (points - self.scp) @ self.axes.T / self.spacing + self.scp_row_col

    def row_col_to_plane(self, row_col, plane_origin, plane_up):
        rc = np.asarray(row_col, dtype=float)
        origin, up = np.asarray(plane_origin), np.asarray(plane_up)
        denominator = np.dot(self.normal, up)
        if abs(denominator) < 1e-5:
            raise ValueError("Degenerate reference plane")
        p = self.scp + ((rc - self.scp_row_col) * self.spacing) @ self.axes
        height = (p - origin) @ up
        return p - height[..., None] * self.normal / denominator


def regular_tracking_centers(shape, cfg):
    hr, hc = cfg["half_rows"], cfg["half_cols"]
    mr, mc = hr + cfg["extra_margin_rows"], hc + cfg["extra_margin_cols"]
    rows = np.arange(mr, shape[0] - mr + 1, cfg["grid_step_rows"])
    cols = np.arange(mc, shape[1] - mc + 1, cfg["grid_step_cols"])
    rr, cc = np.meshgrid(rows, cols, indexing="ij")
    if rr.size == 0:
        raise ValueError("No tracking patch fits inside the output ROI")
    return np.column_stack((rr.ravel(), cc.ravel())), (rows, cols)
