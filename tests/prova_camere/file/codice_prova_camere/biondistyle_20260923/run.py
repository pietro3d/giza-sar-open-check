"""Esecuzione: sotto-aperture -> registrazione -> archi -> fit W25 -> taratura sul Re -> previsioni.

Uso:
  python run.py seal                 # sigilla protocollo e codice (prima dei dati reali)
  python run.py tracking SCENA       # coppie R/O e registrazione, entrambi i segni e i banchi
  python run.py focus SCENA          # archi e fit W25
  python run.py score                # taratura su 1004 e previsioni, secondo PROTOCOLLO.md
"""

from __future__ import annotations

import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from biondistyle_20260923 import chain, scoring

ROOT = HERE.parents[2]
OUT = ROOT / "13_biondistyle_camere_20260923"
SEAL = OUT / "SIGILLO.json"
BANKS = ("P1", "P2")
SIGNS = (1, -1)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def log(message):
    line = f"{now()} {message}"
    print(line, flush=True)
    with (OUT / "run.log").open("a") as handle:
        handle.write(line + "\n")


def sealed_files():
    files = [OUT / "PROTOCOLLO.md"] + sorted(HERE.glob("*.py"))
    files += [scoring.CATALOG, scoring.HOLDOUT, HERE.parent / "capella_integrazione/calibration_config.json"]
    files += [Path(chain.SCENES[s]["meta"]) for s in chain.SCENES]
    return files


def seal():
    if SEAL.exists():
        raise SystemExit("sigillo gia presente")
    record = {"sealed_utc": now(), "files_sha256": {str(f): sha(f) for f in sealed_files()},
              "note": "Sigillato dopo i controlli sintetici e prima di aprire le immagini radar."}
    SEAL.write_text(json.dumps(record, indent=2))
    log(f"sigillo scritto, sha256 {sha(SEAL)}")


def check_seal():
    record = json.loads(SEAL.read_text())
    for path, digest in record["files_sha256"].items():
        if sha(path) != digest:
            raise SystemExit(f"file sigillato modificato: {path}")


def tracking(scene):
    check_seal()
    folder = OUT / scene
    folder.mkdir(parents=True, exist_ok=True)
    for sign in SIGNS:
        target = folder / f"tracking_sign{sign:+d}.npz"
        if target.exists():
            log(f"{scene} segno {sign:+d}: tracking gia presente")
            continue
        started = time.monotonic()
        log(f"{scene} segno {sign:+d}: preparo lo spettro")
        looks = chain.SceneLooks(scene, sign)
        duration = looks.metadata.duration_s
        centers, rows, cols = chain.grid_centers(looks.roi.shape)
        times = {}
        for bank in BANKS:
            ref, off, half = chain.bank_times(duration, bank)
            times[bank] = (ref, off, half)
        unique = sorted({round(t, 9) for bank in BANKS for t in np.r_[times[bank][0], times[bank][1]]})
        half = duration / 4
        cache = {}
        for index, t in enumerate(unique):
            cache[t] = looks.look(t, half)
            if index % 10 == 0:
                log(f"{scene} segno {sign:+d}: sotto-apertura {index+1}/{len(unique)}")
        arrays = {"rows_local": rows, "cols_local": cols,
                  "rows_native": rows + looks.roi.row_start, "cols_native": cols + looks.roi.col_start,
                  "azimuth_spacing_m": looks.metadata.azimuth_spacing_m, "range_spacing_m": looks.metadata.range_spacing_m,
                  "duration_s": duration}
        for bank in BANKS:
            ref, off, _ = times[bank]
            shifts = np.zeros((chain.K, len(rows), len(cols), 2))
            quality = np.zeros((chain.K, len(rows), len(cols)))
            for k in range(chain.K):
                s, q = chain.register(cache[round(ref[k], 9)], cache[round(off[k], 9)], centers)
                shifts[k] = s.reshape(len(rows), len(cols), 2)
                quality[k] = q.reshape(len(rows), len(cols))
            metres = np.stack((shifts[..., 0] * looks.metadata.azimuth_spacing_m,
                               shifts[..., 1] * looks.metadata.range_spacing_m), axis=-1)
            arrays.update({f"{bank}_Y_m": metres, f"{bank}_quality": quality,
                           f"{bank}_ref_s": ref, f"{bank}_off_s": off})
            log(f"{scene} segno {sign:+d} {bank}: qualita mediana {np.median(quality):.3f}, "
                f"spostamento mediano |Y| {np.median(np.linalg.norm(metres, axis=-1))*1000:.2f} mm")
        np.savez(target, **arrays)
        del cache, looks
        log(f"{scene} segno {sign:+d}: tracking salvato in {time.monotonic()-started:.0f} s")


