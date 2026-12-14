"""Passo 2w (b): l'operatore diretto bp.proietta alla prova, solo sul TERRENO (finestra piao del paragrafo 13).

Mai la piramide: rifiuta i tasselli cheope, chefren, micerino e srp e le finestre a meno di 250 m dal centro di Cheope.

modo 'punto':   un punto finto di valore 1 al centro della finestra, messo nel grezzo con proietta (file a parte, senza
                il dato vero), poi retroproiettato. Stampa il guadagno k (valore dell'immagine nel punto), dove cade il
                massimo, la larghezza a -3 dB in righe e colonne, i lobi. Poi lo stesso punto fatto oscillare
                (beta 0,5 rad, 2,3 Hz, sul terreno e' permesso): dove cadono le copie e quanto valgono, contro le
                funzioni di Bessel e contro 1 / |d f_az / dt| (righe per Hz).
modo 'regione': l'immagine vera della finestra, I_R, rimessa nel grezzo (proietta di I_R / k) e retroproiettata:
                guadagno complesso e correlazione fra l'immagine di ritorno e I_R. Dice quanto il grezzo finto di una
                regione somiglia al grezzo vero di quella regione.
Uso: passo2w_diretto.py punto|regione [processi]
"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
from scipy.special import jv
from bp import *
from slcgeo import *

VIETATI = ("cheope", "chefren", "micerino", "srp")
NOME, R0, C0, HR, HC, QUOTA = "pianoro_ovest", 71359, 5023, 600, 64, 28.44
CORR = "tcq"
assert NOME not in VIETATI


def punti(rr, cc):
    p = rc_to_ecef(np.asarray(rr, float).ravel(), np.asarray(cc, float).ravel(), UP, QUOTA)
    assert np.linalg.norm(ecef_to_enu(p)[:, :2], axis=1).min() > 250.0, "troppo vicino a Cheope"
    return p


def lav_pro(a):
    pts, val, ja, jb, celle = a
    return proietta(Tassello(NOME, "tile_1004"), pts, val, js=slice(ja, jb), celle=celle, corr=CORR)[0]


def lav_bp(a):
    pts, dati, W = a
    T = Tassello(NOME, "tile_1004", dati=dati)
    return retroproietta(T, pts, corr=CORR)[None] if W is None else retroproietta_pesi(T, pts, W, corr=CORR)


def diretto(pool, nproc, pts, val, celle, Nj):
    tagli = np.linspace(0, Nj, nproc * 4 + 1).astype(int)
    return np.concatenate(pool.map(lav_pro, [(pts, val, a, b, celle) for a, b in zip(tagli[:-1], tagli[1:])], chunksize=1))


def inverso(pool, nproc, pts, dati=None, W=None):
    ordine = np.argsort(ecef_to_rc(pts)[:, 1], kind="stable")
    pezzi = np.array_split(ordine, min(nproc * 2, max(1, len(pts) // 64)))
    ris = pool.map(lav_bp, [(pts[i], dati, W) for i in pezzi], chunksize=1)
    out = np.zeros((ris[0].shape[0], len(pts)), np.complex128)
    for i, r in zip(pezzi, ris):
        out[:, i] = r
    return out


def scrivi(percorso, forma, dY, c0, c1):
    z = np.lib.format.open_memmap(percorso, mode="w+", dtype=np.complex64, shape=forma)
    z[:, c0:c1] = dY; z.flush(); del z


def meta3(x, y):
    """Larghezza a -3 dB (meta' potenza) di |y| attorno al massimo, per interpolazione lineare."""
    a = np.abs(y) ** 2; i = int(a.argmax()); h = a[i] / 2
    l = i
    while l > 0 and a[l] > h: l -= 1
    r = i
    while r < len(a) - 1 and a[r] > h: r += 1
    xl = x[l] + (h - a[l]) / (a[l + 1] - a[l]) * (x[l + 1] - x[l]); xr = x[r - 1] + (h - a[r - 1]) / (a[r] - a[r - 1]) * (x[r] - x[r - 1])
    return xr - xl, x[i]


if __name__ == "__main__":
    modo = sys.argv[1]; nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 24
    T = Tassello(NOME, "tile_1004"); Nj = T.z.shape[0]; tm = float(T.t.mean()); forma = T.z.shape
    dB = lambda v: 20 * np.log10(np.maximum(np.abs(v), 1e-30))
    if modo == "punto":
        MR, MC = 400, 8
        rr, cc = np.meshgrid(np.arange(R0 - MR, R0 + MR + 1), np.arange(C0 - MC, C0 + MC + 1), indexing="ij")
        g = punti(rr, cc); p0 = punti([R0], [C0])
        celle = celle_necessarie(T, g, slice(None), 24, CORR)
        t0 = time.time()
        dY, c0, c1 = proietta(T, p0, [1.0], celle=celle, corr=CORR)
        e = (np.abs(dY) ** 2).sum(axis=1)
        print(f"== punto finto al centro della finestra piao (riga {R0}, colonna {C0}); celle {c0}..{c1}; proietta {time.time() - t0:.0f} s")
        print(f"   nel grezzo, per impulso: massimo di |dY| medio {np.abs(dY).max(axis=1).mean():.4f} (fra {np.abs(dY).max(axis=1).min():.4f} e {np.abs(dY).max(axis=1).max():.4f}), "
              f"energia media {e.mean():.4f} (fra {e.min():.4f} e {e.max():.4f})")
        f_ = f"{DERIVATI}/finto_punto_piao.npy"; scrivi(f_, forma, dY, c0, c1)
        beta, f0, psi = 0.5, 2.3, np.radians(40.0)
        W = np.stack([np.ones(Nj, complex), np.exp(1j * beta * np.sin(2 * np.pi * f0 * (T.t - tm) + psi))])
        fr = np.arange(-8, 8.001, 0.05); fc = np.arange(-5, 5.001, 0.05)
        with Pool(nproc) as pool:
            t0 = time.time()
            I = inverso(pool, nproc, g, f_, W).reshape(2, *rr.shape)
            cr = inverso(pool, nproc, punti(R0 + fr, C0 + 0 * fr), f_)[0]
            ck = inverso(pool, nproc, punti(R0 + 0 * fc, C0 + fc), f_)[0]
        print(f"   retroproiezione del solo punto su {rr.shape} pixel, ferma e oscillante: {time.time() - t0:.0f} s")
        I0, I1 = I
        k = I0[MR, MC]; im = np.unravel_index(np.abs(I0).argmax(), I0.shape)
        wr, xr = meta3(fr, cr); wc, xc = meta3(fc, ck)
        print(f"   guadagno k = {k.real:.4f} {k.imag:+.4f}i (modulo {abs(k):.4f}, fase {np.degrees(np.angle(k)):+.3f} gradi); massimo sulla griglia a riga {im[0] - MR:+d}, colonna {im[1] - MC:+d} dal punto")
        print(f"   taglio fine: massimo a riga {xr:+.2f}, colonna {xc:+.2f}; larghezza a -3 dB {wr:.2f} righe ({wr * SP[0]:.4f} m), {wc:.2f} colonne ({wc * SP[1]:.4f} m); passi della griglia {SP[0]:.5f} e {SP[1]:.5f} m")
        col = np.abs(I0[:, MC]) / abs(k); rg = np.arange(-MR, MR + 1)
        print("   lobi lungo le righe sulla colonna del punto (dB sul massimo): "
              + "; ".join(f"fra {a} e {b} righe {dB(col[(np.abs(rg) >= a) & (np.abs(rg) <= b)].max()):+.1f}" for a, b in ((2, 5), (6, 20), (21, 50), (51, 130), (131, 400))))
        tot = (np.abs(I0) ** 2).sum()
        print(f"   energia sulla griglia: entro +-2 righe e +-2 colonne {100 * (np.abs(I0[MR - 2:MR + 3, MC - 2:MC + 3]) ** 2).sum() / tot:.2f}%, oltre +-50 righe {100 * (np.abs(I0[np.abs(rg) > 50]) ** 2).sum() / tot:.3f}%;"
              f" somma dei valori sulla griglia / k = {(I0.sum() / k).real:.3f} {(I0.sum() / k).imag:+.3f}i")
        print("   lungo le colonne sulla riga del punto (dB): " + " ".join(f"{dB(x / abs(k)):+.1f}" for x in I0[MR]))
        # punto oscillante
        dfa = np.gradient(T.f_az, T.t)
        print(f"   -- punto oscillante: beta {beta} rad, {f0} Hz. d f_az / dt: inizio {dfa[100]:+.6f}, meta' {dfa[Nj // 2]:+.6f}, fine {dfa[-100]:+.6f} cicli per riga al secondo"
              f" -> righe per Hz {1 / abs(dfa[100]):.2f}, {1 / abs(dfa[Nj // 2]):.2f}, {1 / abs(dfa[-100]):.2f}; a {f0} Hz {f0 / abs(dfa[Nj // 2]):.1f} righe")
        print(f"      al centro: |I1| / |k| = {abs(I1[MR, MC]) / abs(k):.4f} (J0(beta) = {jv(0, beta):.4f})")
        for nome, m in (("sopra (righe +)", rg > 20), ("sotto (righe -)", rg < -20)):
            A = np.abs(I1) * m[:, None]; i = np.unravel_index(A.argmax(), A.shape)
            v = I1[i] / k
            print(f"      copia {nome}: riga {i[0] - MR:+d}, colonna {i[1] - MC:+d}, modulo/|k| {abs(v):.4f} (J1(beta) = {jv(1, beta):.4f}), fase {np.degrees(np.angle(v)):+.1f} gradi (psi {np.degrees(psi):.0f}, 180 - psi {180 - np.degrees(psi):.0f})")
            w_, _ = meta3(rg[max(0, i[0] - 12):i[0] + 13].astype(float), I1[max(0, i[0] - 12):i[0] + 13, i[1]])
            A2 = A.copy(); A2[max(0, i[0] - 30):i[0] + 31] = 0; i2 = np.unravel_index(A2.argmax(), A2.shape)
            print(f"         larghezza a -3 dB della copia {w_:.2f} righe; secondo massimo da quel lato: riga {i2[0] - MR:+d}, colonna {i2[1] - MC:+d}, modulo/|k| {abs(I1[i2]) / abs(k):.4f} (J2(beta) = {jv(2, beta):.4f})")
        json.dump(dict(k_re=float(k.real), k_im=float(k.imag), celle=[c0, c1], riga=R0, colonna=C0, quota=QUOTA, corr=CORR,
                       larghezza_righe=float(wr), larghezza_colonne=float(wc)), open(f"{DERIVATI}/finto_punto_piao.json", "w"), indent=1)
        np.savez(f"{DERIVATI}/finto_punto_piao_img.npz", I0=I0.astype(np.complex64), I1=I1.astype(np.complex64), taglio_righe=cr, taglio_colonne=ck)
    elif modo == "regione":
        k = json.load(open(f"{DERIVATI}/finto_punto_piao.json")); k = complex(k["k_re"], k["k_im"])
        rr, cc = np.meshgrid(np.arange(R0 - HR, R0 + HR), np.arange(C0 - HC, C0 + HC), indexing="ij")
        g = punti(rr, cc)
        celle = celle_necessarie(T, g, slice(None), 24, CORR)
        with Pool(nproc) as pool:
            t0 = time.time(); IR = inverso(pool, nproc, g)[0]
            print(f"== regione: finestra piao intera, {len(g)} punti, celle {celle}; immagine vera in {time.time() - t0:.0f} s, intensita' media {np.mean(np.abs(IR) ** 2):.4g}", flush=True)
            t0 = time.time(); dY = diretto(pool, nproc, g, IR / k, celle, Nj)
            print(f"   proietta: {time.time() - t0:.0f} s; energia del grezzo finto {float((np.abs(dY) ** 2).sum()):.4g}, del grezzo vero nelle stesse celle {float((np.abs(T.z[:, celle[0]:celle[1]]) ** 2).sum()):.4g}", flush=True)
            f_ = f"{DERIVATI}/finto_reg_piao.npy"; scrivi(f_, forma, dY, *celle)
            t0 = time.time(); IB = inverso(pool, nproc, g, f_)[0]
            print(f"   retroproiezione del grezzo finto: {time.time() - t0:.0f} s", flush=True)
        IR2, IB2 = IR.reshape(rr.shape), IB.reshape(rr.shape)
        for nome, sl in (("tutta la finestra", (slice(None), slice(None))), ("interno (100 righe e 12 colonne dal bordo)", (slice(100, -100), slice(12, -12))),
                         ("interno stretto (300 righe, 30 colonne)", (slice(300, -300), slice(30, -30)))):
            a, b = IR2[sl].ravel(), IB2[sl].ravel()
            gam = np.vdot(a, b) / np.vdot(a, a); rho = abs(np.vdot(a, b)) / np.sqrt(np.vdot(a, a).real * np.vdot(b, b).real)
            res = np.linalg.norm(b - gam * a) / np.linalg.norm(gam * a)
            print(f"   {nome}: guadagno {gam.real:.4f} {gam.imag:+.4f}i (modulo {abs(gam):.4f}, fase {np.degrees(np.angle(gam)):+.2f} gradi), correlazione {rho:.5f}, residuo {100 * res:.2f}%")
        np.savez(f"{DERIVATI}/finto_reg_piao_img.npz", IR=IR2.astype(np.complex64), IB=IB2.astype(np.complex64))
