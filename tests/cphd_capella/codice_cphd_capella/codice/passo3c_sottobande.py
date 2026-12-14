"""Passo 3c, ESPLORATIVO (dopo il passo 3, non decide niente): il picco a 1,95 Hz e' una vibrazione o un riflettore fermo?
Lettura fissata prima in PASSO3_RISULTATI.md.

Ogni impulso del tassello viene diviso in due meta' dello spettro in distanza (A = meta' bassa, B = meta' alta).
Con ognuna si rifa' la serie a blocchi delle strisce di bordo e la storia v(t). Una riga data da un riflettore fermo
a fianco ha frequenza proporzionale alla frequenza radio (fra A e B cambia di B/(2 fc)); una vibrazione no.

prepara: scrive su D: i tasselli a sottobanda del dato vero e del bersaglio finto (4 file da 538 MB).
misura:  serie in memoria, esce solo il registro.
"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from bp import *
from passo2v_serie import CONTROLLO, UM
from cieco import finestra
import passo2zd_cheope as zd

VERO = f"{DERIVATI}/tile_1004_cheope.npy"
SB = lambda base, x: base.replace(".npy", f"_sb{x}.npy")
REG = (("N tutte", (5, 6, 7, 8)), ("N2", (6,)), ("N3", (7,)), ("N4", (8,)), ("N1", (5,)), ("S1", (1,)))


def dividi(src):
    z = np.load(src, mmap_mode="r"); nj, nr = z.shape
    m = np.arange(nr) - nr // 2; ph = 0.5 * m * (NS - 1) / NS
    rampa = np.exp(2j * np.pi * (ph - np.rint(ph))).astype(np.complex64)
    fr = np.fft.fftfreq(nr); ma = {"A": (fr < 0), "B": (fr >= 0)}
    out = {x: np.lib.format.open_memmap(SB(src, x), mode="w+", dtype=np.complex64, shape=(nj, nr)) for x in "AB"}
    pot = np.zeros(nr)
    for a in range(0, nj, 4000):
        F = np.fft.fft(np.asarray(z[a:a + 4000]) * rampa[None], axis=1); pot += (np.abs(F) ** 2).sum(axis=0)
        for x in "AB":
            out[x][a:a + 4000] = (np.fft.ifft(F * ma[x][None], axis=1) * np.conj(rampa)[None]).astype(np.complex64)
    for x in "AB":
        out[x].flush()
    p = np.fft.fftshift(pot); p /= p.mean(); q = p.reshape(16, -1).mean(axis=1)
    print(f"{os.path.basename(src)}: spettro medio in distanza, 16 fette da {NS * SCSS / 16 / 1e6:.1f} MHz (media 1): " + " ".join(f"{v:.2f}" for v in q), flush=True)


if __name__ == "__main__":
    modo = sys.argv[1]; nproc = 24
    if modo == "prepara":
        print(f"banda {NS * SCSS / 1e6:.1f} MHz, centro {FC_EFF / 1e9:.4f} GHz: i centri di A e B stanno a -/+ {NS * SCSS / 4 / 1e6:.1f} MHz, rapporto atteso delle frequenze B/A = {(FC_EFF + NS * SCSS / 4) / (FC_EFF - NS * SCSS / 4):.5f}")
        for src in (VERO, zd.F_FINTO):
            t0 = time.time(); dividi(src); print(f"   fatto in {time.time() - t0:.0f} s", flush=True)
        sys.exit(0)
    mm = np.load(f"{DERIVATI}/maschere_cheope_ovest.npz"); reg = mm["reg"]
    p, x0, ok, meta = zd.griglia_ovest_larga(0.0); T = Tassello(zd.TILE, "tile_1004"); tm = float(T.t.mean())
    sel = reg > 0; pts = p[sel]; rk = reg[sel]
    fm = json.load(open(zd.F_META)); gam = complex(fm["regioni"]["corpo"]["g_re"], fm["regioni"]["corpo"]["g_im"])
    S, SR = {}, {}
    with Pool(nproc) as pool:
        t0 = time.time()
        for x, dv, df_ in (("T", None, zd.F_FINTO), ("A", SB(VERO, "A"), SB(zd.F_FINTO, "A")), ("B", SB(VERO, "B"), SB(zd.F_FINTO, "B"))):
            S[x], tb, _ = zd.serie(pool, nproc, pts, dati=dv); SR[x], _, _ = zd.serie(pool, nproc, pts, dati=df_); SR[x] /= np.complex64(gam)
    ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean()); df = 1 / (nb * dtb); passo = df / 8
    print(f"6 serie in {time.time() - t0:.0f} s; griglia {passo:.5f} Hz, passo naturale {df:.5f} Hz")
    f = np.arange(int(1.70 / passo), int(8.0 / passo) + 1) * passo
    ctrl = np.zeros(len(f), bool)
    for c in CONTROLLO:
        ctrl |= (f >= c[0]) & (f <= c[1])
    w = finestra(nb); vic = (f >= 1.90) & (f <= 2.10)
    spet = lambda v, s: np.exp(-2j * np.pi * s * np.outer(f, ts)) @ (w * v)

    def storia(x, idx, phi=None):
        Sk = S[x][:, idx]; Ik = Sk.sum(axis=0)
        if phi is None:
            return (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())
        SRk = SR[x][:, idx]; dm = np.exp(1j * phi).astype(np.complex64) - 1
        I1 = Ik + dm @ SRk; wg = np.conj(I1)
        return (Sk @ wg + dm * (SRk @ wg)).astype(np.complex128) / float((np.abs(I1) ** 2).sum())

    def riga(nome, V, lo, hi, fstar=None):
        """Picchi di T, A, B fra lo e hi, e il confronto fra A e B."""
        z = (f >= lo) & (f <= hi); sg = {x: float(np.sqrt(np.mean(np.abs(V[x][ctrl]) ** 2))) for x in "TAB"}
        ip = {x: np.flatnonzero(z)[np.argmax(np.abs(V[x][z]))] for x in "TAB"}
        Q = np.real(V["A"] * np.conj(V["B"])) / (sg["A"] * sg["B"]); i = ip["T"] if fstar is None else int(np.argmin(np.abs(f - fstar)))
        coer = abs(np.vdot(V["B"][ctrl], V["A"][ctrl])) / np.sqrt(np.vdot(V["A"][ctrl], V["A"][ctrl]).real * np.vdot(V["B"][ctrl], V["B"][ctrl]).real)
        dfase = np.degrees(np.angle(V["A"][i] * np.conj(V["B"][i])))
        print(f"   {nome:22s} " + "  ".join(f"{x}: {f[ip[x]]:.4f} Hz {abs(V[x][ip[x]]) / sg[x]:5.2f} s ({2 * sg[x] * UM:5.1f} um)" for x in "TAB")
              + f" | spostamento B-A {f[ip['B']] - f[ip['A']]:+.4f} Hz | al picco di T ({f[i]:.4f}): A {abs(V['A'][i]) / sg['A']:.2f} s, B {abs(V['B'][i]) / sg['B']:.2f} s, fase A-B {dfase:+6.1f} gradi, Q {Q[i]:+.2f}"
              + f" | Q nel controllo: 99% {np.percentile(Q[ctrl], 99):.2f}, massimo {Q[ctrl].max():.2f}; coerenza A-B del fondo {coer:.3f}", flush=True)

    print("\n-- collaudo: bersaglio finto da 100 um a 3,3 Hz su tutto il corpo (deve uscire come vibrazione: stessa frequenza, stessa fase)")
    phi = 100.0 / UM * np.sin(2 * np.pi * 3.3 * ts)
    for nome, ks in REG:
        idx = np.flatnonzero(np.isin(rk, ks)); s = zd.LATO(nome)
        riga(nome + " " + zd.SEGNO[s], {x: spet(storia(x, idx, phi), s) for x in "TAB"}, 3.2, 3.4)
    print("\n-- dato vero, lato libero, picco fra 1,90 e 2,10 Hz")
    for nome, ks in REG:
        idx = np.flatnonzero(np.isin(rk, ks)); s = zd.LATO(nome)
        riga(nome + " " + zd.SEGNO[s], {x: spet(storia(x, idx), s) for x in "TAB"}, 1.90, 2.10)
    print("\n-- dato vero, lato libero, alla frequenza del picco di «N tutte» (1,940 Hz)")
    for nome, ks in REG:
        idx = np.flatnonzero(np.isin(rk, ks)); s = zd.LATO(nome)
        riga(nome + " " + zd.SEGNO[s], {x: spet(storia(x, idx), s) for x in "TAB"}, 1.90, 2.10, fstar=1.940)

    print("\n-- spettro largo 0,3-31 Hz, tutta la banda, lato libero: picchi sopra 3,3 volte il fondo locale (efficace di |V| entro 1 Hz, esclusi 0,1 Hz intorno)")
    fl = np.arange(int(0.3 / (df / 4)), int(31.0 / (df / 4)) + 1) * (df / 4)
    for nome, ks in (("N tutte", (5, 6, 7, 8)), ("S1", (1,))):
        idx = np.flatnonzero(np.isin(rk, ks)); s = zd.LATO(nome)
        A = np.abs(np.exp(-2j * np.pi * s * np.outer(fl, ts)) @ (w * storia("T", idx))); A2 = A ** 2
        c = np.concatenate([[0], np.cumsum(A2)]); n1 = int(1.0 / (df / 4)); n0 = int(0.1 / (df / 4)); loc = np.empty(len(fl))
        for i in range(len(fl)):
            a, b = max(0, i - n1), min(len(fl), i + n1 + 1); a0, b0 = max(0, i - n0), min(len(fl), i + n0 + 1)
            loc[i] = np.sqrt(((c[b] - c[a]) - (c[b0] - c[a0])) / ((b - a) - (b0 - a0)))
        r = A / loc; pk = [i for i in range(1, len(fl) - 1) if r[i] > 3.3 and A[i] >= A[i - 1] and A[i] >= A[i + 1]]
        fasce = [(0.3, 1.5), (1.5, 3.1), (3.1, 8), (8, 16), (16, 31)]
        print(f"   {nome} {zd.SEGNO[s]}: fondo locale (um equivalenti, 2 x efficace x um/rad) per fascia: " + "; ".join(f"{a}-{b} Hz {2 * UM * np.sqrt(np.mean(A2[(fl >= a) & (fl < b)])):.1f}" for a, b in fasce))
        print(f"      picchi: " + ("; ".join(f"{fl[i]:.3f} Hz {r[i]:.2f}" for i in pk) if pk else "nessuno") + f"   (punti di griglia {len(fl)}, massimo {r.max():.2f})", flush=True)
