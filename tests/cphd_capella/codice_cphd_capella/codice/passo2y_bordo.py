"""Passo 2y: striscia di bordo. Solo sul TERRENO (finestra piao, paragrafo 15 di PASSO2_CATENA.md, punto 1).

Mai la piramide: finestra, tassello e guardia sono quelli di passo2w_diretto.py e passo2x_regione.py.
Non legge campioni del grezzo: usa le serie a blocchi gia' su disco (passo2x_regione.py prepara) e, del tassello, solo
i tempi e la frequenza Doppler (per lo spostamento della copia in righe).

In moto tutta la finestra (A+B+C, 1.200 righe); il terreno fuori finestra e' fermo. 100 um, psi 40 gradi, alle 6
frequenze di passo2x. Pesi uniformi su: le prime 90 righe, le ultime 90, tutte e due insieme. Il bersaglio e' messo
sui blocchi e portato a quello impulso per impulso con vera = sinc * a - (a - d) / sinc (paragrafo 15).
Stampa risposta / (beta/2) sui due lati, fondo |V0| efficace con gli stessi pesi, rumore in micron (1 sigma, un passo).
Uso: passo2y_bordo.py [larghezza della striscia in righe, default 90]
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bp import *
from slcgeo import *
from passo2w_diretto import NOME, HR, VIETATI
from passo2x_regione import FASCE, FREQ, AMP, PSI, F_SERIE, griglia
from passo2v_serie import BANDA, CONTROLLO, UM, storia, trasf

assert NOME not in VIETATI

if __name__ == "__main__":
    LS = int(sys.argv[1]) if len(sys.argv) > 1 else 90
    T = Tassello(NOME, "tile_1004"); tm = float(T.t.mean())
    _, riga = griglia(); NR = 2 * HR
    beta = AMP / UM; c64 = lambda x: np.asarray(x, np.complex64)
    t0 = time.time()
    S = np.load(F_SERIE("vera")); SR = np.load(F_SERIE("A"))
    for x in "BC":
        SR += np.load(F_SERIE(x))
    tb = np.load(f"{DERIVATI}/serie_piao_tb.npy"); ts = tb - tm
    I = S.sum(axis=0); IR = SR.sum(axis=0)
    print(f"== bordo: serie caricate in {time.time() - t0:.0f} s; {S.shape[0]} blocchi, {S.shape[1]} punti; in moto A+B+C ({NR} righe), "
          f"{AMP:g} um (beta {beta:.5f} rad), psi {np.degrees(PSI):.0f} gradi; strisce di {LS} righe", flush=True)
    df = 1.0 / (len(tb) * (tb[1] - tb[0]))
    kk = np.arange(1, int(8.0 / df) + 1); f = np.concatenate([-kk[::-1] * df, kk * df])
    lontano = np.all(np.abs(np.abs(f)[:, None] - np.array([2.0, 4.0, 6.0, 8.0])[None]) > 0.06, axis=1)
    sel = lambda a, b: lontano & (np.abs(f) >= a) & (np.abs(f) <= b)
    banda_di = lambda f0: BANDA if f0 < 3.0 else [c for c in CONTROLLO if c[0] <= f0 <= c[1]][0]
    dfa = float(np.abs(np.gradient(T.f_az, T.t)).mean())
    PESI = (("prime", riga < LS), ("ultime", riga >= NR - LS), ("prime+ultime", (riga < LS) | (riga >= NR - LS)))
    for et, mk in PESI:
        gw = mk.astype(np.float32); N = float((gw * np.abs(I) ** 2).sum())
        v0 = storia(S, I, gw); V0 = trasf(v0, tb, tm, f)
        rms = lambda b: float(np.sqrt(np.mean(np.abs(V0[sel(*b)]) ** 2)))
        a = complex((gw * np.conj(I) * IR).sum()) / N
        print(f"\n-- pesi uniformi sulle {et} {LS} righe ({int(gw.sum())} punti): a = {a.real:.4f}{a.imag:+.4f}i; intensita' media sotto i pesi {N / gw.sum():.4g} "
              f"(finestra {np.mean(np.abs(I) ** 2):.4g}); fondo |V0| efficace: banda {rms(BANDA):.3e} (per radice di N {rms(BANDA) * np.sqrt(gw.sum()):.3f}); controllo "
              + "; ".join(f"{c[0]}-{c[1]} {rms(c):.3e}" for c in CONTROLLO), flush=True)
        print("   f0    righe   |d+|   fase   |d-|   fase    sinc    vera+   vera-  rumore vero um   100 um / fondo")
        for f0 in FREQ:
            m = np.exp(1j * beta * np.sin(2 * np.pi * f0 * ts + PSI))
            I1 = I + c64(m - 1) @ SR
            w = c64(gw * np.conj(I1)); N1 = float((gw * np.abs(I1) ** 2).sum())
            v1 = (S @ w + (m - 1) * (SR @ w)) / N1
            d = trasf(v1, tb, tm, [f0, -f0]) - trasf(v0, tb, tm, [f0, -f0])
            dp, dm = d[0] / (0.5 * beta * np.exp(1j * PSI)), d[1] / (-0.5 * beta * np.exp(-1j * PSI))
            sc = float(np.sinc(f0 * (tb[1] - tb[0])))
            tp_, tn_ = sc * a - (a - dp) / sc, sc * a - (a - dm) / sc
            risv = max(abs(tp_), abs(tn_)); fo = rms(banda_di(f0))
            print(f"   {f0:3.1f}  {f0 / dfa:6.1f}  {abs(dp):6.4f} {np.degrees(np.angle(dp)):+6.1f}  {abs(dm):6.4f} {np.degrees(np.angle(dm)):+6.1f}   {sc:6.4f}  {abs(tp_):6.4f}  {abs(tn_):6.4f}"
                  f"  {2 * fo * UM / max(risv, 1e-9):8.1f}        {0.5 * beta * risv / fo:6.3f}", flush=True)
    print("\ncolonne come in passo2x misura: |d| = risposta sui blocchi divisa per beta/2, fase rispetto all'atteso; vera = sinc * a - (a - d) / sinc;"
          "\nrumore vero = 2 * fondo efficace della banda di f0 * lambda/4pi / risposta vera migliore dei due lati.")
