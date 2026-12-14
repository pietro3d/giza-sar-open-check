"""Passo 2d: quadro d'insieme dalla SLC (solo ampiezza) per scegliere le regioni dalla geometria.
Nessuno spettro. Proiezione punto -> riga, colonna con gli assi dichiarati nei metadati della SLC."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from comune import *
from leggi_slc import SLCReader

META = json.load(open("/home/pietro/sar/data/meta_1004.json"))
G = META["collect"]["image"]["image_geometry"]
SCP = np.array(G["scene_reference_point_ecef"])
SCP_RC = np.array(G["scene_reference_point_row_col"], float)[::-1]          # (riga, colonna) della matrice
AX = np.array([G["col_direction"], G["row_direction"]])                    # asse delle righe (azimut), asse delle colonne (distanza)
SP = np.array([G["col_sample_spacing"], G["row_sample_spacing"]])
NORMAL = np.array(G["slant_plane_normal"])


def ecef_to_rc(p):
    return (np.atleast_2d(p) - SCP) @ AX.T / SP + SCP_RC


def enu_to_rc(p):
    return ecef_to_rc(enu_to_ecef(p))


def ll_to_enu(lat, lon, h=HAE0):
    return ecef_to_enu(geodetic_to_ecef(lat, lon, h))[0]


HB = 230.35 / 2
LUOGHI = {
    "Cheope centro": np.array([0, 0, 0.0]), "Cheope cima": np.array([0, 0, 138.5]),
    "SRP": ecef_to_enu(SRP_ECF)[0], "SCP": ecef_to_enu(SCP)[0],
    "Chefren": ll_to_enu(29.97608, 31.13078), "Micerino": ll_to_enu(29.97253, 31.12825),
    "Sfinge": ll_to_enu(29.97527, 31.13756),
}
SPIGOLI = np.array([[-HB, -HB, 0], [HB, -HB, 0], [HB, HB, 0], [-HB, HB, 0], [-HB, -HB, 0]])

BR, BC = 24, 4          # blocchi 1,01 m in azimut x 1,00 m in distanza obliqua


def blocco(args):
    r0, nr, c0, nc = args
    w = SLCReader().window(r0, nr, c0, nc)
    p = (w.real ** 2 + w.imag ** 2)
    return p.reshape(nr // BR, BR, nc // BC, BC).mean(axis=(1, 3)), p.reshape(nr // BR, BR, nc // BC, BC).max(axis=(1, 3))


if __name__ == "__main__":
    print("assi immagine nel riferimento locale (E, N, U):")
    print("  righe (azimut)  :", np.round(AX[0] @ BASIS.T, 4))
    print("  colonne (distanza):", np.round(AX[1] @ BASIS.T, 4))
    print("  normale al piano obliquo:", np.round(NORMAL @ BASIS.T, 4))
    for k, v in LUOGHI.items():
        rc = enu_to_rc(v)[0]
        print(f"  {k:14s} ENU {np.round(v,1)}  riga {rc[0]:9.1f} colonna {rc[1]:8.1f}")
    cc = enu_to_rc(LUOGHI["Cheope centro"])[0]
    r_lo = int(cc[0] - 1100 / SP[0]) // 512 * 512; r_hi = int(cc[0] + 1100 / SP[0]) // 512 * 512 + 512
    r_lo = max(r_lo, 0); r_hi = min(r_hi, 118909 // 512 * 512)
    c_lo, c_hi = 3584, 12288
    step = 512 * 3
    jobs = [(r, min(step, r_hi - r), c_lo, c_hi - c_lo) for r in range(r_lo, r_hi, step)]
    jobs = [j for j in jobs if j[1] % BR == 0]
    with Pool(16) as pool:
        res = pool.map(blocco, jobs)
    med = np.concatenate([a for a, b in res]); mx = np.concatenate([b for a, b in res])
    np.save(f"{DERIVATI}/slc_1004_quadro_media.npy", med.astype(np.float32))
    np.save(f"{DERIVATI}/slc_1004_quadro_max.npy", mx.astype(np.float32))
    json.dump({"r_lo": r_lo, "c_lo": c_lo, "BR": BR, "BC": BC, "shape": med.shape}, open(f"{DERIVATI}/slc_1004_quadro.json", "w"))
    print("quadro", med.shape, "righe da", r_lo, "colonne da", c_lo)
