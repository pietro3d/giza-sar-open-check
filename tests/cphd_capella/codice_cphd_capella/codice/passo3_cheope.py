"""Passo 3: Cheope, faccia OVEST, banda VERA. Si lancia solo dopo il secondo sigillo (SIGILLO2.md e SIGILLO2.json).

Per ogni regione di bordo: storia NON accecata v(t) (stesso stimatore dei paragrafi 22-23), finestra di Blackman,
spettro sul lato libero. Statistiche P (potenza media nella banda primaria 2,0615-2,5940 Hz diviso sigma^2) e
M (massimo diviso sigma), con sigma dai 579 punti delle bande di controllo, come nel 22b sul terreno.
La serie vera sta in memoria e non va su disco. Escono il registro e un riassunto json.

apri:     il conto vero. Controlla le impronte del protocollo, delle maschere e del secondo sigillo, e si ferma se
          questo file e' cambiato dopo il sigillo.
collaudo: lo stesso conto su numeri finti (rumore, piu' una vibrazione finta a 2,3 Hz su meta' delle regioni).
Uso: passo3_cheope.py apri|collaudo [processi]
"""
import sys, os, time, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from numpy.lib.stride_tricks import sliding_window_view
from bp import *
from passo2v_serie import CONTROLLO, UM
from passo2z_stretta import PRIMARIA
from cieco import finestra
import passo2zd_cheope as zd

REGIONI = zd.REGIONI
PG, KG = 2.121, 2.809            # pavimento gaussiano della banda primaria con Blackman (soglie_2zb.log, riga 6)
P99, K99 = 2.164, 2.850          # 99% delle finestre di controllo sulle strisce di Cheope (cheope_2zd.log)
SOGLIA_P, SOGLIA_M = max(PG, P99), max(KG, K99)
PRINCIPALE = "N tutte"
BASSA, ALTA = "N2", "N4"         # criterio 2
F_TAGLIO = 2.09                  # criterio 3
GEMELLE = ((3.1037, 3.6362), (3.3623, 3.8948), (4.4578, 4.9903), (4.1611, 4.6936), (4.7620, 5.2945), (7.0594, 7.5919), (6.7627, 7.2952), (7.3637, 7.8962))


def spettri(v, ts, f, s):
    """|V| sulla griglia f, lato s, di una storia v non accecata: Blackman diviso per la sua media."""
    return np.abs(np.exp(-2j * np.pi * s * np.outer(f, ts)) @ (finestra(len(ts)) * v))


