"""Controlli finali dopo la revisione indipendente (3/12/2026). Sola lettura.
1) prova piccola, fase uguale: tono in q (centro meno media dei 2 fianchi, 1 riquadro per lato) alle 3 dimensioni del riquadro;
2) primaria W=1990, punti x30 a 627: fascia più forte lontana dall'attesa su TUTTE le finestre di 22 celle, al variare della soglia di distanza."""
import sys, os
sys.dont_write_bytecode = True
from pathlib import Path
import numpy as np
PASSO = np.array([0.065632, 0.09762]); PRF = 105899.339
D = '/home/pietro/giza_sar_per_codex/43_manu_20261203/prog/mini/'
I0, K, POS = 980, 1400, [15, 22, 30, 38, 45]; k = np.arange(K); f0 = 330 / PRF
def tono(sig, f):
    M = np.column_stack([np.ones(K), k - K/2, np.cos(2*np.pi*f*k), np.sin(2*np.pi*f*k)])
    c = np.linalg.lstsq(M, sig, rcond=None)[0]
    return np.hypot(c[2], c[3])
q = lambda y: [y[:, 3*j, 1] - 0.5 * (y[:, 3*j+1, 1] + y[:, 3*j+2, 1]) for j in range(len(POS))]
m = lambda Q: np.mean([tono(x, f0) for x in Q])
print("1) prova piccola, x30 a 330, q con 1 riquadro per lato, micron alla frequenza attesa")
print("| riquadro | senza punti | con punti, fase casuale | senza punti (coppia della fase uguale) | con punti, fase uguale |")
for tag in ("ctx64_nuc12x16", "ctx128_nuc24x32", "ctx128_nuc48x64"):
    L = lambda nome: np.load(D + f'y_{nome}_i{I0}_K{K}_A30_r330_{tag}.npy')[..., :2] * PASSO * 1e6
    a, b = L('senza'), L('con')
    a0 = np.load(D + f'y_senza_i{I0}_K{K}_A30_r330_{tag}_fasezero.npy')[..., :2] * PASSO * 1e6
    b0 = np.load(D + f'y_con_i{I0}_K{K}_A30_r330_{tag}_fasezero.npy')[..., :2] * PASSO * 1e6
    print(f"| {tag} | {m(q(a)):.1f} | {m(q(b)):.1f} | {m(q(a0)):.1f} | {m(q(b0)):.1f} | senza e senza(fasezero) uguali: {bool(np.array_equal(a, a0))}")
D42 = Path("/home/pietro/giza_sar_per_codex/42_sette_filtri_20261201")
sys.path[:0] = [str(D42), str(D42 / "replica")]; os.chdir(D42)
import prova, filtri
from prova import Z, K as KK, carica
QUI = Path("/home/pietro/giza_sar_per_codex/43_manu_20261203")
W = 1990
def mappa(s, b, soglia, t, p, settore="tutto"):
    amm = (s > 0) & (b > soglia) & filtri.maschera_settore(settore, KK, W)[None, None, :]
    vivo = filtri.apertura(amm, t, 2)
    val = np.max(s, axis=2, where=vivo, initial=0)
    return np.where(filtri.apertura(val > 0, p, 0), val, 0).astype(np.float32)
q0, kz = carica(("piana", "intera", "reale", "nominale"), "lineare")
m_per_riga = (1 / PRF) / (filtri.modo(kz, Z, W) / W / Z[None, :]).mean()
s, b = filtri.linea(q0, kz, Z, W); p0 = mappa(s, b, 0.10, 10, 8).mean(axis=0); del s, b
qq = np.load(QUI / "C3" / "tracking" / f"K{KK}_intera_piana_riflettore30_r627.npz")["q"]
s, b = filtri.linea(qq, kz, Z, W); p1 = mappa(s, b, 0.10, 10, 8).mean(axis=0); del s, b
za = 627 * m_per_riga
n = 22; cs = np.convolve(p1, np.ones(n) / n, mode="valid"); c0 = np.convolve(p0, np.ones(n) / n, mode="valid")
zc = np.convolve(Z, np.ones(n) / n, mode="valid")          # centro vero di ogni finestra di 22 celle
att = p1[np.abs(Z - za) <= 5.5].mean()
print(f"\n2) primaria W={W}, x30 a 627: quota attesa {za:.2f}; fascia attesa {att:.6f}; celle nella fascia attesa {int((np.abs(Z - za) <= 5.5).sum())}")
print(f"   massimo SENZA punti su tutte le finestre di 22 celle (centri {zc[0]:.2f}-{zc[-1]:.2f}): {c0.max():.6f} a {zc[c0.argmax()]:.2f} m; sui soli centri 13,5-144,5: {c0[(zc>=13.5)&(zc<=144.5)].max():.6f}")
for dist in (11.0, 14.5, 14.9, 15.0, 15.5, 16.0, 20.0):
    lont = np.abs(zc - za) > dist
    j = np.argmax(np.where(lont, cs, -1))
    print(f"   finestre col centro a più di {dist:>4} m dall'attesa: la più forte vale {cs[j]:.6f} (centro {zc[j]:.2f}); attesa diviso quella = {att/cs[j]:.2f}; finestre che superano il massimo senza punti: {int((cs[lont] > c0.max()).sum())} su {int(lont.sum())}")
