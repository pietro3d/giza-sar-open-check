"""Lettore minimo della SLC Capella (BigTIFF, tasselli 512x512, deflate, interi complessi 16+16). Solo numpy e zlib."""
import struct, zlib
import numpy as np

SLC = "/mnt/d/giza_sar_dati/capella/slc_1004.tif"


class SLCReader:
    def __init__(self, path=SLC):
        self.path = path
        with open(path, "rb") as f:
            h = f.read(16)
            assert h[:2] == b"II" and struct.unpack("<H", h[2:4])[0] == 43, "atteso BigTIFF little-endian"
            f.seek(struct.unpack("<Q", h[8:16])[0])
            n = struct.unpack("<Q", f.read(8))[0]
            tags = {}
            for _ in range(n):
                t, ty, c, v = struct.unpack("<HHQQ", f.read(20))
                tags[t] = (ty, c, v)
            self.cols, self.rows = tags[256][2], tags[257][2]
            assert tags[259][2] == 8 and tags[317][2] == 1 and tags[322][2] == 512 and tags[323][2] == 512 and tags[339][2] == 5
            ty, c, v = tags[324]; f.seek(v); self.off = np.frombuffer(f.read(8 * c), "<u8")
            ty, c, v = tags[325]; f.seek(v); self.nbytes = np.frombuffer(f.read(4 * c), "<u4")
        self.tc, self.tr = -(-self.cols // 512), -(-self.rows // 512)
        assert len(self.off) == self.tc * self.tr

    def tile(self, ir, ic, f=None):
        k = ir * self.tc + ic
        own = f is None
        f = f or open(self.path, "rb")
        f.seek(int(self.off[k])); buf = zlib.decompress(f.read(int(self.nbytes[k])))
        if own:
            f.close()
        a = np.frombuffer(buf, "<i2").reshape(512, 512, 2)
        return a[..., 0].astype(np.float32) + 1j * a[..., 1].astype(np.float32)

    def window(self, r0, nr, c0, nc):
        out = np.zeros((nr, nc), np.complex64)
        with open(self.path, "rb") as f:
            for ir in range(r0 // 512, (r0 + nr - 1) // 512 + 1):
                for ic in range(c0 // 512, (c0 + nc - 1) // 512 + 1):
                    t = self.tile(ir, ic, f)
                    rs, cs = ir * 512, ic * 512
                    a, b = max(r0, rs), min(r0 + nr, rs + 512)
                    c, d = max(c0, cs), min(c0 + nc, cs + 512)
                    out[a - r0:b - r0, c - c0:d - c0] = t[a - rs:b - rs, c - cs:d - cs]
        return out