def passo3(S, tb, tm, rk, esito=None):
    ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean()); df = 1.0 / (nb * dtb); passo = df / 4
    f = np.arange(int(np.ceil(1.70 / passo)), int(8.0 / passo) + 1) * passo
    in_b = lambda b: (f >= b[0] - 1e-9) & (f <= b[1] + 1e-9)
    ctrl = np.zeros(len(f), bool)
    for c in CONTROLLO:
        ctrl |= in_b(c)
    prim = in_b(PRIMARIA); nw = int(prim.sum()); prim3 = prim & (f >= F_TAGLIO - 1e-9)
    riga2 = np.abs(f - 2.0) <= 0.06 + 1e-9
    espl = in_b((1.7, 2.9)) & ~prim & ~riga2
    gem = []
    for g in GEMELLE:                                              # 71 punti dal punto di griglia piu' vicino all'inizio
        m = np.zeros(len(f), bool); i0 = int(np.argmin(np.abs(f - g[0]))); m[i0:i0 + nw] = True
        assert abs(f[i0] - g[0]) < passo / 2 and ctrl[m].all(); gem.append(m)
    assert nw == 71 and int(ctrl.sum()) == 579 and all(int(g.sum()) == 71 for g in gem), (nw, int(ctrl.sum()))
    print(f"== {nb} blocchi da {dtb * 1e3:.4f} ms, griglia {passo:.5f} Hz; banda primaria {f[prim][0]:.4f}-{f[prim][-1]:.4f} Hz ({nw} punti); controllo {int(ctrl.sum())} punti; "
          f"soglie del criterio 1: P > {SOGLIA_P}, M > {SOGLIA_M}; {UM:.2f} um per radiante")
    print("   regione   pixel  lato   sigma(um)    P       M    a Hz     P da 2,09   riga 2,000 (max/sigma)   esplorativa 1,7-2,9: P     M     eccesso (um)   gemelle: P min-max   meta' 1: P (90% ctrl)   meta' 2: P (90% ctrl)")
    R = {}
    for nome, ks in REGIONI:
        idx = np.flatnonzero(np.isin(rk, ks))
        if len(idx) == 0:
            continue
        Sk = S[:, idx]; Ik = Sk.sum(axis=0)
        v = (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())
        for s in (+1, -1):
            A = spettri(v, ts, f, s); s2 = float(np.mean(A[ctrl] ** 2)); sg = np.sqrt(s2)
            P = float(np.mean(A[prim] ** 2) / s2); M = float(A[prim].max() / sg); fM = float(f[prim][np.argmax(A[prim])])
            P3 = float(np.mean(A[prim3] ** 2) / s2); M3 = float(A[prim3].max() / sg)
            Pg = [float(np.mean(A[g] ** 2) / s2) for g in gem]
            ecc = lambda p: 2 * UM * sg * np.sqrt(max(p - 1.0, 0.0))          # ampiezza equivalente dell'eccesso, um
            Eg = [sg ** 2 * (p - 1.0) for p in Pg]
            met = []
            for a, b in ((0, nb // 2), (nb // 2, nb)):
                Ah = spettri(v[a:b], ts[a:b] - ts[a:b].mean(), f, s); h2 = float(np.mean(Ah[ctrl] ** 2))
                sc = np.concatenate([sliding_window_view(Ah[in_b(c)] ** 2, nw).mean(axis=1) for c in CONTROLLO]) / h2
                met.append((float(np.mean(Ah[prim] ** 2) / h2), float(np.percentile(sc, 90))))
            lib = s == zd.LATO(nome)
            R[(nome, s)] = dict(pixel=len(idx), libero=bool(lib), sigma_um=2 * sg * UM, P=P, M=M, fM=fM, P3=P3, M3=M3, riga2=float(A[riga2].max() / sg),
                                P_espl=float(np.mean(A[espl] ** 2) / s2), M_espl=float(A[espl].max() / sg), ecc_um=float(ecc(P)), E=sg ** 2 * (P - 1.0), Eg=Eg, Pg=Pg, meta=met)
            r = R[(nome, s)]
            print(f"   {nome:8s} {len(idx):6d}   {zd.SEGNO[s]}{'*' if lib else ' '}   {r['sigma_um']:7.1f}   {P:6.3f}  {M:5.2f}  {fM:.3f}     {P3:6.3f}        {r['riga2']:5.2f}                          "
                  f"{r['P_espl']:6.3f}  {r['M_espl']:5.2f}      {r['ecc_um']:6.1f}       {min(Pg):.3f}-{max(Pg):.3f}        {met[0][0]:6.3f} ({met[0][1]:.3f})        {met[1][0]:6.3f} ({met[1][1]:.3f})", flush=True)
    print("   (* = lato libero dichiarato)")
    p = R[(PRINCIPALE, zd.LATO(PRINCIPALE))]; lo = R[(BASSA, zd.LATO(BASSA))]; hi = R[(ALTA, zd.LATO(ALTA))]
    c1 = p["P"] > SOGLIA_P or p["M"] > SOGLIA_M
    dE = hi["E"] - lo["E"]; err = max(abs(a - b) for a, b in zip(hi["Eg"], lo["Eg"])); c2 = dE > err
    c3 = p["P3"] > SOGLIA_P or p["M3"] > SOGLIA_M
    c4 = all(m[0] > m[1] for m in p["meta"])
    print(f"\n== criteri del secondo sigillo, regione {PRINCIPALE}, lato libero")
    print(f"   1. P = {p['P']:.3f} (soglia {SOGLIA_P}), M = {p['M']:.2f} (soglia {SOGLIA_M}): {'SI' if c1 else 'NO'}")
    print(f"   2. eccesso {ALTA} meno {BASSA} = {dE:.3e} rad^2, errore dalle 8 gemelle {err:.3e}: {'SI' if c2 else 'NO'}")
    print(f"   3. da {F_TAGLIO} Hz in su: P = {p['P3']:.3f}, M = {p['M3']:.2f}: {'SI' if c3 else 'NO'}")
    print(f"   4. due meta': P = {p['meta'][0][0]:.3f} (soglia {p['meta'][0][1]:.3f}) e {p['meta'][1][0]:.3f} (soglia {p['meta'][1][1]:.3f}): {'SI' if c4 else 'NO'}")
    ver = "RILEVATO (candidato: conta solo se ricompare nel grezzo del 16/9, passo 4)" if (c1 and c2 and c3 and c4) else "LIMITE SUPERIORE (nessun moto rilevato secondo il sigillo)"
    print(f"== ESITO: {ver}")
    if esito:
        json.dump(dict(esito=ver, criteri=[bool(c1), bool(c2), bool(c3), bool(c4)], regioni={f"{n} {zd.SEGNO[s]}": r for (n, s), r in R.items()}), open(esito, "w"), indent=1)
    return ver


if __name__ == "__main__":
    modo = sys.argv[1]; nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    qui = os.path.dirname(os.path.abspath(__file__)); su = os.path.dirname(qui)
    sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
    assert sha(f"{su}/PROTOCOLLO.md").startswith("c3521b3417abf573"), "PROTOCOLLO.md e' cambiato"
    if modo == "collaudo":
        rng = np.random.default_rng(3); nb, npx = 2054, 400
        rk = np.repeat(np.arange(1, 9), npx); n = len(rk); tb = 0.016 * np.arange(nb) + 0.008; tm = 0.016 * nb / 2
        I = (rng.standard_normal(n) + 1j * rng.standard_normal(n)) / nb
        amp = np.where(rk >= 5, (rk - 4) * 40.0, 0.0) / UM                      # strisce N: 40, 80, 120, 160 um a 2,3 Hz
        fase = np.exp(1j * amp[None, :] * np.sin(2 * np.pi * 2.3 * (tb - tm))[:, None])
        S = (I[None, :] * fase + 0.004 * (rng.standard_normal((nb, n)) + 1j * rng.standard_normal((nb, n)))).astype(np.complex64)
        passo3(S, tb, tm, rk); sys.exit(0)
    assert modo == "apri"
    sig = json.load(open(f"{su}/SIGILLO2.json"))
    for nome, h in sig["files_sha256"].items():
        assert sha(f"{su}/{nome}") == h, f"{nome} e' cambiato dopo il secondo sigillo"
    assert "codice/passo3_cheope.py" in sig["files_sha256"] and "SIGILLO2.md" in sig["files_sha256"]
    mm = np.load(f"{DERIVATI}/maschere_cheope_ovest.npz"); reg, corpo = mm["reg"], mm["corpo"]
    assert hashlib.sha256(reg.tobytes() + corpo.tobytes()).hexdigest().startswith("d7078eaf7decca3e"), "maschere cambiate"
    print(f"== passo 3 apri: protocollo c3521b3417abf573, secondo sigillo {sig['sealed_utc']}, {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}", flush=True)
    p, x0, ok, meta = zd.griglia_ovest_larga(0.0)
    T = Tassello(zd.TILE, "tile_1004"); tm = float(T.t.mean())
    sel = reg > 0; pts = p[sel]; rk = reg[sel]
    with Pool(nproc) as pool:
        t0 = time.time(); S, tb, coda = zd.serie(pool, nproc, pts)
    print(f"serie vera di {len(pts)} pixel in {time.time() - t0:.0f} s, {S.shape[0]} blocchi", flush=True)
    passo3(S, tb, tm, rk, esito=f"{su}/PASSO3_ESITO.json")
