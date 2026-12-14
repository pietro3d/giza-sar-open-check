"""Fetch the part of the public ICEYE X50 SLC that the test uses, anonymously, by HTTP range requests.

Scene: ICEYE Dwell Precise, product 4806740, 2 June 2025 (ICEYE open data catalog on AWS).
It reads only tile rows 25 to 27 of the uncompressed BigTIFF (image rows 12800 to 14335, all 76182
image columns), about 470 MB out of 10 GB, and writes them as input/iceye/4806740/ice_r{row}_c{a}-{b}.npy,
the layout replica/scene.py reads. A manifest with the SHA-256 of every file goes to input/iceye/manifest.json.
In the TIFF the long axis (76182 columns) is azimuth. replica/scene.py transposes it, so in the code
arrays are (azimuth, range).
Needs numpy and requests. Use: python get_x50_tiles.py
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import hashlib, json, struct, time
import numpy as np
import requests

HERE = Path(__file__).resolve().parent
DATA = HERE / 'input' / 'iceye' / '4806740'
ITEM = 'ICEYE_STQ4S3_20250602T202139Z_4806740_X50_SLEDP'
URL = f'https://iceye-open-data-catalog.s3.amazonaws.com/data/dwell-precise/{ITEM}/{ITEM}_SLC.tif'
SIZE = 10017264302
NROW, NCOL, TILE = 29730, 76182, 512
NCT = (NCOL + TILE - 1) // TILE


def read_range(start, stop):
    for i in range(4):
        try:
            with requests.get(URL, headers={'Range': f'bytes={start}-{stop-1}'}, stream=True, timeout=(10, 60)) as r:
                r.raise_for_status()
                if r.status_code != 206 or r.headers.get('Content-Range') != f'bytes {start}-{stop-1}/{SIZE}':
                    raise ValueError(f'Unexpected range response {r.status_code}')
                data = r.content
                if len(data) != stop - start:
                    raise ValueError('Short read')
                return data
        except requests.RequestException:
            if i == 3:
                raise
            time.sleep(1 + i)


def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(4 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def collect():
    DATA.mkdir(parents=True, exist_ok=True)
    head = read_range(0, 140000)
    off = struct.unpack_from('<Q', head, 8)[0]
    n = struct.unpack_from('<Q', head, off)[0]
    tags = {k: (typ, count, v) for k, typ, count, v in
            (struct.unpack_from('<HHQQ', head, off + 8 + 20 * i) for i in range(n))}
    assert tags[256][-1] == NCOL and tags[257][-1] == NROW and tags[259][-1] == 1 and tags[277][-1] == 2 and tags[284][-1] == 1
    assert tags[322][-1] == TILE and tags[323][-1] == TILE and tags[339][-1] == 65537
    offsets = np.frombuffer(head, '<u8', tags[324][1], tags[324][2])
    counts = np.frombuffer(head, '<u4', tags[325][1], tags[325][2])
    assert (counts == TILE * TILE * 4).all()
    jobs = [(r, c, min(c + 4, NCT)) for r in (25, 26, 27) for c in range(0, NCT, 4)]

    def fetch(job):
        r, c, e = job
        dest = DATA / f'ice_r{r}_c{c}-{e}.npy'
        if dest.exists():
            return dest
        i = r * NCT + c
        j = r * NCT + e - 1
        start = int(offsets[i])
        stop = int(offsets[j]) + int(counts[j])
        assert stop - start <= (e - c) * (4 + TILE * TILE * 4 + 4)
        raw = read_range(start, stop)
        slices = [np.frombuffer(raw, '<u2', TILE * TILE * 2, int(o) - start).reshape(TILE, TILE, 2) for o in offsets[i:j + 1]]
        tmp = dest.with_suffix('.tmp.npy')
        np.save(tmp, np.concatenate(slices, axis=1))
        tmp.replace(dest)
        return dest

    with ThreadPoolExecutor(max_workers=8) as ex:
        files = list(ex.map(fetch, jobs))
    record = dict(url=URL, header_sha256=hashlib.sha256(head).hexdigest(), image_rows=[12800, 14336], tile_rows=[25, 26, 27],
                  files={p.name: sha256(p) for p in files})
    (DATA.parent / 'manifest.json').write_text(json.dumps(record, indent=2) + '\n')
    print(len(files), 'files,', sum(p.stat().st_size for p in files), 'bytes in', DATA)


if __name__ == '__main__':
    collect()
