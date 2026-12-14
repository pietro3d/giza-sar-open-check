"""Lettore minimo di GeoTIFF a una banda (float32 o interi), a tasselli o a strisce, non compresso o deflate,
con predittore 1, 2 o 3. Solo numpy e zlib. Serve per il DEM Copernicus e per la griglia del geoide EGM2008."""
import struct, zlib
import numpy as np

_T = {1: "B", 2: "c", 3: "H", 4: "I", 5: "I", 6: "b", 8: "h", 9: "i", 11: "f", 12: "d", 16: "Q"}


class Tiff:
    def __init__(self, path):
        self.f = open(path, "rb")
        h = self.f.read(8)
        self.bo = "<" if h[:2] == b"II" else ">"
        assert struct.unpack(self.bo + "H", h[2:4])[0] == 42, "solo TIFF classico"
        self.f.seek(struct.unpack(self.bo + "I", h[4:8])[0])
        n = struct.unpack(self.bo + "H", self.f.read(2))[0]
        self.tag = {}
        for raw in [self.f.read(12) for _ in range(n)]:
            tag, typ, cnt, val = struct.unpack(self.bo + "HHI4s", raw)
            k = cnt * (2 if typ == 5 else 1)
            sz = struct.calcsize(_T[typ]) * k
            if sz > 4:
                self.f.seek(struct.unpack(self.bo + "I", val)[0]); val = self.f.read(sz)
            self.tag[tag] = val[:sz] if typ == 2 else struct.unpack(self.bo + _T[typ] * k, val[:sz])
        t = self.tag
        self.w, self.h = t[256][0], t[257][0]
        self.bits, self.comp = t[258][0], t[259][0]
        self.pred = t.get(317, (1,))[0]
        self.fmt = t.get(339, (1,))[0]
        assert t.get(277, (1,))[0] == 1 and self.comp in (1, 8, 32946), ("compressione", self.comp)
        self.tiled = 322 in t
        if self.tiled:
            self.tw, self.th, self.off, self.cnt = t[322][0], t[323][0], t[324], t[325]
        else:
            self.tw, self.th, self.off, self.cnt = self.w, t.get(278, (self.h,))[0], t[273], t[279]
        self.nx = -(-self.w // self.tw)
        self.scale, self.tie = t[33550], t[33922]
        gk = t.get(34735, ())
        self.keys = {gk[i]: gk[i + 3] for i in range(4, len(gk), 4)}
        self.punto = self.keys.get(1025, 1) == 2          # True: il valore e' riferito al centro del pixel (i, j) interi
        self.cache = {}

    def blocco(self, k):
        if k in self.cache:
            return self.cache[k]
        self.f.seek(self.off[k]); raw = self.f.read(self.cnt[k])
        if self.comp != 1:
            raw = zlib.decompress(raw)
        nb = self.bits // 8
        rows = len(raw) // (self.tw * nb)
        b = np.frombuffer(raw, np.uint8).reshape(rows, self.tw * nb)
        if self.pred == 3:
            b = np.cumsum(b, axis=1, dtype=np.uint8)
            b = b.reshape(rows, nb, self.tw).transpose(0, 2, 1)             # i byte piu' significativi vengono prima
            a = np.ascontiguousarray(b).view(">f4" if nb == 4 else ">f8")[..., 0]
        else:
            dt = {(3, 32): "f4", (3, 64): "f8", (1, 16): "u2", (2, 16): "i2", (2, 32): "i4", (1, 8): "u1"}[(self.fmt, self.bits)]
            a = np.ascontiguousarray(b).view(self.bo + dt)
            if self.pred == 2:
                a = np.cumsum(a, axis=1, dtype=a.dtype)
        self.cache[k] = np.asarray(a, np.float64)
        return self.cache[k]

    def px(self, i, j):
        i = np.asarray(i); j = np.asarray(j)
        out = np.empty(i.shape)
        k = (i // self.th) * self.nx + (j // self.tw)
        for kk in np.unique(k):
            m = k == kk
            out[m] = self.blocco(int(kk))[i[m] % self.th, j[m] % self.tw]
        return out

    def indici(self, lat, lon):
        d = 0.0 if self.punto else 0.5
        j = self.tie[0] + (np.asarray(lon, float) - self.tie[3]) / self.scale[0] - d
        i = self.tie[1] + (self.tie[4] - np.asarray(lat, float)) / self.scale[1] - d
        return i, j

    def valore(self, lat, lon):
        """Interpolazione bilineare alla latitudine e longitudine date (gradi)."""
        i, j = self.indici(lat, lon)
        i0 = np.clip(np.floor(i).astype(int), 0, self.h - 2); j0 = np.clip(np.floor(j).astype(int), 0, self.w - 2)
        a, b = i - i0, j - j0
        return ((1 - a) * (1 - b) * self.px(i0, j0) + (1 - a) * b * self.px(i0, j0 + 1)
                + a * (1 - b) * self.px(i0 + 1, j0) + a * b * self.px(i0 + 1, j0 + 1))
