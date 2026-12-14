"""COPIA di 45_banco_2hz_20261204/prog/traccia_gap.py per la prova del 6/12/2026 (banco K=1700). Cambi rispetto al 45:
(1) la variabile d'ambiente SAR_LARGHEZZA (default 1772,85 Hz come il 45) fissa la larghezza della maschera; con un valore diverso il nome del file
prende il suffisso _L<larghezza>; (2) bordi() è riscritta qui con la stessa formula di 42/traccia.py ma senza l'assert su 1772/1773 bin.
Il resto è identico. Testo originale del 45:
Stesso tracking di 44_linea_manu_20261203/prog/traccia_linea.py con 1 solo cambio: la coppia è (look i, look i+GAP)
invece di (look i, look i+1). I look sono gli stessi (K+1 = 3.361, maschere rettangolari da 1.772,85 Hz, 1 look per Hz),
il passo fra una coppia e la successiva resta 1 Hz. Con GAP = 2 due coppie consecutive si sovrappongono al 50%
(proposta di Seyfzadeh, commento del 3/12/2026 22:54 UTC). Con GAP = 1 deve ridare il tracking del 3/12 (controllo del codice).
Non scrive niente nelle cartelle 42, 43 e 44: le usa come libreria.
Uso: traccia_gap.py LAVORO K GAP N_PROCESSI [PRIMA_COPPIA ULTIMA_COPPIA]
"""
from concurrent.futures import ProcessPoolExecutor
import json, multiprocessing, os, resource, sys, time
from pathlib import Path
sys.path.insert(0, "/home/pietro/giza_sar_per_codex/44_linea_manu_20261203/prog")
from comune import *
from scipy import fft
import traccia as T42
import traccia_linea as TL
from registrazione import registra
from esegui import rumore, salva

USCITA = Path(__file__).resolve().parent.parent
G = T42.G
LARGH = float(os.environ.get("SAR_LARGHEZZA", "1772.85"))
SUFF_L = "" if LARGH == 1772.85 else f"_L{LARGH:g}"


def bordi(centro, k):
    look = centro + np.arange(k + 1) - k / 2
    inizio = np.ceil(look - LARGH / 2).astype(int)
    fine = np.floor(look + LARGH / 2).astype(int) + 1
    assert np.all(np.diff(inizio) == 1) and np.all(np.diff(fine) == 1)
    n = int(fine[0] - inizio[0])
    assert np.all(fine - inizio == n)
    return inizio, fine, n


if LARGH == 1772.85:                      # con la larghezza del 45 si controlla che la mia bordi dia gli stessi numeri della sua
    _a, _b = T42.bordi(0, 1700), bordi(0, 1700)
    assert all(np.array_equal(x, y) for x, y in zip(_a[:2], _b[:2])) and _a[2] == _b[2]
T42.bordi = bordi


def diretto(j):
    fascia = slice(G["inizi"][j], G["fini"][j])
    return G["basi"][:, fascia] @ G["sp"][fascia]


def avanza(look, j):
    """Dal look j al look j+1: esce il bin più basso, entra il successivo (come in traccia.py)."""
    nuovo = look - np.outer(G["basi"][:, G["inizi"][j]], G["sp"][G["inizi"][j]])
    nuovo += np.outer(G["basi"][:, G["fini"][j]], G["sp"][G["fini"][j]])
    return nuovo


def blocco(estremi):
    """Coppie i0..i1-1 con scarto gap: look i0 per somma diretta, poi aggiornamento incrementale."""
    i0, i1, gap = estremi
    coda = [diretto(i0)]
    for j in range(i0, i0 + gap):
        coda.append(avanza(coda[-1], j))                      # look i0 .. i0+gap
    y = np.empty((i1 - i0, len(G["centri_rel"]), 3))
    for i in range(i0, i1):
        y[i - i0] = registra(coda[0], coda[-1], G["centri_rel"])
        if i + 1 < i1:
            coda.append(avanza(coda[-1], i + gap)); coda.pop(0)
    d = diretto(i1 - 1 + gap)
    errore = float(np.linalg.norm(coda[-1] - d) / np.linalg.norm(d))
    return i0, y, errore


