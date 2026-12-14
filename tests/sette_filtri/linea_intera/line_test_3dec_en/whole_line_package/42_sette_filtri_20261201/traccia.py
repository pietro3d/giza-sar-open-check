"""Tracking del banco rettangolare da 1 Hz con K qualsiasi, in parallelo a blocchi di coppie.

Stesso calcolo di banco_295_originale.py (codex_sar_banco_rett_20261127): DFT azimutale esatta a 1 Hz
(ZoomFFT), maschere rettangolari da 1.772,85 Hz, R-O 1 Hz, passo 1 Hz, O riusato come R successivo,
niente deramp. Unica differenza: le K coppie sono divise in blocchi contigui, ciascuno in un processo
figlio che ricostruisce da zero il proprio primo look e poi procede in modo incrementale.
Uso: traccia.py LAVORO K N_PROCESSI   (LAVORO: osiride_reale_intera | osiride_reale_prima |
     osiride_reale_seconda | osiride_rumore_intera | piana_reale_intera | piana_sud_reale_intera)
"""
from concurrent.futures import ProcessPoolExecutor
import json, multiprocessing, os, resource, sys, time
from pathlib import Path

import numpy as np
from scipy import fft
from scipy.signal import ZoomFFT

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "replica"))
os.chdir(HERE / "replica")
import configurazione as cfg
from esegui import griglia, rumore, salva, sottrai_fianchi
from registrazione import registra
from scene import Scena

LARGHEZZA = 1772.85
LIVELLI = ("osiride_L1", "osiride_L2", "osiride_L3")
LAVORI = {"osiride_reale_intera": (LIVELLI, "reale", "intera"), "osiride_reale_prima": (LIVELLI, "reale", "prima"),
          "osiride_reale_seconda": (LIVELLI, "reale", "seconda"), "osiride_rumore_intera": (LIVELLI, "rumore", "intera"),
          "piana_reale_intera": (("piana",), "reale", "intera"), "piana_sud_reale_intera": (("piana_sud",), "reale", "intera")}
G = {}


def centro_banco(scena, parte):
    return {"intera": 0, "prima": int(np.rint(scena.banda/4)), "seconda": int(np.rint(-scena.banda/4))}[parte]


def bordi(centro, k):
    look = centro + np.arange(k+1) - k/2
    inizio = np.ceil(look - LARGHEZZA/2).astype(int)
    fine = np.floor(look + LARGHEZZA/2).astype(int) + 1
    assert np.all(np.diff(inizio) == 1) and np.all(np.diff(fine) == 1)
    n = int(fine[0] - inizio[0])
    assert np.all(fine - inizio == n) and n in (1772, 1773)   # 1772 con K dispari (centri a seminteri), 1773 con K pari
    return inizio, fine, n


