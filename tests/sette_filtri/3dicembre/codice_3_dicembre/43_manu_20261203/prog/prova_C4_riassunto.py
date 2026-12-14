"""Riassunto descrittivo (a posteriori) sulle file a 330, 927 (tracking del 1/12) e 627 righe (C3, 3/12): stesse misure per tutte.
Non scrive nel 42 né in C3."""
import sys, os
from pathlib import Path
import numpy as np
D42 = Path("/home/pietro/giza_sar_per_codex/42_sette_filtri_20261201")
sys.path[:0] = [str(D42), str(D42 / "replica")]
os.chdir(D42)
import prova, filtri
from prova import Z, K, carica
QUI = Path("/home/pietro/giza_sar_per_codex/43_manu_20261203")
PRF, W = 105899.339, 1990
PRIM = (0.10, 10, "tutto", "aperto", 8)
out = []
def P(*a):
    out.append(" ".join(str(x) for x in a)); print(out[-1], flush=True)
q0, kz = carica(("piana", "intera", "reale", "nominale"), "lineare")
m_per_riga = (1 / PRF) / (filtri.modo(kz, Z, W) / W / Z[None, :]).mean()
S0, B0 = filtri.linea(q0, kz, Z, W); M0 = filtri.mappe(S0, B0, K, W)
FILE = {(30, 330): D42, (10, 330): D42, (30, 927): D42, (30, 627): QUI / "C3", (10, 627): QUI / "C3"}
M, G = {}, {}
for (f, r), d in FILE.items():
    q = np.load(d / "tracking" / f"K{K}_intera_piana_riflettore{f}_r{r}.npz")["q"]
    s, b = filtri.linea(q, kz, Z, W); M[f, r] = filtri.mappe(s, b, K, W); G[f, r] = (s, b)
def fascia(zc, semi): return np.abs(Z - zc) <= semi
ps = M0[PRIM].mean(axis=0); centri = np.arange(13.5, 144.51, .5)
nulle = np.array([ps[fascia(c, 5.5)].mean() for c in centri])
P(f"Profilo SENZA fila alla primaria, medie di fascia larga ±5,5 m a tutte le quote (centri 13,5-144,5): mediana {np.median(nulle):.5f}, 95° percentile {np.percentile(nulle,95):.5f}, massimo {nulle.max():.5f} (a {centri[nulle.argmax()]:.1f} m)")
P("\n### A. Regolazione primaria (b/a>0,10, Track 10, P=8, S aperto, settore tutto)")
P("| fila | quota attesa | massimo del profilo | fascia stretta con / senza / rapporto | fascia larga con / senza / rapporto | larga con fila diviso massimo senza fila a ogni quota | diviso mediana | celle accese stretta con / senza |")
P("|---|---|---|---|---|---|---|---|")
for (f, r) in M:
    za = r * m_per_riga; pc = M[f, r][PRIM].mean(axis=0)
    a, b = pc[fascia(za, 1.5)].mean(), ps[fascia(za, 1.5)].mean(); al, bl = pc[fascia(za, 5.5)].mean(), ps[fascia(za, 5.5)].mean()
    zmax = Z[Z >= 8.][np.argmax(pc[Z >= 8.])]
    fc = (M[f, r][PRIM][:, fascia(za, 1.5)] > 0).mean(); fs = (M0[PRIM][:, fascia(za, 1.5)] > 0).mean()
    P(f"| x{f} a {r} righe | {za:.1f} | {zmax:.2f} | {a:.5f} / {b:.5f} / {a/b:.2f} | {al:.5f} / {bl:.5f} / {al/bl:.2f} | {al/nulle.max():.2f} | {al/np.median(nulle):.2f} | {100*fc:.1f}% / {100*fs:.1f}% |")
P("\n### B. Per soglia di b/a, sulle 45 combinazioni di Track, settore, S e P: [rapporto sopra soglia / sotto soglia / fascia vuota senza fila e non vuota con / vuota con e senza]. Soglia 2,0 per x30 e 1,3 per x10")
for semi, nome in ((1.5, "fascia stretta ±1,5 m (criterio di A2-bis)"), (5.5, "fascia larga ±5,5 m")):
    P(f"\n{nome}")
    P("| fila | " + " | ".join(f"b/a>{x:.2f}" for x in filtri.BA) + " | totale |"); P("|---|" + "---|" * (len(filtri.BA) + 1))
    for (f, r) in M:
        za = r * m_per_riga; soglia = 2.0 if f == 30 else 1.3; celle = []; tot = np.zeros(4, int)
        for ba in filtri.BA:
            c = np.zeros(4, int)
            for ch in M0:
                if ch[0] != ba: continue
                x = M[f, r][ch].mean(axis=0)[fascia(za, semi)].mean(); y = M0[ch].mean(axis=0)[fascia(za, semi)].mean()
                c[3 if (x == 0 and y == 0) else 2 if y == 0 else 0 if x / y >= soglia else 1] += 1
            celle.append("/".join(map(str, c))); tot += c
        P(f"| x{f} a {r} righe | " + " | ".join(celle) + f" | {'/'.join(map(str, tot))} |")
P("\n### C. Quanto resta acceso SENZA fila (celle accese per z>=8, linea piana), per soglia di b/a")
P("| regolazione | " + " | ".join(f"b/a>{x:.2f}" for x in filtri.BA) + " |"); P("|---|" + "---|" * len(filtri.BA))
for t, s, p in ((1, "aperto", 1), (10, "aperto", 3), (10, "aperto", 8), (50, "aperto", 8)):
    P(f"| Track {t}, S {s}, P={p} | " + " | ".join(f"{100*(M0[ba, t, 'tutto', s, p][:, Z >= 8.] > 0).mean():.1f}%" for ba in filtri.BA) + " |")
P("\n### D. b/a delle finestre nella fascia attesa ±1,5 m (61 posizioni, tutte le partenze, punteggio > 0)")
P("| caso | finestre con punteggio>0 | mediana b/a | di queste con b/a>0,10 | >0,20 | >0,30 | finestre che passano b/a>0,10 sul totale | >0,30 sul totale |")
P("|---|---|---|---|---|---|---|---|")
def stat(s, b, za, nome):
    f = fascia(za, 1.5); ss, bb = s[:, f, :], b[:, f, :]; pos = ss > 0
    P(f"| {nome} | {100*pos.mean():.1f}% | {np.median(bb[pos]):.3f} | {100*(bb[pos] > .10).mean():.1f}% | {100*(bb[pos] > .20).mean():.1f}% | {100*(bb[pos] > .30).mean():.1f}% | {100*(pos & (bb > .10)).mean():.1f}% | {100*(pos & (bb > .30)).mean():.2f}% |")
for (f, r), (s, b) in G.items():
    za = r * m_per_riga
    stat(S0, B0, za, f"senza fila, a {za:.1f} m"); stat(s, b, za, f"x{f} a {r} righe, a {za:.1f} m")
(QUI / "TABELLE_C4_riassunto.md").write_text("\n".join(out) + "\n")
