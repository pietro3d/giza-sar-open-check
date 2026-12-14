"""Passo 2o: il tempo di riferimento del file (RcvTime - TxTime) contiene gia' il ritardo troposferico?
Si confronta, impulso per impulso, con il tempo geometrico di andata e ritorno verso il punto di riferimento."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from comune import *

P = PVP()
raw = np.load(PVP_RAW); lay = json.load(open(LAYOUT))


def col(name, k=0):
    f = [x for x in lay["fields"] if x[0] == name][0]
    return np.ascontiguousarray(raw[:, f[1] * 8 + k * 8:f[1] * 8 + k * 8 + 8]).view(">f8").ravel().astype("f8")


tro, ion, ref = col("TDTropoSRP"), col("TDIonoSRP"), col("RefTime")
toa1, toa2 = col("TOA1"), col("TOA2")
print(f"TDTropoSRP: min {tro.min():.6e}  max {tro.max():.6e}  valori distinti {len(np.unique(tro))}  -> {tro.mean() * C:.4f} m andata e ritorno")
print(f"TDIonoSRP : min {ion.min():.6e}  max {ion.max():.6e}  valori distinti {len(np.unique(ion))}")
print(f"TOA1 {toa1.min():.6e}..{toa1.max():.6e}   TOA2 {toa2.min():.6e}..{toa2.max():.6e}")
geo = P.r_srp / C
d = (P.rc_t - P.tx_t) - geo
print(f"(RcvTime - TxTime) - geometrico: media {d.mean():.6e} s, min {d.min():.6e}, max {d.max():.6e}, dev. st. {d.std():.3e}")
print(f"   in metri andata e ritorno: media {d.mean() * C:.4f}, min {d.min() * C:.4f}, max {d.max() * C:.4f}")
print(f"   meno TDTropoSRP: media {(d - tro).mean() * C:.5f} m, dev. st. {(d - tro).std() * C:.5f} m")
# precisione numerica dei tempi (doppia precisione su ~33 s): un passo vale
print(f"   passo della doppia precisione a 33 s: {np.spacing(33.0):.2e} s = {np.spacing(33.0) * C * 1000:.4f} mm")
# andamento lungo l'apertura: differenza ai bordi rispetto al centro
ic = np.argmin(P.r_srp)
for j in (0, len(d) // 4, ic, 3 * len(d) // 4, len(d) - 1):
    print(f"   impulso {j:6d} t = {P.t[j]:7.3f} s: differenza {d[j] * C:.4f} m")
print(f"RefTime: min {ref.min():.6f} max {ref.max():.6f}; RefTime - t medio: {np.abs(ref - P.t).max():.3e}")
# SRP fisso?
print(f"SRPPos: spostamento massimo {np.linalg.norm(P.srp - P.srp[0], axis=1).max():.4f} m; meno SRP_ECF {np.linalg.norm(P.srp[0] - SRP_ECF):.4f} m")
