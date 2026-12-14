"""Camere note: volumi nominali, gusci, 24 posizioni spostate; D = media(F) camera - media(F) guscio."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.ndimage import map_coordinates

HERE = Path(__file__).resolve().parent
CODE = HERE.parent
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

from capella_finale import holdout_sampling
from capella_integrazione.projection import LocalPFAProjection
from capella_integrazione.templates import template_samples, training_boxes
from capella_pfa.metadata import PFAMetadata
from geometria_v2.coordinates import PyramidFrame
from biondistyle_20260923.chain import GRID_STEP, REFERENCE_HAE_M, SCENES, ZETA_STEP

OUTPUT = CODE.parents[1] / "02_nostri_conti/cheope_calibrazione"
CATALOG = OUTPUT / "geometria_v2/targets.json"
HOLDOUT = OUTPUT / "holdout_geometria/targets.json"
CFG = json.loads((CODE / "capella_integrazione/calibration_config.json").read_text())
AXES = CFG["template_translation_axes_m"]
TRANSLATIONS = [(e, n) for e in AXES for n in AXES]
TRUE_INDEX = TRANSLATIONS.index((0, 0))
CHAMBERS = ("king_chamber", "queen_chamber", "grand_gallery", "subterranean")
LAMBDAS = np.geomspace(0.1, 10.0, 41)
MIN_ELIGIBLE_CONTROLS = 16


def chamber_samples():
    """{camera: [(core ENz, shell ENz) per traslazione]} in metri Petrie, senza dati radar."""
    boxes = training_boxes(CATALOG)
    holdout = json.loads(HOLDOUT.read_text())
    result = {}
    for name in CHAMBERS:
        rows = []
        for east, north in TRANSLATIONS:
            if name in boxes:
                core, shell = template_samples(boxes[name], CFG)
                delta = np.array([east, north, 0.0])
                rows.append((core + delta, shell + delta))
            else:
                target = "grand_gallery" if name == "grand_gallery" else "subterranean"
                rows.append(holdout_sampling.samples(holdout, target, 2, translation_en_m=(east, north)))
        result[name] = rows
    return result


class SceneIndexer:
    def __init__(self, scene, rows_native, cols_native):
        metadata = PFAMetadata.read(SCENES[scene]["meta"])
        self.projection = LocalPFAProjection(metadata)
        self.frame = PyramidFrame(pavement_hae_m=REFERENCE_HAE_M, grid_north_azimuth_deg=0.0)
        self.rows, self.cols = np.asarray(rows_native), np.asarray(cols_native)

    def fractional(self, points_enz, lam):
        points = np.asarray(points_enz, dtype=float)
        ecef = np.asarray(self.frame.origin_ecef_m) + points @ np.asarray(self.frame.basis_ecef)
        rc = self.projection.ecef_to_row_col(ecef)
        zeta = np.abs(points[:, 2]) / lam
        return np.array([zeta / ZETA_STEP, (rc[:, 0] - self.rows[0]) / GRID_STEP[0],
                         (rc[:, 1] - self.cols[0]) / GRID_STEP[1]])


def chamber_statistic(focus, indexer, core, shell, lam):
    a = map_coordinates(focus, indexer.fractional(core, lam), order=1, mode="constant", cval=np.nan, prefilter=False)
    b = map_coordinates(focus, indexer.fractional(shell, lam), order=1, mode="constant", cval=np.nan, prefilter=False)
    coverage = (float(np.isfinite(a).mean()), float(np.isfinite(b).mean()))
    if coverage[0] < CFG["minimum_target_coverage"] or coverage[1] < CFG["minimum_control_coverage"]:
        return None, coverage
    return float(np.mean(a) - np.nanmean(b)), coverage


def evaluate(focus, indexer, samples, lam):
    """Per camera: D vero, D delle 24 posizioni spostate, rango a due code."""
    out = {}
    for name, rows in samples.items():
        values = [chamber_statistic(focus, indexer, core, shell, lam)[0] for core, shell in rows]
        true = values[TRUE_INDEX]
        controls = [v for i, v in enumerate(values) if i != TRUE_INDEX and v is not None]
        entry = {"D": true, "controls_D": controls, "eligible_controls": len(controls)}
        if true is not None and len(controls) >= MIN_ELIGIBLE_CONTROLS:
            entry["rank_abs"] = int(sum(abs(c) < abs(true) for c in controls))
            entry["beats_all_controls"] = entry["rank_abs"] == len(controls)
        else:
            entry["rank_abs"] = None
            entry["beats_all_controls"] = False
        out[name] = entry
    return out
