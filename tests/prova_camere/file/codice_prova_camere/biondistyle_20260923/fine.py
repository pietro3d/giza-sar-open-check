"""Appendice 1: terzo stadio di registrazione a 1/1000 px, solo banco P1. Regole in APPENDICE_1000.md."""

from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from biondistyle_20260923 import chain, scoring
from biondistyle_20260923.run import OUT, SIGNS, check_seal, log, now, sha

SEAL_FINE = OUT / "SIGILLO_APPENDICE_1000.json"


def register_fine(reference, moving, centers):
    a = chain._patches(reference, centers).astype(np.complex128)
    b = chain._patches(moving, centers).astype(np.complex128)
    cross = np.fft.fft2(b) * np.conj(np.fft.fft2(a))
    coarse = np.abs(np.fft.ifft2(cross))
    n, nr, nc = cross.shape
    iy, ix = np.unravel_index(coarse.reshape(n, -1).argmax(axis=1), (nr, nc))
    start = np.column_stack((np.where(iy >= nr // 2, iy - nr, iy), np.where(ix >= nc // 2, ix - nc, ix))).astype(float)
    first, _ = chain._upsampled(cross, start, 0.1, 21)
    second, _ = chain._upsampled(cross, first, 0.01, 21)
    final, peak = chain._upsampled(cross, second, 0.001, 21)
    energy = np.sqrt(np.sum(np.abs(a) ** 2, axis=(1, 2)) * np.sum(np.abs(b) ** 2, axis=(1, 2)))
    return final, np.divide(peak, nr * nc * energy, out=np.zeros_like(peak), where=energy > 0)


def seal():
    if SEAL_FINE.exists():
        raise SystemExit("sigillo appendice gia presente")
    files = [OUT / "APPENDICE_1000.md", Path(__file__)]
    SEAL_FINE.write_text(json.dumps({"sealed_utc": now(), "files_sha256": {str(f): sha(f) for f in files}}, indent=2))
    log(f"sigillo appendice scritto, sha256 {sha(SEAL_FINE)}")


def check():
    check_seal()
    for path, digest in json.loads(SEAL_FINE.read_text())["files_sha256"].items():
        if sha(path) != digest:
            raise SystemExit(f"file sigillato modificato: {path}")


def diagnostics(y_m):
    zero = np.all(np.abs(y_m) < 1e-15, axis=-1)
    mean = y_m.mean(axis=0)
    out = {"zero_fraction": float(zero.mean())}
    for axis, name in ((0, "azimut"), (1, "range")):
        corrs = []
        for comp in range(2):
            m = mean[..., comp]
            a = m.take(range(m.shape[axis] - 1), axis=axis).ravel()
            b = m.take(range(1, m.shape[axis]), axis=axis).ravel()
            corrs.append(float(np.corrcoef(a, b)[0, 1]) if a.std() > 0 and b.std() > 0 else 0.0)
        out[f"neighbour_corr_{name}"] = max(corrs)
    out["stop"] = bool(out["zero_fraction"] > 0.5 or (out["neighbour_corr_azimut"] < 0.3 and out["neighbour_corr_range"] < 0.3))
    return out


def tracking(scene, signs):
    check()
    for sign in signs:
        target = OUT / scene / f"fine_tracking_sign{sign:+d}.npz"
        if target.exists():
            continue
        started = time.monotonic()
        looks = chain.SceneLooks(scene, sign)
        duration = looks.metadata.duration_s
        centers, rows, cols = chain.grid_centers(looks.roi.shape)
        ref, off, half = chain.bank_times(duration, "P1")
        shifts = np.zeros((chain.K, len(rows), len(cols), 2))
        quality = np.zeros((chain.K, len(rows), len(cols)))
        for k in range(chain.K):
            s, q = register_fine(looks.look(ref[k], half), looks.look(off[k], half), centers)
            shifts[k], quality[k] = s.reshape(len(rows), len(cols), 2), q.reshape(len(rows), len(cols))
        metres = np.stack((shifts[..., 0] * looks.metadata.azimuth_spacing_m,
                           shifts[..., 1] * looks.metadata.range_spacing_m), axis=-1)
        diag = diagnostics(metres)
        np.savez(target, P1_Y_m=metres, P1_quality=quality, P1_ref_s=ref, P1_off_s=off,
                 rows_native=rows + looks.roi.row_start, cols_native=cols + looks.roi.col_start,
                 azimuth_spacing_m=looks.metadata.azimuth_spacing_m, range_spacing_m=looks.metadata.range_spacing_m,
                 diagnostics_json=json.dumps(diag))
        log(f"FINE {scene} segno {sign:+d}: {diag} in {time.monotonic()-started:.0f} s")


def focus(scene, signs):
    check()
    zeta = chain.zeta_axis()
    for sign in signs:
        target = OUT / scene / f"fine_focus_sign{sign:+d}_P1.npz"
        if target.exists():
            continue
        data = dict(np.load(OUT / scene / f"fine_tracking_sign{sign:+d}.npz"))
        rows_n, cols_n = data["rows_native"], data["cols_native"]
        offsets = chain.arc_offsets(chain.GRID_STEP[0] * float(data["azimuth_spacing_m"]),
                                    chain.GRID_STEP[1] * float(data["range_spacing_m"]))
        y = data["P1_Y_m"]
        q = y - chain.nuisance(y, offsets)
        scale, _ = chain.steering_scale(scene, (data["P1_ref_s"] + data["P1_off_s"]) / 2, rows_n, cols_n)
        out = {}
        for branch, values in (("q_arc", q), ("Y_raw", y)):
            cube = np.full((len(zeta), len(rows_n), len(cols_n)), np.nan, dtype=np.float32)
            for i in range(len(rows_n)):
                for j in range(len(cols_n)):
                    cube[:, i, j] = chain.w25_focus(values[:, i, j, :], scale[i, j], zeta)[0]
            out[f"{branch}_F"] = cube
        np.savez(target, zeta=zeta, rows_native=rows_n, cols_native=cols_n, **out)
        log(f"FINE {scene} segno {sign:+d}: fuoco salvato, nodi validi q_arc {int(np.isfinite(out['q_arc_F'][-1]).sum())}")


def score():
    check()
    samples = scoring.chamber_samples()
    table = []
    for sign in SIGNS:
        data = np.load(OUT / "1004" / f"fine_focus_sign{sign:+d}_P1.npz")
        indexer = scoring.SceneIndexer("1004", data["rows_native"], data["cols_native"])
        for lam in scoring.LAMBDAS:
            entry = scoring.evaluate(data["q_arc_F"], indexer, {"king_chamber": samples["king_chamber"]}, lam)["king_chamber"]
            table.append({"bank": "P1", "sign": sign, "lambda_eff_m": float(lam), **entry})
    eligible = [row for row in table if row["rank_abs"] is not None]
    best = max(eligible, key=lambda row: (row["rank_abs"], abs(row["D"])))
    frozen = {"sign": best["sign"], "lambda_eff_m": best["lambda_eff_m"], "sign_of_D": float(np.sign(best["D"])),
              "king_rank_training": best["rank_abs"], "king_eligible_controls": best["eligible_controls"]}
    predictions = {}
    for scene, names in (("1004", ("queen_chamber", "grand_gallery", "subterranean")), ("0916", scoring.CHAMBERS)):
        data = np.load(OUT / scene / f"fine_focus_sign{frozen['sign']:+d}_P1.npz")
        indexer = scoring.SceneIndexer(scene, data["rows_native"], data["cols_native"])
        evaluated = scoring.evaluate(data["q_arc_F"], indexer, {n: samples[n] for n in names}, frozen["lambda_eff_m"])
        for entry in evaluated.values():
            entry["found"] = bool(entry["beats_all_controls"] and entry["D"] is not None and
                                  np.sign(entry["D"]) == frozen["sign_of_D"])
        predictions[scene] = evaluated
    found = sum(e["found"] for ev in predictions.values() for e in ev.values())
    outcome = "POSITIVO" if found >= 4 else ("NEGATIVO" if found <= 1 else "INCONCLUDENTE")
    result = {"completed_utc": now(), "calibration": frozen, "calibration_table": table,
              "predictions": predictions, "found": int(found), "outcome": outcome}
    (OUT / "ESITO_APPENDICE_1000.json").write_text(json.dumps(result, indent=2, default=float))
    log(f"FINE ESITO {outcome}: {found}/7; taratura {frozen}")


if __name__ == "__main__":
    command = sys.argv[1]
    if command == "seal":
        seal()
    elif command == "tracking":
        tracking(sys.argv[2], [int(s) for s in sys.argv[3].split(",")])
    elif command == "focus":
        focus(sys.argv[2], [int(s) for s in sys.argv[3].split(",")])
    elif command == "score":
        score()
