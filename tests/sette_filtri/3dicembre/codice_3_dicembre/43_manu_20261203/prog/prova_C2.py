"""Addendum C, analisi DOPO l'apertura (esplorativa, non preregistrata): stesso criterio di A2-bis (rapporto delle medie nella
fascia attesa, quota del massimo) a tutte le regolazioni, copie dei fianchi, e distribuzione di b/a. Non scrive nel 42."""
import sys, os, json
from pathlib import Path
import numpy as np
D42 = Path("/home/pietro/giza_sar_per_codex/42_sette_filtri_20261201")
sys.path[:0] = [str(D42), str(D42 / "replica")]
os.chdir(D42)
import prova, filtri
from prova import Z, K, carica
QUI = Path("/home/pietro/giza_sar_per_codex/43_manu_20261203")
PRF, W = 105899.339, 1990
out = []
def P(*a):
    out.append(" ".join(str(x) for x in a)); print(out[-1], flush=True)
q0, kz = carica(("piana", "intera", "reale", "nominale"), "lineare")
cicli_per_m = (filtri.modo(kz, Z, W) / W / Z[None, :]).mean()
m_per_riga = (1 / PRF) / cicli_per_m
P(f"metri di profondità per riga di azimut: {m_per_riga:.5f}; 40 righe = {40*m_per_riga:.2f} m")
S0, B0 = filtri.linea(q0, kz, Z, W); M0 = filtri.mappe(S0, B0, K, W)
casi, grezzi = {}, {}
for fattore, righe in ((30, 330), (10, 330), (30, 927)):
    q = np.load(D42 / "tracking" / f"K{K}_intera_piana_riflettore{fattore}_r{righe}.npz")["q"]
    s, b = filtri.linea(q, kz, Z, W); casi[fattore, righe] = filtri.mappe(s, b, K, W); grezzi[fattore, righe] = (s, b)
def fascia(zc, semi=1.5):
    return np.abs(Z - zc) <= semi
def rap(a, b):
    return float("inf") if b == 0 and a > 0 else (float("nan") if b == 0 else a / b)
P("\n### 1. Criterio di A2-bis (rapporto delle medie nella fascia attesa ±1,5 m; quota del massimo per z≥8) a W=1990, settore tutto")
P("| caso | b/a | Track | S | P | attesa | massimo | rapporto fascia attesa | rapporto copia +40 righe | rapporto copia -40 righe | rapporto fascia larga ±5,5 m | media senza (attesa) |")
P("|---|---|---|---|---|---|---|---|---|---|---|---|")
ris = {}
for (fattore, righe), M in casi.items():
    za = righe * m_per_riga; zp = (righe + 40) * m_per_riga; zm = (righe - 40) * m_per_riga
    for ba in (0.10, 0.20, 0.30):
        for t in (1, 10, 50):
            for sp in (("aperto", 1), ("aperto", 3), ("aperto", 8), ("stesso", 3), ("stesso", 8)):
                ch = (ba, t, "tutto", sp[0], sp[1])
                pc, ps = M[ch].mean(axis=0), M0[ch].mean(axis=0)
                zmax = float(Z[Z >= 8.][np.argmax(pc[Z >= 8.])]) if pc[Z >= 8.].max() > 0 else float("nan")
                r = dict(za=za, zmax=zmax, attesa=rap(pc[fascia(za)].mean(), ps[fascia(za)].mean()),
                         piu=rap(pc[fascia(zp)].mean(), ps[fascia(zp)].mean()), meno=rap(pc[fascia(zm)].mean(), ps[fascia(zm)].mean()),
                         larga=rap(pc[fascia(za, 5.5)].mean(), ps[fascia(za, 5.5)].mean()), senza=float(ps[fascia(za)].mean()), con=float(pc[fascia(za)].mean()))
                ris[f"x{fattore}_r{righe}|{ch}"] = r
                P(f"| x{fattore} r{righe} | >{ba:.2f} | {t} | {sp[0]} | {sp[1]} | {za:.1f} | {zmax:.2f} | {r['attesa']:.2f} | {r['piu']:.2f} | {r['meno']:.2f} | {r['larga']:.2f} | {r['senza']:.5f} |")
