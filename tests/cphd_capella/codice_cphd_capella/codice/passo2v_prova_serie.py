"""Passo 2v (a): prova delle due funzioni nuove di bp.py (retroproietta_pesi, retroproietta_serie) sul TERRENO.

Tassello 'cim_ovest' (necropoli ovest), 1.500 punti sul piano del pavimento attorno al centro. Nessun punto della piramide.
Controlli: 1. pesi uniformi = retroproietta; 2. somma dei blocchi = immagine a piena apertura; 3. immagine spostata a
3,3 Hz dai pesi complessi contro la stessa cosa ricavata dalla serie a blocchi (differenza attesa: il fattore sinc del
blocco, 0,9955 per 16 ms a 3,3 Hz, e la coda scartata).
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *

T = Tassello("cim_ovest")
rng = np.random.default_rng(20261110)
c = np.array(T.meta["tiles_enu"]["cim_ovest"])
enu = c[None] + np.column_stack([rng.uniform(-25, 25, 1500), rng.uniform(-25, 25, 1500), np.zeros(1500)])
p = enu_to_ecef(enu)
t0 = time.time(); a = retroproietta(T, p, corr="tcq"); t1 = time.time()
f = 3.3
W = np.vstack([np.ones(len(T.t)), np.exp(-2j * np.pi * f * (T.t - T.t.mean()))])
b = retroproietta_pesi(T, p, W, corr="tcq"); t2 = time.time()
s, tb, coda = retroproietta_serie(T, p, nb=16, corr="tcq"); t3 = time.time()
print(f"tempi: retroproietta {t1 - t0:.0f} s, pesi {t2 - t1:.0f} s, serie {t3 - t2:.0f} s; impulsi {len(T.t)}, blocchi {len(tb)}, coda scartata {coda}")
rel = lambda x, y: np.linalg.norm(x - y) / np.linalg.norm(y)
print(f"1. pesi uniformi contro retroproietta: scarto relativo {rel(b[0], a):.2e}")
print(f"2. somma dei blocchi contro retroproietta: scarto relativo {rel(s.sum(axis=0), a):.2e} (coda di {coda} impulsi su {len(T.t)})")
ws = (np.exp(-2j * np.pi * f * (tb - T.t.mean()))[:, None] * s).sum(axis=0)
g = np.vdot(b[1], ws) / np.vdot(b[1], b[1])
print(f"3. immagine spostata a {f} Hz: serie contro pesi, guadagno {abs(g):.4f} (atteso sinc {np.sinc(f * 0.016):.4f}), fase {np.degrees(np.angle(g)):+.2f} gradi, residuo relativo {rel(ws / g, b[1]):.2e}")
print(f"   potenza media: immagine {np.mean(abs(a) ** 2):.4g}, immagine spostata {np.mean(abs(b[1]) ** 2):.4g}, rapporto {10 * np.log10(np.mean(abs(b[1]) ** 2) / np.mean(abs(a) ** 2)):+.2f} dB")
print(f"   correlazione fra immagine e immagine spostata (normalizzata): {abs(np.vdot(a, b[1])) / np.sqrt(np.vdot(a, a).real * np.vdot(b[1], b[1]).real):.4f} (attesa per 1.500 granuli indipendenti: circa {1 / np.sqrt(1500):.3f})")
