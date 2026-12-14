"""Prova A2: tracking K=3360 della linea piana con una fila di riflettori piantata 300 righe di azimut più in là.
Uso: traccia_riflettore.py FATTORE N_PROCESSI   (ampiezza del riflettore = FATTORE x rms dell'ampiezza della striscia)"""
from concurrent.futures import ProcessPoolExecutor
import json, multiprocessing, sys, time
import numpy as np
from scipy import fft
import traccia as T
from traccia import HERE, cfg, griglia, salva, sottrai_fianchi, Scena

SEME, K = 7, 3360


def main(fattore, nproc, RIGHE=300):
    scena = Scena("X50")
    linea = {l["nome"]: l for l in cfg.da_fonti(scena)}["piana"]
    p, validi = griglia(scena, linea)
    assert validi.all()
    centri, inversi = np.unique(p.reshape(-1, 2), return_inverse=True, axis=0)
    inizio, fine = centri.min(axis=0)-64, centri.max(axis=0)+64
    slc = scena.leggi(np.array([0, inizio[1]]), np.array([scena.limiti[1, 0], fine[1]]))
    rms = float(np.sqrt(np.mean(abs(slc)**2)))
    # fila parallela alla linea: per ogni colonna di range, la riga della linea in quella colonna + 300
    col = np.arange(inizio[1], fine[1])
    ordine = np.argsort(p[0, :, 1])
    riga = np.rint(np.interp(col, p[0, ordine, 1], p[0, ordine, 0])).astype(int) + RIGHE
    fase = np.random.default_rng(SEME).uniform(-np.pi, np.pi, len(col))
    agg = np.zeros_like(slc)
    agg[riga, np.arange(len(col))] = np.exp(1j*fase)
    sp = fft.fft(agg, axis=0, workers=8)
    sp[np.abs(fft.fftfreq(len(agg))) > .373] = 0                       # stessa banda utile della scena
    agg = fft.ifft(sp, axis=0, workers=8)
    picco = float(np.abs(agg[riga, np.arange(len(col))]).mean())
    slc += agg * (fattore*rms/picco)
    del sp, agg
    avvio = time.monotonic()
    inizi, fini, nbin = T.bordi(0, K)
    frequenze = np.arange(inizi[0], fini[-1])
    spz, errore_dft = T.spettro_1hz(slc, frequenze, scena.prf)
    del slc
    T.G.update(sp=spz, basi=np.exp(2j*np.pi*np.outer(np.arange(inizio[0], fine[0]), frequenze)/scena.prf)/scena.prf,
               inizi=inizi-frequenze[0], fini=fini-frequenze[0], centri_rel=centri-inizio)
    tagli = np.linspace(0, K, nproc+1).astype(int)
    y = np.empty((K, len(centri), 3))
    with ProcessPoolExecutor(max_workers=nproc, mp_context=multiprocessing.get_context("fork")) as ex:
        for i0, yb, err in ex.map(T.blocco, zip(tagli[:-1], tagli[1:])):
            y[i0:i0+len(yb)] = yb
            assert err < 1e-12
    y_linea = y[:, inversi].reshape(K, *p.shape[:-1], 3)
    q = sottrai_fianchi(y_linea, scena.passo)
    salva(HERE / "tracking" / (f"K{K}_intera_piana_riflettore{fattore:g}" + ("" if RIGHE == 300 else f"_r{RIGHE}") + ".npz"), y=y_linea, q=q, pixel=p)
    dati = {"fattore": fattore, "rms_ampiezza_striscia": rms, "righe_di_scarto": RIGHE, "metri_azimut": RIGHE*float(scena.passo[0]),
            "riga_riflettore_min_max": [int(riga.min()), int(riga.max())], "riga_linea_min_max": [int(p[0, :, 0].min()), int(p[0, :, 0].max())],
            "errore_DFT": errore_dft, "secondi": time.monotonic()-avvio}
    (HERE / "tracking" / (f"K{K}_piana_riflettore{fattore:g}" + ("" if RIGHE == 300 else f"_r{RIGHE}") + ".json")).write_text(json.dumps(dati, indent=1)+"\n")
    print(dati, flush=True)


if __name__ == "__main__":
    main(float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 300)