P("\n### 2. Conteggio sulle 270 combinazioni (b/a, Track, settore, S, P) a W=1990: rapporto fascia attesa >= soglia di A2-bis (2,0 per x30; 1,3 per x10)")
for (fattore, righe), M in casi.items():
    za = righe * m_per_riga; soglia = 2.0 if fattore == 30 else 1.3
    n_si = n_no = n_vuote = n_solo_con = 0; n_max = 0
    per_ba = {}
    for ch in M:
        pc, ps = M[ch].mean(axis=0), M0[ch].mean(axis=0)
        a, b = pc[fascia(za)].mean(), ps[fascia(za)].mean()
        if a == 0 and b == 0: n_vuote += 1; esito = "vuota"
        elif b == 0: n_solo_con += 1; esito = "si"
        elif a / b >= soglia: n_si += 1; esito = "si"
        else: n_no += 1; esito = "no"
        per_ba.setdefault(ch[0], {"si": 0, "no": 0, "vuota": 0})[esito] += 1
        if pc[Z >= 8.].max() > 0 and abs(Z[Z >= 8.][np.argmax(pc[Z >= 8.])] - za) <= 2: n_max += 1
    P(f"x{fattore} r{righe}: rapporto >= {soglia}: {n_si + n_solo_con} (di cui {n_solo_con} con fascia vuota senza fila); sotto soglia: {n_no}; fascia vuota con e senza: {n_vuote}; massimo entro ±2 m: {n_max}. Per b/a: " + "; ".join(f">{k:.2f}: {v}" for k, v in per_ba.items()))
P("\n### 3. b/a delle finestre nella fascia attesa ±1,5 m (tutte le 61 posizioni, tutte le partenze, punteggio > 0)")
P("| caso | finestre con punteggio>0 | mediana b/a | quota con b/a>0,10 | >0,20 | >0,30 | mediana del punteggio |")
P("|---|---|---|---|---|---|---|")
def stat(s, b, za, nome):
    f = fascia(za); ss, bb = s[:, f, :], b[:, f, :]; pos = ss > 0
    P(f"| {nome} | {100*pos.mean():.1f}% | {np.median(bb[pos]):.3f} | {100*(bb[pos] > .10).mean():.1f}% | {100*(bb[pos] > .20).mean():.1f}% | {100*(bb[pos] > .30).mean():.1f}% | {np.median(ss[pos]):.4f} |")
for (fattore, righe), (s, b) in grezzi.items():
    za = righe * m_per_riga
    stat(S0, B0, za, f"senza fila, fascia {za:.1f} m"); stat(s, b, za, f"x{fattore} r{righe}, fascia {za:.1f} m")
P("\n### 4. Profili medi x1000 alla regolazione primaria (b/a>0,10, Track 10, P=8, aperto, tutto)")
ch = (0.10, 10, "tutto", "aperto", 8)
for (fattore, righe), M in casi.items():
    za = righe * m_per_riga; sel = (Z > za - 9) & (Z < za + 9)
    P(f"x{fattore} r{righe} (attesa {za:.1f}; copie {za-40*m_per_riga:.1f} e {za+40*m_per_riga:.1f}):")
    P("  z:     " + " ".join(f"{z:6.1f}" for z in Z[sel][::2]))
    P("  con:   " + " ".join(f"{1e3*v:6.2f}" for v in M[ch].mean(axis=0)[sel][::2]))
    P("  senza: " + " ".join(f"{1e3*v:6.2f}" for v in M0[ch].mean(axis=0)[sel][::2]))
(QUI / "TABELLE_C2_esplorativa.md").write_text("\n".join(out) + "\n"); json.dump(ris, open(QUI / "C2.json", "w"), indent=1)
