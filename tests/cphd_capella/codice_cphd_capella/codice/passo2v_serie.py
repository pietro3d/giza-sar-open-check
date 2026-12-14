"""Passo 2v (b): lo stimatore del paragrafo 12 di PASSO2_CATENA.md, provato su una finestra di TERRENO.

Mai la piramide: lo script rifiuta i tasselli cheope, chefren, micerino e srp. Sul terreno la banda 2,0-2,6 Hz e'
permessa dal protocollo (bersagli finti a 2,0, 2,3 e 2,6 Hz).

1. Serie a blocchi (16 impulsi) di ogni punto della finestra, sul piano orizzontale alla quota data.
2. Fondo: |V(f)| in banda e nelle bande di controllo, per tre scelte di pesi (uniformi, pixel sopra 3 volte la media,
   pesi uguali all'intensita').
3. Bersaglio finto: moto comune di tutta la finestra, beta*sin(2 pi f0 (t - tm) + psi), messo nel grezzo impulso per
   impulso (ogni impulso moltiplicato per exp(i*theta)). Risposta misurata contro (beta/2)(1 - r), sia con i pesi
   ricalcolati sull'immagine col bersaglio (come succede nel dato vero se i pesi vengono dall'immagine), sia con i pesi
   fissati prima (come una regione data dalla geometria).
Uso: passo2v_serie.py tassello riga0 colonna0 mezze_righe mezze_colonne quota etichetta [processi] [f0] [ampiezza_um] [psi_gradi]
"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from bp import *
from slcgeo import *

VIETATI = ("cheope", "chefren", "micerino", "srp")
BANDA = (2.0, 2.6); CONTROLLO = ((3.1, 3.9), (4.1, 5.9), (6.1, 7.9))
UM = LAM_EFF / (4 * np.pi) * 1e6                 # micron per radiante di fase (andata e ritorno)
MODI = ("uniformi", "sopra 3x", "intensita'")


def lavoro(a):
    nome, pts, pesi = a
    return retroproietta_serie(Tassello(nome, "tile_1004"), pts, nb=16, corr="tcq", pesi=pesi)


def serie(nome, p, nproc, pesi=None):
    ordine = np.argsort(ecef_to_rc(p)[:, 1], kind="stable")       # pezzi contigui in distanza
    pezzi = np.array_split(ordine, nproc * 2)
    with Pool(nproc) as pool:
        ris = pool.map(lavoro, [(nome, p[i], pesi) for i in pezzi], chunksize=1)
    S = np.zeros((ris[0][0].shape[0], len(p)), np.complex64)
    for i, r in zip(pezzi, ris):
        S[:, i] = r[0]
    return S, ris[0][1]


def pesi_g(I, modo):
    P = np.abs(I) ** 2; m = P.mean()
    return {"uniformi": np.ones_like(P), "sopra 3x": (P > 3 * m).astype(P.dtype), "intensita'": P / m}[modo]


def storia(S, I, g):
    """v_b = somma g conj(I) s_b / somma g |I|^2."""
    return (S @ (g * np.conj(I)).astype(np.complex64)) / float((g * np.abs(I) ** 2).sum())


def trasf(v, tb, tm, f):
    return np.exp(-2j * np.pi * np.outer(np.atleast_1d(f), tb - tm)) @ v


def spostata(S, tb, tm, f):
    """W_f(p): l'immagine retroproiettata con pesi exp(-2 pi i f t)."""
    return np.exp(-2j * np.pi * f * (tb - tm)).astype(np.complex64) @ S