def main(lavoro, k, gap, nproc, prima=None, ultima=None):
    nome, tipo, parte = TL.LAVORI[lavoro]
    scena = Scena("X50")
    gruppi = TL.riquadri(scena, TL.SCARTI[nome])
    tutti = np.concatenate([g.reshape(-1, 2) for g in gruppi.values()])
    centri, inversi = np.unique(tutti, return_inverse=True, axis=0)
    inversi = np.asarray(inversi).reshape(-1)
    inizio, fine = centri.min(axis=0) - 64, centri.max(axis=0) + 64
    if not (np.all(inizio >= scena.limiti[0]) and np.all(fine <= scena.limiti[1])):
        raise ValueError(f"Riquadri fuori dalla striscia in cache: {inizio} {fine}")
    slc = scena.leggi(np.array([0, inizio[1]]), np.array([scena.limiti[1, 0], fine[1]]))
    if not np.isfinite(slc).all() or not slc.any():
        raise ValueError("Striscia non valida")
    if tipo == "rumore":
        sp2 = fft.fft2(slc, workers=4, overwrite_x=True)
        sintetico = rumore(sp2, seed=4)
        del sp2, slc
        slc = fft.ifft2(sintetico, workers=4, overwrite_x=True)
        del sintetico
    centro_hz = T42.centro_banco(scena, parte)
    avvio = time.monotonic()
    inizi, fini, nbin = T42.bordi(centro_hz, k)                 # k+1 look, gli stessi del 3/12
    frequenze = np.arange(inizi[0], fini[-1])
    sp, errore_dft = T42.spettro_1hz(slc, frequenze, scena.prf)
    del slc
    G.update(sp=sp, basi=np.exp(2j * np.pi * np.outer(np.arange(inizio[0], fine[0]), frequenze) / scena.prf) / scena.prf,
             inizi=inizi - frequenze[0], fini=fini - frequenze[0], centri_rel=centri - inizio)
    ncoppie = k + 1 - gap
    a, b = (0, ncoppie) if prima is None else (prima, ultima)
    assert 0 <= a < b <= ncoppie
    tagli = np.linspace(a, b, nproc + 1).astype(int)
    y = np.empty((b - a, len(centri), 3))
    errore_look = 0.
    with ProcessPoolExecutor(max_workers=nproc, mp_context=multiprocessing.get_context("fork")) as ex:
        for i0, yb, err in ex.map(blocco, [(t0, t1, gap) for t0, t1 in zip(tagli[:-1], tagli[1:]) if t1 > t0]):
            y[i0 - a:i0 - a + len(yb)] = yb
            errore_look = max(errore_look, err)
    if not errore_look < 1e-12 or not np.isfinite(y).all():
        raise ValueError(f"Tracking non finito o look incrementale divergente ({errore_look})")
    dati, start = {}, 0
    for nome_g, g in gruppi.items():
        stop = start + g.size // 2
        dati["y_" + nome_g] = y[:, inversi[start:stop]].reshape(b - a, *g.shape[:-1], 3)
        dati["pixel_" + nome_g] = g
        start = stop
    suff = "" if prima is None else f"_coppie{a}-{b}"
    base = USCITA / "tracking" / f"K{k}_gap{gap}_{lavoro}{SUFF_L}{suff}"
    salva(base.with_suffix(".npz"), **dati)
    info = {"lavoro": lavoro, "K": k, "gap_hz": gap, "passo_hz": 1, "coppie": [int(a), int(b)], "linea": nome, "tipo": tipo, "parte": parte,
            "centro_hz": int(centro_hz), "bin_per_maschera": int(nbin), "riquadri": int(len(centri)),
            "errore_DFT_relativo": errore_dft, "errore_look_relativo": errore_look, "larghezza_maschera_hz": LARGH,
            "qualita_mediana_centro": float(np.median(dati["y_centro"][..., 2])),
            "processi": nproc, "secondi": time.monotonic() - avvio, "rss_picco_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "fine_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    base.with_suffix(".json").write_text(json.dumps(info, indent=1) + "\n")
    print("tracking", info, flush=True)


if __name__ == "__main__":
    extra = [int(x) for x in sys.argv[5:7]]
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), *extra)
