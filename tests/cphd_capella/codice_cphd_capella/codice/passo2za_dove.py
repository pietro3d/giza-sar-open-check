"""Passo 2za, controllo: DOVE il cieco cambia qualcosa fuori banda (previsione B3 sbagliata su M e P).
Solo TERRENO (finestra piao), serie gia' su disco; previsione in log/cieco_2za_dove_previsione.txt, scritta prima.

Uso: prlimit --as=21474836480 python -I passo2za_dove.py
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *
from slcgeo import *
from passo2w_diretto import NOME, HR, HC, VIETATI
from passo2x_regione import F_SERIE, griglia
from passo2v_serie import CONTROLLO
from cieco import finestra, celle_tolte, acceca, trasf_cieca, CELLE

assert NOME not in VIETATI
LS, NSTR = 90, 13
FASCE = ((3.10, 3.20), (3.20, 3.90), (4.1, 5.9), (6.1, 7.9))

if __name__ == "__main__":
    T = Tassello(NOME, "tile_1004"); tm = float(T.t.mean())
    _, riga = griglia(); NR, NC = 2 * HR, 2 * HC
    assert np.array_equal(riga, np.repeat(np.arange(NR), NC))
    t0 = time.time()
    tb = np.load(f"{DERIVATI}/serie_piao_tb.npy"); ts = tb - tm; nb = len(tb); dtb = float(np.diff(tb).mean())
    df = 1.0 / (nb * dtb); passo = df / 4; w = finestra(nb)
    n = np.arange(int(np.ceil((3.1 - 1e-9) / passo)), int(8.0 / passo) + 1); fc = n * passo
    ctrl = np.zeros(len(fc), bool)
    for c in CONTROLLO:
        ctrl |= (fc >= c[0] - 1e-9) & (fc <= c[1] + 1e-9)
    classe = np.where(n % 4 == 0, 0, np.where(n % 4 == 2, 2, 1))             # 0 cella intera, 1 quarto, 2 mezza
    fasce = [(fc >= a - 1e-9) & ((fc < b - 1e-9) if i == 0 else (fc <= b + 1e-9)) for i, (a, b) in enumerate(FASCE)]
    E = {s: np.exp(-2j * np.pi * s * np.outer(fc, ts)) for s in (+1, -1)}

    def scarti(v):
        vb = w * v; vc = acceca(v, dtb); out = []
        for s in (+1, -1):
            Vb = E[s] @ vb; Vc = trasf_cieca(vc, ts, s * fc)
            out.append(np.abs(Vc - Vb) / np.sqrt(np.mean(np.abs(Vb[ctrl]) ** 2)))
        return out

    def tabella(D, titolo):
        D = np.array(D); print(f"\n-- {titolo}: {len(D)} coppie. |V cieco - V Blackman| / sigma")
        print("   fascia Hz      punti   efficace tutti   celle intere   quarti      mezze      mezze/quarti   massimo   (a Hz)")
        for (a, b), m in zip(FASCE, fasce):
            r = lambda q: float(np.sqrt(np.mean(D[:, m & q] ** 2)))
            x = D[:, m]; j = np.unravel_index(x.argmax(), x.shape)
            print(f"   {a:.2f}-{b:.2f}     {int(m.sum()):4d}     {r(classe >= 0):.5f}        {r(classe == 0):.1e}      {r(classe == 1):.5f}    {r(classe == 2):.5f}     {r(classe == 2) / r(classe == 1):.3f}        {x.max():.4f}   {fc[m][j[1]]:.3f}")

    g = np.random.default_rng(20261110); D = []
    for _ in range(200):
        D += scarti(g.standard_normal(nb) + 1j * g.standard_normal(nb))
    tabella(D, "rumore bianco finto, 200 storie per 2 lati")
    print(f"   conto a mano: 0,123/d di sigma sulla griglia intera, d in celle dal bordo (cella 98,5); griglia a quarti di cella, passo {passo:.6f} Hz", flush=True)

    S = np.load(F_SERIE("vera")); D = []
    for k in range(NSTR):
        Sk = np.ascontiguousarray(S[:, k * LS * NC:(k * LS + LS) * NC]); Ik = Sk.sum(axis=0)
        D += scarti((Sk @ np.conj(Ik)).astype(np.complex128) / float((np.abs(Ik) ** 2).sum()))
    tabella(D, "terreno piao, 13 strisce per 2 lati")
    print(f"\nfatto in {time.time() - t0:.0f} s")