def focus(scene):
    check_seal()
    folder = OUT / scene
    zeta = chain.zeta_axis()
    for sign in SIGNS:
        data = dict(np.load(folder / f"tracking_sign{sign:+d}.npz"))
        rows_n, cols_n = data["rows_native"], data["cols_native"]
        offsets = chain.arc_offsets(chain.GRID_STEP[0] * float(data["azimuth_spacing_m"]),
                                    chain.GRID_STEP[1] * float(data["range_spacing_m"]))
        for bank in BANKS:
            target = folder / f"focus_sign{sign:+d}_{bank}.npz"
            if target.exists():
                continue
            y = data[f"{bank}_Y_m"]
            q = y - chain.nuisance(y, offsets)
            pair_times = (data[f"{bank}_ref_s"] + data[f"{bank}_off_s"]) / 2
            scale, _ = chain.steering_scale(scene, pair_times, rows_n, cols_n)
            out = {}
            for branch, values in (("q_arc", q), ("Y_raw", y)):
                cube = np.full((len(zeta), len(rows_n), len(cols_n)), np.nan, dtype=np.float32)
                win = np.full(cube.shape, -1, dtype=np.int8)
                for i in range(len(rows_n)):
                    for j in range(len(cols_n)):
                        f, w = chain.w25_focus(values[:, i, j, :], scale[i, j], zeta)
                        cube[:, i, j], win[:, i, j] = f, w
                out[f"{branch}_F"] = cube
                out[f"{branch}_window"] = win
            np.savez(target, zeta=zeta, rows_native=rows_n, cols_native=cols_n, scale=scale, **out)
            log(f"{scene} segno {sign:+d} {bank}: fuoco W25 salvato; nodi validi q_arc "
                f"{int(np.isfinite(out['q_arc_F'][-1]).sum())}/{len(rows_n)*len(cols_n)}")


def load_focus(scene, sign, bank, branch):
    data = np.load(OUT / scene / f"focus_sign{sign:+d}_{bank}.npz")
    return data[f"{branch}_F"], data["rows_native"], data["cols_native"]


def score():
    check_seal()
    samples = scoring.chamber_samples()
    king = {"king_chamber": samples["king_chamber"]}
    table = []
    for bank in BANKS:
        for sign in SIGNS:
            focus_q, rows, cols = load_focus("1004", sign, bank, "q_arc")
            indexer = scoring.SceneIndexer("1004", rows, cols)
            for lam in scoring.LAMBDAS:
                entry = scoring.evaluate(focus_q, indexer, king, lam)["king_chamber"]
                table.append({"bank": bank, "sign": sign, "lambda_eff_m": float(lam), **entry})
    eligible = [row for row in table if row["rank_abs"] is not None]
    if not eligible:
        result = {"completed_utc": now(), "calibration": None, "outcome": "NON VALUTABILE: Re senza controlli idonei"}
        (OUT / "ESITO.json").write_text(json.dumps(result, indent=2))
        log(result["outcome"])
        return result
    best = max(eligible, key=lambda row: (row["rank_abs"], abs(row["D"])))
    frozen = {"bank": best["bank"], "sign": best["sign"], "lambda_eff_m": best["lambda_eff_m"],
              "sign_of_D": float(np.sign(best["D"])), "king_rank_training": best["rank_abs"],
              "king_eligible_controls": best["eligible_controls"], "king_D_training": best["D"]}
    log(f"taratura congelata: {frozen}")
    predictions = {}
    for scene, names in (("1004", ("queen_chamber", "grand_gallery", "subterranean")),
                         ("0916", scoring.CHAMBERS)):
        for branch in ("q_arc", "Y_raw"):
            focus_values, rows, cols = load_focus(scene, frozen["sign"], frozen["bank"], branch)
            indexer = scoring.SceneIndexer(scene, rows, cols)
            chosen = {name: samples[name] for name in names}
            evaluated = scoring.evaluate(focus_values, indexer, chosen, frozen["lambda_eff_m"])
            for name, entry in evaluated.items():
                entry["found"] = bool(entry["beats_all_controls"] and entry["D"] is not None and
                                      np.sign(entry["D"]) == frozen["sign_of_D"])
            predictions[f"{scene}/{branch}"] = evaluated
    found = sum(entry["found"] for key in ("1004/q_arc", "0916/q_arc") for entry in predictions[key].values())
    outcome = "POSITIVO" if found >= 4 else ("NEGATIVO" if found <= 1 else "INCONCLUDENTE")
    result = {"completed_utc": now(), "calibration": frozen, "calibration_table": table,
              "predictions": predictions, "found_primary_q_arc": int(found), "predictions_count": 7,
              "outcome": outcome, "seal_sha256": sha(SEAL)}
    (OUT / "ESITO.json").write_text(json.dumps(result, indent=2, default=float))
    log(f"ESITO {outcome}: camere trovate {found}/7")
    return result


if __name__ == "__main__":
    command = sys.argv[1]
    if command == "seal":
        seal()
    elif command == "tracking":
        tracking(sys.argv[2])
    elif command == "focus":
        focus(sys.argv[2])
    elif command == "score":
        score()
    else:
        raise SystemExit(__doc__)