if __name__ == "__main__":
    nome = sys.argv[1]; R0, C0, HR, HC = (int(x) for x in sys.argv[2:6]); quota = float(sys.argv[6]); et = sys.argv[7]
    nproc = int(sys.argv[8]) if len(sys.argv) > 8 else 24
    f0 = float(sys.argv[9]) if len(sys.argv) > 9 else 2.3
    amp = float(sys.argv[10]) if len(sys.argv) > 10 else 100.0
    psi = np.radians(float(sys.argv[11])) if len(sys.argv) > 11 else np.radians(40.0)
    assert nome not in VIETATI, "questo script lavora solo sul terreno"
    T = Tassello(nome, "tile_1004"); tm = float(T.t.mean())
    rr, cc = np.meshgrid(np.arange(R0 - HR, R0 + HR), np.arange(C0 - HC, C0 + HC), indexing="ij")
    p = rc_to_ecef(rr.ravel(), cc.ravel(), UP, quota)
    d = np.linalg.norm(ecef_to_enu(p)[:, :2], axis=1).min()
    assert d > 250.0, f"finestra a {d:.0f} m dal centro di Cheope: troppo vicina"
    print(f"== {et}: tassello {nome}, righe {R0 - HR}..{R0 + HR - 1}, colonne {C0 - HC}..{C0 + HC - 1}, quota {quota:+.2f} m, {len(p)} punti, "
          f"distanza minima dal centro di Cheope {d:.0f} m", flush=True)
    t0 = time.time()
    S, tb = serie(nome, p, nproc)
    I = S.sum(axis=0)
    print(f"serie: {S.shape[0]} blocchi, {time.time() - t0:.0f} s; intensita' media {np.mean(np.abs(I) ** 2):.4g}", flush=True)
    df = 1.0 / (len(tb) * (tb[1] - tb[0]))
    k = np.arange(1, int(8.0 / df) + 1); f = np.concatenate([-k[::-1] * df, k * df])
    lontano = np.all(np.abs(np.abs(f)[:, None] - np.array([2.0, 4.0, 6.0, 8.0])[None]) > 0.06, axis=1)
    sel = lambda a, b: lontano & (np.abs(f) >= a) & (np.abs(f) <= b)
    base = {}
    print(f"\n-- fondo (passo in frequenza {df:.5f} Hz; valore efficace di |V|; in micron: 2*|V|*lambda/4pi, cioe' l'ampiezza che darebbe quel |V| su un lato con contrasto pieno)")
    for modo in MODI:
        g = pesi_g(I, modo)
        v = storia(S, I, g); V = trasf(v, tb, tm, f)
        A = float((g * np.abs(I) ** 2).sum())
        neff = A ** 2 / float((g ** 2 * np.abs(I) ** 4).sum())
        r = {}
        for ff in (f0, -f0, 4.7, -4.7):
            W = spostata(S, tb, tm, ff)
            r[ff] = float((g * np.abs(W) ** 2).sum()) / A
            if ff == 4.7:
                prev = np.sqrt(float((g ** 2 * np.abs(I) ** 2 * np.abs(W) ** 2).sum())) / A
        base[modo] = dict(V0=trasf(v, tb, tm, [f0, -f0]), r=r)
        rms = lambda m: np.sqrt(np.mean(np.abs(V[m]) ** 2))
        print(f"   pesi {modo:11s}: pixel con peso {int((g > 0).sum()):6d}, celle efficaci {neff:8.0f}, somma dei v_b {abs(v.sum()):.6f}")
        print(f"      |V| efficace: banda 2,0-2,6 {rms(sel(*BANDA)):.3e} ({2 * rms(sel(*BANDA)) * UM:6.2f} um); controllo "
              + "; ".join(f"{a}-{b} {rms(sel(a, b)):.3e} ({2 * rms(sel(a, b)) * UM:6.2f} um)" for a, b in CONTROLLO)
              + f"; previsto da granuli indipendenti a 4,7 Hz {prev:.3e}")
        print(f"      r a +{f0}: {r[f0]:.4f}, a -{f0}: {r[-f0]:.4f}, a +4,7: {r[4.7]:.4f}, a -4,7: {r[-4.7]:.4f};  massimo di |V| fra 0,3 e 8 Hz: "
              f"{np.abs(V[np.abs(f) > 0.3]).max():.3e} a {f[np.abs(f) > 0.3][np.abs(V[np.abs(f) > 0.3]).argmax()]:+.3f} Hz;  |V| a 0,03 0,06 0,09 0,15 0,30 Hz: "
              + " ".join(f"{abs(x):.3f}" for x in trasf(v, tb, tm, [0.03043, 0.06086, 0.09128, 0.15, 0.30])))
    np.savez(f"{DERIVATI}/stima_{et}.npz", f=f, tb=tb, **{("V_" + m.replace(" ", "_").replace("'", "")): trasf(storia(S, I, pesi_g(I, m)), tb, tm, f) for m in MODI})
    del S
    beta = amp / UM
    print(f"\n-- bersaglio finto nel grezzo: moto comune di tutta la finestra, {amp:g} um lungo la linea di vista (beta {beta:.5f} rad), {f0} Hz, fase {np.degrees(psi):.0f} gradi", flush=True)
    t0 = time.time()
    S1, tb = serie(nome, p, nproc, pesi=np.exp(1j * beta * np.sin(2 * np.pi * f0 * (T.t - tm) + psi)))
    I1 = S1.sum(axis=0)
    print(f"serie con bersaglio: {time.time() - t0:.0f} s", flush=True)
    for modo in MODI:
        g = pesi_g(I1, modo)
        V1 = trasf(storia(S1, I1, g), tb, tm, [f0, -f0])
        b = base[modo]; rp, rm = b["r"][f0], b["r"][-f0]
        attp = 0.5 * beta * np.exp(1j * psi) * (1 - rp); attm = -0.5 * beta * np.exp(-1j * psi) * (1 - rm)
        dp, dm = V1[0] - b["V0"][0], V1[1] - b["V0"][1]
        due = V1[0] / (1 - rp) - np.conj(V1[1]) / (1 - rm)
        print(f"   pesi {modo:11s}: a +f0 misurato {abs(dp):.3e} contro atteso {abs(attp):.3e} (rapporto {abs(dp) / abs(attp):.3f}, fase {np.degrees(np.angle(dp / attp)):+.1f} gradi); "
              f"a -f0 {abs(dm):.3e} contro {abs(attm):.3e} (rapporto {abs(dm) / abs(attm):.3f}, fase {np.degrees(np.angle(dm / attm)):+.1f})")
        g0 = pesi_g(I, modo)                      # pesi fissati sull'immagine senza bersaglio: come una regione data dalla geometria
        Vf = trasf(storia(S1, I1, g0), tb, tm, [f0, -f0]); ep, em = Vf[0] - b["V0"][0], Vf[1] - b["V0"][1]
        print(f"      con i pesi fissati prima dell'iniezione: a +f0 rapporto {abs(ep) / abs(attp):.3f}, fase {np.degrees(np.angle(ep / attp)):+.1f} gradi; a -f0 rapporto {abs(em) / abs(attm):.3f}, fase {np.degrees(np.angle(em / attm)):+.1f}")
        print(f"      senza togliere il fondo: |V'| a +f0 {abs(V1[0]):.3e}, a -f0 {abs(V1[1]):.3e}; stima a due lati {abs(due) * UM:7.1f} um, fase {np.degrees(np.angle(due)):+.0f} gradi (vero: {amp:g} um, {np.degrees(psi):+.0f})")
    # la stessa iniezione fatta sui blocchi invece che sugli impulsi, per sapere quanto vale la scorciatoia
    del S1
