"""Passo 3f, ESPLORATIVO: da quali pixel nasce la riga a 1,95 Hz di N2? Lettura in PASSO3_RISULTATI.md."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from bp import *
from passo2v_serie import UM
from cieco import finestra
import passo2zd_cheope as zd
from passo3e_fermo import F_FERMO

if __name__ == "__main__":
    mm = np.load(f"{DERIVATI}/maschere_cheope_ovest.npz"); reg = mm["reg"]
    p, x0, ok, meta = zd.griglia_ovest_larga(0.0); T = Tassello(zd.TILE, "tile_1004"); tm = float(T.t.mean())
    sel = reg > 0; pts = p[sel]; rk = reg[sel]; rr, cc = np.nonzero(sel)
    fm = json.load(open(zd.F_META)); gam = complex(fm["regioni"]["corpo"]["g_re"], fm["regioni"]["corpo"]["g_im"])
    with Pool(24) as pool:
        S, tb, _ = zd.serie(pool, 24, pts); SR, _, _ = zd.serie(pool, 24, pts, dati=zd.F_FINTO); SF, _, _ = zd.serie(pool, 24, pts, dati=F_FERMO)
    SR /= np.complex64(gam); SF /= np.complex64(gam); ts = tb - tm; nb = len(tb); w = finestra(nb)

    def contributi(Sk, Ik, f0, s):
        e = (w * np.exp(-2j * np.pi * s * f0 * ts)).astype(np.complex64)
        return np.conj(Ik) * (e @ Sk) / float((np.abs(Ik) ** 2).sum())           # un numero complesso per pixel; la somma e' V(f0)

    def rapporto(titolo, c, Ik, r, col):
        V = c.sum(); pr = np.real(c * np.conj(V)) / abs(V) ** 2                   # quota di ogni pixel, somma 1
        o = np.argsort(-pr); cum = np.cumsum(pr[o]); pot = np.abs(Ik) ** 2; pot /= pot.mean()
        n50 = int(np.searchsorted(cum, 0.5)) + 1; n100 = int(np.searchsorted(cum, 1.0)) + 1
        print(f"\n== {titolo}: |V| = {abs(V):.3e} ({2 * abs(V) * UM:.1f} um equivalenti), {len(c)} pixel")
        print(f"   quota dei 10 pixel piu' forti {cum[9]:.3f}, dei 100 {cum[99]:.3f}, dei 1000 {cum[999]:.3f}; pixel per arrivare a meta' riga {n50}, a tutta {n100}; somma delle quote positive {pr[pr > 0].sum():.2f}, negative {pr[pr < 0].sum():.2f}")
        print("   i 8 piu' forti (riga dal bordo interno della striscia, colonna, luminosita' / media, quota): " + "; ".join(f"({r[i]}, {col[i]}, {pot[i]:.1f}, {pr[i]:.4f})" for i in o[:8]))
        print(f"   correlazione fra quota e luminosita' dei pixel: {np.corrcoef(pr, pot)[0, 1]:.3f}; quota dei pixel sopra 5 volte la luminosita' media ({int((pot > 5).sum())} pixel): {pr[pot > 5].sum():.3f}")
        rb = np.minimum((r * 6) // (r.max() + 1), 5); cb = np.minimum(((col - col.min()) * 8) // (col.max() - col.min() + 1), 7)
        print("   mappa della quota, 6 fasce di riga (dall'interno verso l'esterno) per 8 di colonna:")
        for a in range(6):
            print("      " + " ".join(f"{pr[(rb == a) & (cb == b)].sum():+.3f}" for b in range(8)))

    for nome, ks in (("N2", (6,)), ("N4", (8,))):
        idx = np.flatnonzero(np.isin(rk, ks)); Sk = S[:, idx]; Ik = Sk.sum(axis=0); s = zd.LATO(nome)
        r = rr[idx].copy(); col = cc[idx]
        for c0 in np.unique(col):                                     # riga contata dal bordo interno della striscia, colonna per colonna
            m = col == c0; r[m] -= r[m].min()
        rapporto(f"{nome} vero a 1,953 Hz", contributi(Sk, Ik, 1.9532, s), Ik, r, col)
        rapporto(f"{nome} vero a 3,700 Hz (solo fondo, per confronto)", contributi(Sk, Ik, 3.7, s), Ik, r, col)
        phi = 70.0 / UM * np.sin(2 * np.pi * 3.3 * ts); dm = np.exp(1j * phi).astype(np.complex64) - 1
        S1 = Sk + dm[:, None] * SR[:, idx]; I1 = S1.sum(axis=0)
        c1 = contributi(S1, I1, 3.3, s) - contributi(Sk, Ik, 3.3, s)
        rapporto(f"{nome} vibrazione finta da 70 um a 3,3 Hz (sola aggiunta)", c1, I1, r, col)
        S2 = Sk + np.complex64(0.03) * SF[:, idx]; I2 = S2.sum(axis=0)
        rapporto(f"{nome} copia ferma, eps 0,03, a 1,9415 Hz (sola aggiunta)", contributi(S2, I2, 1.9415, s) - contributi(Sk, Ik, 1.9415, s), I2, r, col)
