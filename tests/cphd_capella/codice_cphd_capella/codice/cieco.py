"""Il cieco (paragrafo 22 di PASSO2_CATENA.md): toglie la banda vera dalle serie a blocchi.

Finestra di Blackman divisa per la sua media, poi le celle della trasformata con 1,6 <= |f| <= 3,0 Hz azzerate.
Per la ripresa del 9/11 (2.054 blocchi da 16 ms) sono le celle 53..98 dei due segni.
Sulle serie cieche non si valuta niente dentro (1,5 ; 3,1) Hz: `trasf_cieca` si ferma.

Qui non c'e' niente che legga dati: solo la finestra, il filtro e la guardia sulle frequenze.
"""
import numpy as np

TOLTA = (1.6, 3.0)            # Hz, celle azzerate
MARGINE = (1.5, 3.1)          # Hz, dentro non si valuta niente
CELLE = (53, 98)              # celle azzerate con 2.054 blocchi da 16 ms (controllo)


def finestra(nb):
    w = np.blackman(nb)
    return w / w.mean()


def celle_tolte(nb, dtb):
    """Maschera delle celle azzerate e indice intero di ogni cella."""
    k = np.rint(np.fft.fftfreq(nb, dtb) * nb * dtb).astype(int)
    f = np.abs(k) / (nb * dtb)
    return (f >= TOLTA[0]) & (f <= TOLTA[1]), k


def acceca(X, dtb, pezzo=4096):
    """X: (nb, ...) lungo l'asse 0, blocchi equispaziati di dtb secondi. Restituisce Z W X, stesso tipo di X."""
    X = np.asarray(X); nb = X.shape[0]
    assert np.iscomplexobj(X), "serie complesse"
    via, k = celle_tolte(nb, dtb)
    if nb == 2054 and abs(dtb - 0.016) < 1e-6:
        assert (int(np.abs(k[via]).min()), int(np.abs(k[via]).max())) == CELLE, "celle tolte diverse da 53..98"
    w = finestra(nb)[:, None]
    Y = X.reshape(nb, -1); out = np.empty_like(Y)
    for j in range(0, Y.shape[1], pezzo):
        F = np.fft.fft(w * Y[:, j:j + pezzo], axis=0)             # in doppia precisione
        F[via] = 0
        out[:, j:j + pezzo] = np.fft.ifft(F, axis=0)
    return out.reshape(X.shape)


def ammessa(f):
    f = np.abs(np.atleast_1d(f))
    return bool(np.all((f <= MARGINE[0] + 1e-9) | (f >= MARGINE[1] - 1e-9)))


def trasf_cieca(v, ts, f):
    """Trasformata semplice di una serie GIA' accecata, alle frequenze f (col segno). Si ferma fra 1,5 e 3,1 Hz."""
    assert ammessa(f), "serie cieca: niente fra 1,5 e 3,1 Hz"
    return np.exp(-2j * np.pi * np.outer(np.atleast_1d(f), ts)) @ v


def matrice_cieca(ts, f):
    """Matrice della trasformata semplice alle frequenze f (col segno), per serie GIA' accecate: V = matrice @ v.
    Stessa guardia di `trasf_cieca`: si ferma fra 1,5 e 3,1 Hz."""
    assert ammessa(f), "serie cieca: niente fra 1,5 e 3,1 Hz"
    return np.exp(-2j * np.pi * np.outer(np.atleast_1d(f), ts))
