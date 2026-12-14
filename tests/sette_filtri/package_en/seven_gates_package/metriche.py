"""Periodicità dei profili medi e bootstrap a blocchi."""

import numpy as np
from scipy import fft, ndimage

PASSO_Z = .5
N_FFT = 4096
REPLICHE = 3000
SEED = 20261127
BLOCCHI = (12, 22)
STIMATORI = ("acf_primo", "spettro", "acf_C")


def ricampiona(n, lunghezza):
    """Pesi del bootstrap circolare, identici per tutti i W della serie."""
    rng = np.random.default_rng(SEED)
    partenze = rng.integers(0, n, (REPLICHE, (n + lunghezza - 1) // lunghezza))
    indici = (partenze[:, :, None] + np.arange(lunghezza)) % n
    indici = indici.reshape(REPLICHE, -1)[:, :n]
    return np.stack([np.bincount(riga, minlength=n) for riga in indici]) / n


def autocorrelazione(profili, max_lag):
    """Pearson per ciascun lag, ricentrando separatamente i 2 tratti."""
    n = profili.shape[-1]
    # Un ricentraggio comune riduce la cancellazione nelle somme di quadrati.
    p = profili - profili.mean(axis=1, keepdims=True)
    sp = fft.rfft(p, n=fft.next_fast_len(2*n - 1), axis=1, workers=2)
    incrocio = fft.irfft(abs(sp)**2, axis=1, workers=2)[:, :max_lag+1]
    somma = np.pad(np.cumsum(p, axis=1), ((0, 0), (1, 0)))
    energia = np.pad(np.cumsum(p*p, axis=1), ((0, 0), (1, 0)))
    lag = np.arange(max_lag+1)
    m = n - lag
    sx, sy = somma[:, m], somma[:, -1:] - somma[:, lag]
    xx, yy = energia[:, m], energia[:, -1:] - energia[:, lag]
    denom = np.sqrt(np.maximum(xx - sx*sx/m, 0) * np.maximum(yy - sy*sy/m, 0))
    return np.clip(np.divide(incrocio - sx*sy/m, denom,
                            out=np.full_like(incrocio, np.nan), where=denom > 0), -1, 1)


def misura(profili, dettagli=False):
    """Elabora un lotto di profili, ciascuno media su un campione di posizioni."""
    p = np.atleast_2d(profili)
    valido = np.ptp(p, axis=1) > 0
    d = p - ndimage.uniform_filter1d(p, 31, axis=1, mode="nearest")
    acf = autocorrelazione(d, 61)
    candidati = (acf[:, 1:61] > acf[:, :60]) & (acf[:, 1:61] >= acf[:, 2:62])
    primo = candidati.argmax(axis=1) + 1
    storico = np.nan_to_num(acf[:, 8:60], nan=-np.inf).argmax(axis=1) + 8

    hann = np.hanning(p.shape[1])
    spettro = abs(fft.rfft((d - d.mean(axis=1, keepdims=True)) * hann,
                         n=N_FFT, axis=1, workers=2))**2
    f = fft.rfftfreq(N_FFT, PASSO_Z)
    banda = np.flatnonzero((f >= 1/30) & (f <= 1/4))
    apice = banda[spettro[:, banda].argmax(axis=1)]
    periodi = {
        "acf_primo": np.where(valido & candidati.any(axis=1), primo * PASSO_Z, np.nan),
        "spettro": np.where(valido & (spettro.max(axis=1) > 0), 1/f[apice], np.nan),
        "acf_C": np.where(valido & np.isfinite(acf[:, 8:60]).any(axis=1),
                          storico * PASSO_Z, np.nan),
    }
    if not dettagli:
        return periodi

    periodi = {nome: numero(val[0]) for nome, val in periodi.items()}
    lag_sp = int(np.rint(1/(f[apice[0]]*PASSO_Z)))
    totale = spettro[0, 1:].sum()
    return {
        "periodi_m": periodi,
        "r_acf_primo": numero(acf[0, primo[0]]) if periodi["acf_primo"] is not None else None,
        "r_acf_C": numero(acf[0, storico[0]]) if periodi["acf_C"] is not None else None,
        "r_acf_al_picco_spettrale": numero(acf[0, lag_sp]) if periodi["spettro"] is not None else None,
        "picco_spettrale_frazione_potenza_non_dc": (
            float(spettro[0, apice[0]]/totale) if totale > 0 else None
        ),
        "profilo_medio": p[0].tolist(),
        "profilo_detrend": d[0].tolist(),
        "acf": elenca(acf[0, :61]),
        "potenza_spettrale_4_30_m": spettro[0, banda].tolist(),
    }


def numero(valore):
    return float(valore) if np.isfinite(valore) else None


def elenca(valori):
    return [numero(valore) for valore in valori]


def intervallo(valori):
    validi = valori[np.isfinite(valori)]
    return {"ic95": np.percentile(validi, [2.5, 97.5]).tolist() if len(validi) else None,
            "repliche_valide": len(validi)}


def bootstrap(mappa, pesi):
    profili = pesi @ mappa
    lotti = [misura(profili[i:i+256]) for i in range(0, len(profili), 256)]
    return {nome: np.concatenate([lotto[nome] for lotto in lotti]) for nome in STIMATORI}
