"""Addendum C3: analisi fissata prima dei tracking. Non scrive nel 42."""
import sys, os, json
from pathlib import Path
import numpy as np
D42 = Path("/home/pietro/giza_sar_per_codex/42_sette_filtri_20261201")
sys.path[:0] = [str(D42), str(D42 / "replica")]
os.chdir(D42)
import prova, filtri
from prova import Z, K, carica
C3 = Path("/home/pietro/giza_sar_per_codex/43_manu_20261203/C3")
PRF, W, RIGHE = 105899.339, 1990, 627
PRIM = (0.10, 10, "tutto", "aperto", 8)
out = []
def P(*a):
    out.append(" ".join(str(x) for x in a)); print(out[-1], flush=True)
q0, kz = carica(("piana", "intera", "reale", "nominale"), "lineare")
m_per_riga = (1 / PRF) / (filtri.modo(kz, Z, W) / W / Z[None, :]).mean()
za = RIGHE * m_per_riga
# controllo dello strumento
nuovo = np.load(C3 / "tracking" / f"K{K}_intera_piana_riflettore30_r330.npz")["q"]
vecchio = np.load(D42 / "tracking" / f"K{K}_intera_piana_riflettore30_r330.npz")["q"]
scarto = float(np.abs(nuovo - vecchio).max())
P(f"Controllo dello strumento: scarto massimo fra q x30 r330 rifatto oggi e quello del 1/12 = {scarto:.3e} m ->", "OK" if scarto < 1e-9 else "NON VALIDA")
def mappe_di(q):
    s, b = filtri.linea(q, kz, Z, W); return filtri.mappe(s, b, K, W)
M0 = mappe_di(q0)
M = {f: mappe_di(np.load(C3 / "tracking" / f"K{K}_intera_piana_riflettore{f}_r{RIGHE}.npz")["q"]) for f in (30, 10)}
def fascia(zc, semi): return np.abs(Z - zc) <= semi
def medie(ch, f, semi, zc=None):
    zc = za if zc is None else zc
    return float(M[f][ch].mean(axis=0)[fascia(zc, semi)].mean()), float(M0[ch].mean(axis=0)[fascia(zc, semi)].mean())
P(f"\nQuota attesa: {RIGHE} righe x {m_per_riga:.5f} = {za:.2f} m")
P("\n### Previsioni")
a, b = medie(PRIM, 30, 5.5); r1 = a / b if b > 0 else float("inf")
P(f"1. Primaria, x30, fascia larga ±5,5 m: con {a:.5f}, senza {b:.5f}, rapporto {r1:.2f} ->", "AVVERATA" if r1 >= 2.0 else "NON AVVERATA")
ps = M0[PRIM].mean(axis=0); centri = np.arange(13.5, 144.51, .5)
nulle = np.array([ps[fascia(c, 5.5)].mean() for c in centri]); p95 = float(np.percentile(nulle, 95))
P(f"2. Primaria, x30: media fascia larga con la fila {a:.5f}; senza fila a tutte le quote: mediana {np.median(nulle):.5f}, 95° percentile {p95:.5f}, massimo {nulle.max():.5f} ->", "AVVERATA" if a > p95 else "NON AVVERATA")
si = no = vuote = solo_con = 0; per_ba = {}
for ch in M0:
    x, y = medie(ch, 30, 1.5)
    if y == 0:
        if x == 0: vuote += 1
        else: solo_con += 1
        continue
    ok = x / y >= 2.0; si += ok; no += (not ok)
    d = per_ba.setdefault(ch[0], [0, 0]); d[0 if ok else 1] += 1
quota = si / (si + no) if si + no else float("nan")
P(f"3. 270 combinazioni, x30, fascia stretta: senza fila non vuota in {si + no}; rapporto >= 2,0 in {si} ({100*quota:.1f}%), sotto in {no}; vuota con e senza in {vuote}; vuota senza e non vuota con in {solo_con} ->", "AVVERATA" if quota >= .8 else "NON AVVERATA")
P("   per b/a (>= 2,0 / sotto): " + "; ".join(f">{k:.2f}: {v[0]}/{v[1]}" for k, v in sorted(per_ba.items())))
a10, b10 = medie(PRIM, 10, 5.5); r4 = a10 / b10 if b10 > 0 else float("inf")
P(f"4. Primaria, x10, fascia larga: con {a10:.5f}, senza {b10:.5f}, rapporto {r4:.2f} ->", "AVVERATA" if r4 >= 1.3 else "NON AVVERATA")
P("\n### Senza previsione")
P("| ampiezza | b/a | Track | S | P | rapporto fascia stretta | rapporto fascia larga | massimo del profilo (z>=8) | celle accese fascia stretta con | senza |")
P("|---|---|---|---|---|---|---|---|---|---|")
for f in (30, 10):
    for ch in [(0.10, 1, "tutto", "aperto", 1), (0.10, 1, "tutto", "aperto", 8), (0.10, 10, "tutto", "aperto", 3), PRIM, (0.10, 10, "tutto", "stesso", 8), (0.10, 50, "tutto", "aperto", 8),
               (0.20, 10, "tutto", "aperto", 3), (0.20, 10, "tutto", "aperto", 8), (0.30, 10, "tutto", "aperto", 3), (0.30, 10, "tutto", "aperto", 8)]:
        x, y = medie(ch, f, 1.5); xl, yl = medie(ch, f, 5.5); pc = M[f][ch].mean(axis=0)
        zmax = float(Z[Z >= 8.][np.argmax(pc[Z >= 8.])]) if pc[Z >= 8.].max() > 0 else float("nan")
        fc = float((M[f][ch][:, fascia(za, 1.5)] > 0).mean()); fs = float((M0[ch][:, fascia(za, 1.5)] > 0).mean())
        rr = lambda u, v: "vuota" if u == 0 and v == 0 else ("solo con" if v == 0 else f"{u/v:.2f}")
        P(f"| x{f} | >{ch[0]:.2f} | {ch[1]} | {ch[3]} | {ch[4]} | {rr(x, y)} | {rr(xl, yl)} | {zmax:.2f} | {100*fc:.1f}% | {100*fs:.1f}% |")
sel = (Z > za - 9) & (Z < za + 9)
for f in (30, 10):
    P(f"\nProfilo x1000 alla primaria, x{f} (attesa {za:.1f}; copie {za-40*m_per_riga:.1f} e {za+40*m_per_riga:.1f}):")
    P("  z:     " + " ".join(f"{z:6.1f}" for z in Z[sel][::2]))
    P("  con:   " + " ".join(f"{1e3*v:6.2f}" for v in M[f][PRIM].mean(axis=0)[sel][::2]))
    P("  senza: " + " ".join(f"{1e3*v:6.2f}" for v in M0[PRIM].mean(axis=0)[sel][::2]))
(C3 / "TABELLE_C3.md").write_text("\n".join(out) + "\n")
