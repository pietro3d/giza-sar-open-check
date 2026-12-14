"""Memory-bounded image-domain PFA windows; no claim of raw CPHD recovery."""

from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path
import resource
import time

import numpy as np
import rasterio
from rasterio.windows import Window
from scipy import fft
from scipy.signal.windows import tukey

from .metadata import PFAMetadata
from .windows import LookSpec, build_grid, weight_statistics


@dataclass(frozen=True)
class RasterWindow:
    row_start: int
    row_count: int
    col_start: int
    col_count: int

    @property
    def shape(self) -> tuple[int, int]:
        return self.row_count, self.col_count

    def validate(self, shape: tuple[int, int]):
        if min(self.row_start, self.col_start) < 0 or min(self.row_count, self.col_count) <= 0:
            raise ValueError("Invalid raster window")
        if self.row_start + self.row_count > shape[0] or self.col_start + self.col_count > shape[1]:
            raise ValueError("Window exceeds input raster")

    def slices_inside(self, outer: "RasterWindow") -> tuple[slice, slice]:
        row, col = self.row_start - outer.row_start, self.col_start - outer.col_start
        RasterWindow(row, self.row_count, col, self.col_count).validate(outer.shape)
        return slice(row, row + self.row_count), slice(col, col + self.col_count)


def sha_array(array: np.ndarray) -> str:
    if not array.flags.c_contiguous:
        array = np.ascontiguousarray(array)
    return hashlib.sha256(memoryview(array).cast("B")).hexdigest()


def sha_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def atomic_json(path: Path, value: dict):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def configuration_fingerprint(config: dict) -> str:
    """Free RAM at invocation time is diagnostic, not a scientific parameter."""
    identity = dict(config)
    identity["preparation"] = dict(config["preparation"])
    identity["preparation"].pop("memory_budget", None)
    return hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()


def ensure_memory(shape: tuple[int, int], output_bytes: int = 0, reserve_gib: float = 15.0):
    info = {}
    for line in Path("/proc/meminfo").read_text().splitlines():
        key, value = line.split(":", 1)
        info[key] = int(value.split()[0]) * 1024
    # Includes float64 geometry temporaries, two complex work arrays and FFT scratch.
    estimated = int(np.prod(shape)) * 96 + output_bytes
    if info["MemAvailable"] - estimated < reserve_gib * 1024 ** 3:
        raise MemoryError(f"Need {estimated / 1024**3:.2f} GiB plus {reserve_gib} GiB reserve")
    return {"available_bytes_before": info["MemAvailable"], "estimated_peak_increment_bytes": estimated,
            "reserved_free_gib": reserve_gib}


def prepare_strip(slc_path: Path, metadata: PFAMetadata, read_window: RasterWindow,
                  range_tukey: float = 0.5, azimuth_tukey: float = 0.02,
                  workers: int = 2):
    if workers not in (1, 2):
        raise ValueError("This frontend allows at most two FFT workers")
    if not 0 <= range_tukey <= 1 or not 0 <= azimuth_tukey <= 1:
        raise ValueError("Tukey factors must be in [0,1]")
    shape = (metadata.image["rows"], metadata.image["columns"])
    read_window.validate(shape)
    fft_shape = tuple(fft.next_fast_len(n) for n in read_window.shape)
    memory = ensure_memory(fft_shape)
    with rasterio.Env(GDAL_CACHEMAX=64 * 1024 * 1024, GDAL_NUM_THREADS="2"):
        with rasterio.open(slc_path) as reader:
            if reader.shape != shape:
                raise ValueError("Raster and metadata shapes disagree")
            source = reader.read(1, window=Window(read_window.col_start, read_window.row_start,
                                                read_window.col_count, read_window.row_count),
                                 out_dtype="complex64")
    if not np.all(np.isfinite(source)):
        raise ValueError("Nonfinite input strip")
    if not np.any(source):
        raise ValueError("Zero input strip")
    source_sha = sha_array(source)
    source *= np.float32(metadata.image["scale_factor"])
    row_taper = tukey(read_window.row_count, azimuth_tukey).astype(np.float32)
    col_taper = tukey(read_window.col_count, range_tukey).astype(np.float32)
    tapered = source * row_taper[:, None]
    tapered *= col_taper[None, :]
    spectrum = fft.fft2(tapered, s=fft_shape, workers=workers)
    reconstructed = fft.ifft2(spectrum, workers=workers)[:source.shape[0], :source.shape[1]]
    roundtrip = float(np.linalg.norm((reconstructed - tapered).ravel()) / np.linalg.norm(tapered.ravel()))
    stat = slc_path.stat()
    details = {
        "slc_path": str(slc_path.resolve()), "slc_size_bytes": stat.st_size,
        "slc_mtime_ns": stat.st_mtime_ns, "full_raster_sha256": None,
        "input_strip_complex64_dn_sha256": source_sha,
        "source_units": "complex DN multiplied by metadata image.scale_factor",
        "scale_factor_applied": metadata.image["scale_factor"],
        "read_window": asdict(read_window), "fft_shape": list(fft_shape),
        "range_tukey_alpha": range_tukey, "azimuth_tukey_alpha": azimuth_tukey,
        "fft_roundtrip_relative_l2": roundtrip,
        "memory_budget": memory, "fft_workers": workers,
        "crop_approximation": "range cropping convolves the spectrum; no original polar samples recovered",
        "zero_padding": "at array end to scipy next_fast_len; output uses original pixel indices",
    }
    return source, spectrum, details


