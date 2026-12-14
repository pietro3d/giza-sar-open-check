"""Passo 2h: piena apertura (tutti i 32,87 s) su una finestra piccola attorno all'SCP, sulla griglia della SLC a
passo pieno. Salva la mia immagine e la finestra della SLC (con margine in colonne per lo scarto di 13 colonne).
Uso: passo2h_piena_apertura.py [tassello] [riga0] [colonna0] [mezze_righe] [mezze_colonne] [quota] [etichetta] [correzioni: t, c, tc]"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *
from slcgeo import *
from leggi_slc import SLCReader

nome = sys.argv[1] if len(sys.argv) > 1 else "srp"
R0 = int(sys.argv[2]) if len(sys.argv) > 2 else 59452
C0 = int(sys.argv[3]) if len(sys.argv) > 3 else 6214
HR = int(sys.argv[4]) if len(sys.argv) > 4 else 384
HC = int(sys.argv[5]) if len(sys.argv) > 5 else 40
quota = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0
et = sys.argv[7] if len(sys.argv) > 7 else "srp"
corr = sys.argv[8] if len(sys.argv) > 8 else ""
MARG = 32
T = Tassello(nome, "tile_1004")
print("tassello", nome, "tempi", T.t[0], T.t[-1], "n", len(T.t), "quota", quota, flush=True)
rows = np.arange(R0 - HR, R0 + HR); cols = np.arange(C0 - HC, C0 + HC)
rr, cc = np.meshgrid(rows, cols, indexing="ij")
p = rc_to_ecef(rr.ravel(), cc.ravel(), UP, quota)
t0 = time.time()
img = retroproietta(T, p, corr=corr).reshape(rr.shape)
print(f"retroproiezione: {time.time() - t0:.0f} s, |img| medio {np.abs(img).mean():.4g}", flush=True)
S = SLCReader().window(R0 - HR, 2 * HR, C0 - HC - MARG, 2 * HC + 2 * MARG)
np.save(f"{DERIVATI}/piena_bp_{et}.npy", img.astype(np.complex64)); np.save(f"{DERIVATI}/piena_slc_{et}.npy", S)
print("salvati", img.shape, S.shape)
