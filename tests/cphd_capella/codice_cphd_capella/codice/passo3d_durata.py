"""Passo 3d, ESPLORATIVO: il picco a 1,95 Hz dura tutta la ripresa o e' un pacchetto breve? Lettura in PASSO3_RISULTATI.md."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from bp import *
from passo2v_serie import CONTROLLO, UM
from cieco import finestra
import passo2zd_cheope as zd

if __name__ == "__main__":
    mm = np.load(f"{DERIVATI}/maschere_cheope_ovest.npz"); reg = mm["reg"]
    p, x0, ok, meta = zd.griglia_ovest_larga(0.0); T = Tassello(zd.TILE, "tile_1004"); tm = float(T.t.mean())
    sel = reg > 0; pts = p[sel]; rk = reg[sel]
    fm = json.load(open(zd.F_META)); gam = complex(fm["regioni"]["corpo"]["g_re"], fm["regioni"]["corpo"]["g_im"])
    with Pool(24) as pool:
        S, tb, _ = zd.serie(pool, 24, pts); SR, _, _ = zd.serie(pool, 24, pts, dati=zd.F_FINTO)
    SR /= np.complex64(gam); ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean()); df = 1 / (nb * dtb); passo = df / 16
    fc = np.concatenate([np.arange(c[0], c[1], df / 2) for c in CONTROLLO]); w = finestra(nb)

    def storia(idx, phi=None):
        Sk = S[:, idx]; Ik = Sk.sum(axis=0)
        if phi is None:
            return (Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum())
        SRk = SR[:, idx]; dm = np.exp(1j * phi).astype(np.complex64) - 1; I1 = Ik + dm @ SRk; wg = np.conj(I1)
        return (Sk @ wg + dm * (SRk @ wg)).astype(np.complex128) / float((np.abs(I1) ** 2).sum())

    def esamina(nome, v, s, lo, hi):
        f = np.arange(lo, hi, passo); A = np.abs(np.exp(-2j * np.pi * s * np.outer(f, ts)) @ (w * v))
        sg = np.sqrt(np.mean(np.abs(np.exp(-2j * np.pi * s * np.outer(fc, ts)) @ (w * v)) ** 2))
        i = int(np.argmax(A)); a = i
        while a > 0 and A[a] > A[i] / 2: a -= 1
        b = i
        while b < len(f) - 1 and A[b] > A[i] / 2: b += 1
        q = []
        for k in range(4):
            sl = slice(k * nb // 4, (k + 1) * nb // 4); t4 = ts[sl]
            z = np.mean(v[sl] * np.exp(-2j * np.pi * s * f[i] * t4))
            n = np.sqrt(np.mean(np.abs(np.exp(-2j * np.pi * s * np.outer(fc, t4)) @ v[sl] / len(t4)) ** 2)); q.append((abs(z) / n, np.degrees(np.angle(z)), abs(z) ** 2))
        e = np.array([x[2] for x in q]); e /= e.sum()
        print(f"   {nome:26s} picco {f[i]:.4f} Hz, {A[i] / sg:5.2f} sigma, larghezza a meta' altezza {f[b] - f[a]:.3f} Hz | 4 quarti: |a|/rumore " + " ".join(f"{x[0]:5.2f}" for x in q)
              + " | fase " + " ".join(f"{x[1]:+7.1f}" for x in q) + " | quota di energia " + " ".join(f"{x:.2f}" for x in e), flush=True)

    print(f"griglia {passo:.5f} Hz; riga continua con Blackman: larghezza a meta' altezza attesa circa {1.64 * df:.3f} Hz")
    for nome, ks in (("N2", (6,)), ("N tutte", (5, 6, 7, 8)), ("N4", (8,)), ("N3", (7,)), ("S1", (1,))):
        idx = np.flatnonzero(np.isin(rk, ks)); s = zd.LATO(nome)
        esamina(nome + " vero, 1,90-2,02", storia(idx), s, 1.90, 2.02)
        for amp in (100.0, 70.0):
            for psi in (0.0, 2.0):
                esamina(nome + f" finto {amp:.0f} um 3,3 Hz", storia(idx, amp / UM * np.sin(2 * np.pi * 3.3 * ts + psi)), s, 3.24, 3.36)
