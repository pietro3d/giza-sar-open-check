"""Passo 2c: orientamento. Mappa di potenza a bassa risoluzione dal grezzo (0,2 s al centro, distanza x Doppler)
contro la stessa mappa dalla SLC Capella. Decide il verso della distanza e dell'azimut e misura lo scarto."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json, time
from multiprocessing import Pool
import numpy as np
from scipy import fft
from comune import *
from leggi_slc import SLCReader

OUT = DERIVATI + "/slc_1004_pot_8x16.npy"


def reduce_row(ir):
    R = SLCReader(); row = []
    with open(R.path, "rb") as f:
        for ic in range(R.tc):
            p = np.abs(R.tile(ir, ic, f)) ** 2
            row.append(p.reshape(64, 8, 32, 16).sum((1, 3)))
    return np.hstack(row)


if __name__ == "__main__":
    R = SLCReader()
    if not os.path.exists(OUT):
        t = time.time()
        with Pool(16) as pool:
            m = np.vstack(pool.map(reduce_row, range(R.tr)))
        np.save(OUT, m.astype(np.float32)); print(f"SLC ridotta {m.shape} in {time.time()-t:.0f} s")
    slc = np.load(OUT)[: (R.rows // 8), : (R.cols // 16)]
    # SLC a blocchi di 192 righe (8,09 m di azimut) x 32 colonne (7,99 m di distanza)
    S = slc[: slc.shape[0] // 24 * 24, : slc.shape[1] // 2 * 2].reshape(slc.shape[0] // 24, 24, slc.shape[1] // 2, 2).sum((1, 3))
    meta = json.load(open("/home/pietro/sar/data/meta_1004.json"))["collect"]["image"]["image_geometry"]
    scp_col, scp_row = meta["scene_reference_point_row_col"]
    print("SLC: righe", R.rows, "colonne", R.cols, "SCP riga", scp_row, "colonna", scp_col, "mappa", S.shape)

    P = PVP(); n0 = int(np.argmin(P.r_srp)); NB = 2048; a = n0 - NB // 2
    raw = np.fromfile(CPHD, dtype=">i2", count=NB * NS * 2, offset=SIGNAL_OFFSET + a * NS * 4).reshape(NB, NS, 2)
    x = (raw[..., 0].astype(np.float32) + 1j * raw[..., 1].astype(np.float32)) * P.amp[a:a + NB, None].astype(np.float32)
    del raw
    rc = fft.fftshift(fft.fft(x, axis=1, workers=16), axes=1)[:, NS // 2 - 7040: NS // 2 + 7040]
    del x
    rd = np.abs(fft.fftshift(fft.fft(rc * np.hanning(NB)[:, None].astype(np.float32), axis=0, workers=16), axes=0)) ** 2
    tt = P.t[a:a + NB]; prf = 1 / np.diff(tt).mean(); dfd = prf / NB
    az_m = dfd * LAM * (P.r_srp[n0] / 2) / 2 / 7263.636    # metri di azimut per bin Doppler (r_srp e' andata piu' ritorno)
    print(f"grezzo: PRF {prf:.1f} Hz, bin Doppler {dfd:.3f} Hz = {az_m:.2f} m; mappa distanza a 32 bin = {32*C/2/(NS*SCSS):.2f} m")
    G = rd.reshape(NB, 440, 32).sum(2)                    # (Doppler, distanza): Doppler crescente, distanza crescente
    half = int(round(2500 / az_m)); G = G[NB // 2 - half: NB // 2 + half]
    # porta l'asse Doppler al passo della SLC (8,09 m) per interpolazione lineare
    step_slc = 192 * meta["col_sample_spacing"]
    src = (np.arange(G.shape[0]) - half) * az_m
    dst = (np.arange(int(2 * 2500 / step_slc)) - int(2500 / step_slc)) * step_slc
    Gi = np.vstack([np.interp(dst, src, G[:, j]) for j in range(G.shape[1])]).T

    def norm(m):
        m = np.log10(m + 1e-3 * np.median(m)); m = m - m.mean(); return m / m.std()
    Sn = norm(S)
    big = (1024, 1024)
    FS = fft.rfft2(Sn, big)
    for name, M in [("distanza diretta, azimut diretto", Gi), ("distanza diretta, azimut ribaltato", Gi[::-1]),
                    ("distanza ribaltata, azimut diretto", Gi[:, ::-1]), ("distanza ribaltata, azimut ribaltato", Gi[::-1, ::-1])]:
        Mn = norm(M)
        xc = fft.irfft2(FS * np.conj(fft.rfft2(Mn, big)), big) / np.sqrt(Sn.size * Mn.size)
        k = np.unravel_index(np.argmax(xc), xc.shape)
        lag = [k[0] if k[0] < 512 else k[0] - 1024, k[1] if k[1] < 512 else k[1] - 1024]
        pk = xc.max(); x2 = xc.copy()
        ii, jj = np.ogrid[:1024, :1024]
        x2[(np.minimum((ii - k[0]) % 1024, (k[0] - ii) % 1024) < 12) & (np.minimum((jj - k[1]) % 1024, (k[1] - jj) % 1024) < 12)] = -1
        print(f"  {name:38s}: picco {pk:.3f} a scarto (azimut {lag[0]:4d}, distanza {lag[1]:4d}) blocchi; massimo fuori dal picco {x2.max():.3f}")
    np.save(DERIVATI + "/grezzo_1004_mappa_bassa.npy", Gi.astype(np.float32)); np.save(DERIVATI + "/slc_1004_mappa_bassa.npy", S.astype(np.float32))