def spettro_1hz(slc, frequenze, prf):
    zoom = ZoomFFT(len(slc), (frequenze[0], frequenze[-1]+1), m=len(frequenze), fs=prf)
    spettro = np.empty((len(frequenze), slc.shape[1]), complex)
    for i in range(0, slc.shape[1], 16):
        spettro[:, i:i+16] = zoom(slc[:, i:i+16], axis=0)
    bin_test = np.array([0, len(frequenze)//2, len(frequenze)-1])
    colonne = [0, slc.shape[1]//2, slc.shape[1]-1]
    funzioni = np.exp(-2j*np.pi*frequenze[bin_test, None]*np.arange(len(slc))/prf)
    diretto = funzioni @ slc[:, colonne]
    errore = float(np.linalg.norm(spettro[np.ix_(bin_test, colonne)] - diretto)/np.linalg.norm(diretto))
    if not errore < 2e-8:
        raise ValueError(f"DFT a 1 Hz, errore relativo {errore}")
    return spettro, errore


def blocco(estremi):
    """Coppie i0..i1-1: look i0 ricostruito per somma diretta, poi aggiornamento incrementale."""
    i0, i1 = estremi
    sp, basi, inizi, fini, centri_rel = G["sp"], G["basi"], G["inizi"], G["fini"], G["centri_rel"]
    ref = basi[:, inizi[i0]:fini[i0]] @ sp[inizi[i0]:fini[i0]]
    y = np.empty((i1-i0, len(centri_rel), 3))
    errore = 0.
    for i in range(i0, i1):
        off = ref - np.outer(basi[:, inizi[i]], sp[inizi[i]])
        off += np.outer(basi[:, fini[i]], sp[fini[i]])
        if i in (i0, i1-1):
            fascia = slice(inizi[i+1], fini[i+1])
            diretto = basi[:, fascia] @ sp[fascia]
            errore = max(errore, float(np.linalg.norm(off-diretto)/np.linalg.norm(diretto)))
        y[i-i0] = registra(ref, off, centri_rel)
        ref = off
    return i0, y, errore


def main(lavoro, k, nproc):
    nomi, tipo, parte = LAVORI[lavoro]
    scena = Scena("X50")
    linee = {l["nome"]: l for l in cfg.da_fonti(scena)}
    pixel = []
    for nome in nomi:
        p, validi = griglia(scena, linee[nome])
        if not validi.all():
            raise ValueError(f"Copertura incompleta per {nome}")
        pixel.append(p)
    riquadri = np.concatenate([p.reshape(-1, 2) for p in pixel])
    centri, inversi = np.unique(riquadri, return_inverse=True, axis=0)
    inizio, fine = centri.min(axis=0)-64, centri.max(axis=0)+64
    slc = scena.leggi(np.array([0, inizio[1]]), np.array([scena.limiti[1, 0], fine[1]]))
    if not np.isfinite(slc).all() or not slc.any():
        raise ValueError(f"Striscia non valida per {nomi}")
    errore_moduli = None
    if tipo == "rumore":
        sp2 = fft.fft2(slc, workers=4, overwrite_x=True)
        sintetico = rumore(sp2, seed=4)
        moduli = abs(sp2)
        errore_moduli = float(np.max(abs(abs(sintetico) - moduli))/moduli.max())
        if errore_moduli > 1e-14:
            raise ValueError(f"Controllo rumore, moduli alterati ({errore_moduli})")
        del sp2, moduli, slc
        slc = fft.ifft2(sintetico, workers=4, overwrite_x=True)
    centro = centro_banco(scena, parte)
    avvio = time.monotonic()
    inizi, fini, nbin = bordi(centro, k)
    frequenze = np.arange(inizi[0], fini[-1])
    sp, errore_dft = spettro_1hz(slc, frequenze, scena.prf)
    del slc
    G.update(sp=sp, basi=np.exp(2j*np.pi*np.outer(np.arange(inizio[0], fine[0]), frequenze)/scena.prf)/scena.prf,
             inizi=inizi-frequenze[0], fini=fini-frequenze[0], centri_rel=centri-inizio)
    tagli = np.linspace(0, k, nproc+1).astype(int)
    y = np.empty((k, len(centri), 3))
    errore_look = 0.
    with ProcessPoolExecutor(max_workers=nproc, mp_context=multiprocessing.get_context("fork")) as ex:
        for i0, yb, err in ex.map(blocco, zip(tagli[:-1], tagli[1:])):
            y[i0:i0+len(yb)] = yb
            errore_look = max(errore_look, err)
    if not errore_look < 1e-12 or not np.isfinite(y).all():
        raise ValueError(f"Tracking non finito o look incrementale divergente ({errore_look})")
    start = 0
    for nome, p in zip(nomi, pixel):
        stop = start + p.size//2
        y_linea = y[:, inversi[start:stop]].reshape(k, *p.shape[:-1], 3)
        q = sottrai_fianchi(y_linea, scena.passo)
        salva(HERE / "tracking" / f"K{k}_{parte}_{nome}_{tipo}.npz", y=y_linea, q=q, pixel=p)
        start = stop
    dati = {"lavoro": lavoro, "K": k, "linee": nomi, "tipo": tipo, "parte": parte, "centro_hz": centro,
            "bin_per_maschera": nbin, "riquadri": len(centri), "errore_DFT_relativo": errore_dft,
            "errore_look_relativo": errore_look, "errore_moduli_massimo_relativo": errore_moduli,
            "processi": nproc, "secondi": time.monotonic()-avvio,
            "rss_picco_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    (HERE / "tracking" / f"K{k}_{lavoro}.json").write_text(json.dumps(dati, indent=1)+"\n")
    print("tracking", dati, flush=True)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
