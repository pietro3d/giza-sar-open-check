"""A POSTERIORI (3/12/2026, dopo la revisione indipendente), non sigillata. Stesse file e stessi tracking di C3/C4.
1) Regolazione che Seyfzadeh dichiara per il suo esperimento X50 (seyfzadeh_sui_filtri.txt r.151: «we are P=2. The M and T gates
   were wide open»): b/a>0,10, Track 1, P=2, S e modo aperti, settore tutto. P=2 non è nella griglia di filtri.mappe: lo calcolo
   con le stesse funzioni (filtri.apertura), e controllo che la mia funzione ridia la mappa primaria di filtri.mappe.
2) Confronto col resto del profilo CON la fila (obiezione della revisione): la fascia attesa è la più forte del suo stesso profilo?
Sola lettura su 42 e C3. Va lanciato con python -B."""
import sys, os
sys.dont_write_bytecode = True
from pathlib import Path
import numpy as np
D42 = Path("/home/pietro/giza_sar_per_codex/42_sette_filtri_20261201")
sys.path[:0] = [str(D42), str(D42 / "replica")]
os.chdir(D42)
import prova, filtri
from prova import Z, K, carica
QUI = Path("/home/pietro/giza_sar_per_codex/43_manu_20261203")
PRF, W = 105899.339, int(sys.argv[1]) if len(sys.argv) > 1 else 1990
out = []
def P(*a):
    out.append(" ".join(str(x) for x in a)); print(out[-1], flush=True)
def mappa(s, b, soglia, t, p, settore="tutto"):
    amm = (s > 0) & (b > soglia) & filtri.maschera_settore(settore, K, W)[None, None, :]
    vivo = filtri.apertura(amm, t, 2)
    val = np.max(s, axis=2, where=vivo, initial=0)
    return np.where(filtri.apertura(val > 0, p, 0), val, 0).astype(np.float32)
REG = {"primaria (b/a>0,10, Track 10, P=8)": (0.10, 10, 8), "X50 dichiarata (b/a>0,10, Track 1, P=2)": (0.10, 1, 2),
       "larga (b/a>0,10, Track 1, P=1)": (0.10, 1, 1), "b/a>0,10, Track 1, P=3": (0.10, 1, 3)}
q0, kz = carica(("piana", "intera", "reale", "nominale"), "lineare")
m_per_riga = (1 / PRF) / (filtri.modo(kz, Z, W) / W / Z[None, :]).mean()
s, b = filtri.linea(q0, kz, Z, W)
M0 = {n: mappa(s, b, *r) for n, r in REG.items()}
rif = filtri.mappe(s, b, K, W)
P("controllo dello strumento: scarto massimo fra la mia mappa e filtri.mappe, primaria", float(np.abs(M0["primaria (b/a>0,10, Track 10, P=8)"] - rif[0.10, 10, "tutto", "aperto", 8]).max()),
  "; larga", float(np.abs(M0["larga (b/a>0,10, Track 1, P=1)"] - rif[0.10, 1, "tutto", "aperto", 1]).max()),
  "; Track 1 P=3", float(np.abs(M0["b/a>0,10, Track 1, P=3"] - rif[0.10, 1, "tutto", "aperto", 3]).max()))
del rif, s, b
centri = np.arange(13.5, 144.51, .5)
def larghe(prof): return np.array([prof[np.abs(Z - c) <= 5.5].mean() for c in centri])
N0 = {n: larghe(m.mean(axis=0)) for n, m in M0.items()}
for n in REG:
    v = N0[n]; P(f"SENZA fila, {n}: fasce larghe ±5,5 m, mediana {np.median(v):.6f}, 95° percentile {np.percentile(v,95):.6f}, massimo {v.max():.6f} a {centri[v.argmax()]:.1f} m; celle accese z>=8: {100*(M0[n][:, Z>=8.]>0).mean():.1f}%")
FILE = {(30, 627): QUI / "C3", (10, 627): QUI / "C3", (30, 330): D42, (10, 330): D42, (30, 927): D42}
for (f, r), d in FILE.items():
    q = np.load(d / "tracking" / f"K{K}_intera_piana_riflettore{f}_r{r}.npz")["q"]
    s, b = filtri.linea(q, kz, Z, W); za = r * m_per_riga
    P(f"\n## fila x{f} a {r} pixel di azimut, quota attesa {za:.2f} m")
    P("| regolazione | massimo del profilo (z>=8) | fascia larga attesa con / senza / rapporto | diviso la fascia più forte SENZA fila | fascia larga più forte CON la fila (centro) | fascia più forte CON la fila oltre 15 m dall'attesa (centro) | attesa diviso quella lontana | centri lontani che superano il massimo senza fila | celle accese nella fascia larga con / senza |")
    P("|---|---|---|---|---|---|---|---|---|")
    for n, reg in REG.items():
        m = mappa(s, b, *reg); pc = m.mean(axis=0); v = larghe(pc)
        i = int(np.argmin(np.abs(centri - za))); fa = np.abs(Z - za) <= 5.5
        al, bl = pc[fa].mean(), M0[n].mean(axis=0)[fa].mean()
        lont = np.abs(centri - za) > 15
        zmax = Z[Z >= 8.][np.argmax(pc[Z >= 8.])]
        P(f"| {n} | {zmax:.2f} | {al:.6f} / {bl:.6f} / {al/bl if bl>0 else float('nan'):.2f} | {al/N0[n].max():.2f} | {v.max():.6f} ({centri[v.argmax()]:.1f}) | {v[lont].max():.6f} ({centri[lont][v[lont].argmax()]:.1f}) | {al/v[lont].max():.2f} | {(v[lont] > N0[n].max()).sum()} su {lont.sum()} | {100*(m[:, fa]>0).mean():.1f}% / {100*(M0[n][:, fa]>0).mean():.1f}% |")
    del s, b
(QUI / f"TABELLE_C5_regolazione_x50_W{W}.md").write_text(f"# C5, A POSTERIORI (3/12/2026), W={W}: regolazione dichiarata per X50 (Track aperto, P=2) e confronto col resto del profilo con la fila\n\n" + "\n".join(out) + "\n")