def extract_looks(source: np.ndarray, spectrum: np.ndarray, metadata: PFAMetadata,
                  read_window: RasterWindow, output_window: RasterWindow, specs: list[LookSpec],
                  frequency_axis_sign: int, output_dir: Path, preparation: dict,
                  range_support_fraction: float | None = None, workers: int = 2) -> dict:
    if workers not in (1, 2):
        raise ValueError("At most two workers")
    roi = output_window.slices_inside(read_window)
    source_files = sorted(Path(__file__).parent.glob("*.py"))
    source_hashes = {p.name: sha_file(p) for p in source_files}
    config = {
        "version": 1, "metadata": metadata.description(), "preparation": preparation,
        "output_window": asdict(output_window), "looks": [asdict(s) for s in specs],
        "frequency_axis_sign": frequency_axis_sign, "range_support_fraction": range_support_fraction,
        "range_support_status": "not additionally clipped" if range_support_fraction is None else
                                "conditional rectangle from processed_range_bandwidth; not raw RF support",
        "source_hashes": source_hashes,
        "output_taper_minimum": float(
            tukey(read_window.row_count, preparation["azimuth_tukey_alpha"])[roi[0]].min()
            * tukey(read_window.col_count, preparation["range_tukey_alpha"])[roi[1]].min()),
        "warnings": ["Vendor complex sign unresolved: keep both signs", "No cavity labels used",
                     "Image spectral windows, not exact CPHD inversion", "No acoustic depth coordinate",
                     "Carrier nominal; focus/terrain correction transfer not fully certified",
                     "Flat spectral time weights are not original pulse weights"],
        "config_identity_excludes": ["preparation.memory_budget"],
    }
    config_id = configuration_fingerprint(config)
    output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint_path = output_dir / "checkpoint.json"
    if checkpoint_path.exists():
        checkpoint = json.loads(checkpoint_path.read_text())
        if checkpoint["config_sha256"] != config_id:
            raise ValueError(f"Existing output has a different configuration: {output_dir}")
    else:
        checkpoint = {"config_sha256": config_id, "config": config, "completed_looks": {}}
        atomic_json(checkpoint_path, checkpoint)
    ensure_memory(spectrum.shape, len(specs) * int(np.prod(output_window.shape)) * 8)
    grid = build_grid(metadata, spectrum.shape, frequency_axis_sign, range_support_fraction)
    power = np.abs(spectrum) ** 2
    total_power = float(power.sum(dtype=np.float64))
    if total_power <= 0:
        raise ValueError("Zero strip energy")
    support_fraction = float(power[grid.support].sum(dtype=np.float64) / total_power)
    begun = time.monotonic()
    results = []
    for i, spec in enumerate(specs):
        path = output_dir / f"look_{i:03d}.npy"
        cached = checkpoint["completed_looks"].get(str(i))
        if cached is not None and path.exists() and sha_file(path) == cached["file_sha256"]:
            result = cached
        else:
            weights = grid.weights(spec)
            result = weight_statistics(grid, weights, power)
            result["weight_sha256"] = sha_array(weights)
            weighted = spectrum * weights
            reconstructed = fft.ifft2(weighted, workers=workers)
            look = np.ascontiguousarray(reconstructed[roi], dtype=np.complex64)
            if not np.all(np.isfinite(look)):
                raise ValueError("Nonfinite reconstructed look")
            temporary = path.with_suffix(".npy.tmp")
            with temporary.open("wb") as handle:
                np.save(handle, look, allow_pickle=False)
            temporary.replace(path)
            result.update({"index": i, "spec": asdict(spec),
                           "nominal_center_time_s": spec.center_time_s(metadata),
                           "file_sha256": sha_file(path),
                           "coherent_gain_normalized": False,
                           "elapsed_total_s": time.monotonic() - begun})
            checkpoint["completed_looks"][str(i)] = result
            atomic_json(checkpoint_path, checkpoint)
            del weights, weighted, reconstructed, look
        results.append(result)
        print(f"sign {frequency_axis_sign:+d} look {i + 1}/{len(specs)}: "
              f"t={result['nominal_center_time_s']:.6f}s, "
              f"flat std={result['flat_power_weight_time_std_s']:.6f}s", flush=True)
    stack = np.stack([np.load(output_dir / f"look_{i:03d}.npy", allow_pickle=False) for i in range(len(specs))])
    archive = output_dir / "looks.npz"
    temporary = archive.with_suffix(".npz.tmp")
    with temporary.open("wb") as handle:
        np.savez_compressed(
            handle, looks=stack, source_image=np.ascontiguousarray(source[roi]),
            row_indices=np.arange(output_window.row_start, output_window.row_start + output_window.row_count),
            col_indices=np.arange(output_window.col_start, output_window.col_start + output_window.col_count),
            look_center_time_s=np.array([r["nominal_center_time_s"] for r in results]),
            look_time_mean_flat_s=np.array([r["flat_power_weight_time_mean_s"] for r in results]),
            look_time_std_flat_s=np.array([r["flat_power_weight_time_std_s"] for r in results]),
            look_time_mean_power_s=np.array([r["observed_power_weight_time_mean_s"] for r in results]),
            look_time_std_power_s=np.array([r["observed_power_weight_time_std_s"] for r in results]),
            look_coherent_gain=np.array([r["window_coherent_gain_full_grid"] for r in results]),
            frequency_axis_sign=np.array(frequency_axis_sign),
        )
    temporary.replace(archive)
    manifest = {"config": config, "config_sha256": config_id,
                "grid_time_float32_sha256": sha_array(grid.time_s),
                "grid_angle_float32_sha256": sha_array(grid.alpha_rad),
                "spectrum_power_fraction_inside_angle_and_optional_range_support": support_fraction,
                "look_statistics": results, "output_npz": str(archive.resolve()),
                "output_npz_sha256": sha_file(archive), "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                "status": "conditional image-domain PFA subapertures; not a cavity detection"}
    atomic_json(output_dir / "manifest.json", manifest)
    return manifest
