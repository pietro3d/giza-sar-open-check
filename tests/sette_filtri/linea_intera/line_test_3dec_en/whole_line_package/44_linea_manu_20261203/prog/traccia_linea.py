"""Tracking sulla linea GCF5-GCF6 di Seyfzadeh (149 posizioni) e sulle sue traslazioni di controllo.

Stesso calcolo di 42_sette_filtri_20261201/traccia.py (da cui importa bordi, spettro_1hz, blocco e centro_banco senza modificarli):
DFT azimutale esatta a 1 Hz, maschere rettangolari da 1.772,85 Hz, R-O 1 Hz, passo 1 Hz, O riusato come R successivo, niente deramp,
registrazione complessa 128x128 poi 24x32. Cambiano solo i riquadri: i 149 centri della linea, i fianchi alla nostra maniera
(±40 pixel di azimut per ogni posizione) e i riquadri di riferimento alla maniera di Seyfzadeh (10 per lato su 2 parallele).
Qui si salvano solo gli spostamenti grezzi y (in pixel): le correzioni dei fianchi si applicano in analisi.py.
Uso: traccia_linea.py LAVORO K N_PROCESSI
"""
from concurrent.futures import ProcessPoolExecutor
import json, multiprocessing, resource, sys, time
from comune import *
from scipy import fft
import traccia as T42
from esegui import rumore, salva

# nome della linea -> traslazione in pixel di azimut (negativa = verso nord)
SCARTI = {"manu": 0, "c1": -2100, "c2": -1300, "prova": -3300}
LAVORI = {"manu_reale_intera": ("manu", "reale", "intera"), "manu_rumore_intera": ("manu", "rumore", "intera"),
          "manu_reale_prima": ("manu", "reale", "prima"), "manu_reale_seconda": ("manu", "reale", "seconda"),
          "c1_reale_intera": ("c1", "reale", "intera"), "c2_reale_intera": ("c2", "reale", "intera"),
          "prova_reale_intera": ("prova", "reale", "intera")}
N_RIF = 10                                                        # riquadri di riferimento per lato (Seyfzadeh)


def riquadri(scena, scarto):
    """Centri interi (azimut, range) di tutti i riquadri del lavoro, per gruppo."""
    t = np.arange(NPOS, dtype=float)
    centro = np.rint(pixel_linea(t)).astype(int)                                      # (149, 2)
    f3 = centro[None] + np.array([[-40, 0], [40, 0]])[:, None, :]                       # (2, 149, 2): nord, sud
    tf = np.linspace(0, NPOS - 1, N_RIF)
    e = punti_enu(tf)
    d = punti_enu([float(NPOS - 1)])[0] - punti_enu([0.])[0]
    d[2] = 0; d /= np.linalg.norm(d)
    perp = np.array([-d[1], d[0], 0.])                                                # a sinistra andando da GCF5 a GCF6 = nord
    base = pixel_linea(tf)
    # F1: 2 parallele a ±5 m al suolo. Lo scarto in pixel si prende dalla proiezione dei punti spostati e si somma ai SUOI pixel.
    f1 = np.stack([np.rint(base + scena.proietta(e + s * 5.0 * perp) - scena.proietta(e)).astype(int) for s in (+1, -1)])   # (2, 10, 2)
    f2 = np.stack([np.rint(base).astype(int) + np.array([s * 42, 0]) for s in (-1, +1)])                                   # (2, 10, 2)
    g = {"centro": centro, "f3": f3, "f1": f1, "f2": f2}
    return {k: v + np.array([scarto, 0]) for k, v in g.items()}


def main(lavoro, k, nproc):
    nome, tipo, parte = LAVORI[lavoro]
    if (nome == "prova") != PROVA:
        raise SystemExit("la linea finta gira solo con SAR_PROVA=1, le linee vere solo senza")
    scena = Scena("X50")
    gruppi = riquadri(scena, SCARTI[nome])
    assert np.all(gruppi["f1"][0, :, 0] < gruppi["f1"][1, :, 0]) and np.all(gruppi["f3"][0, :, 0] < gruppi["f3"][1, :, 0])
    tutti = np.concatenate([g.reshape(-1, 2) for g in gruppi.values()])
    centri, inversi = np.unique(tutti, return_inverse=True, axis=0)
    inversi = np.asarray(inversi).reshape(-1)
    inizio, fine = centri.min(axis=0) - 64, centri.max(axis=0) + 64
    if not (np.all(inizio >= scena.limiti[0]) and np.all(fine <= scena.limiti[1])):
        raise ValueError(f"Riquadri fuori dalla striscia in cache: {inizio} {fine}")
    slc = scena.leggi(np.array([0, inizio[1]]), np.array([scena.limiti[1, 0], fine[1]]))
    if not np.isfinite(slc).all() or not slc.any():
        raise ValueError("Striscia non valida")
    errore_moduli = None
    if tipo == "rumore":
        sp2 = fft.fft2(slc, workers=4, overwrite_x=True)
        sintetico = rumore(sp2, seed=4)
        moduli = abs(sp2)
        errore_moduli = float(np.max(abs(abs(sintetico) - moduli)) / moduli.max())
        if errore_moduli > 1e-14:
            raise ValueError(f"Controllo rumore, moduli alterati ({errore_moduli})")
        del sp2, moduli, slc
        slc = fft.ifft2(sintetico, workers=4, overwrite_x=True)
        del sintetico
    centro_hz = T42.centro_banco(scena, parte)
    avvio = time.monotonic()
    inizi, fini, nbin = T42.bordi(centro_hz, k)
    frequenze = np.arange(inizi[0], fini[-1])
    sp, errore_dft = T42.spettro_1hz(slc, frequenze, scena.prf)
    del slc
    T42.G.update(sp=sp, basi=np.exp(2j * np.pi * np.outer(np.arange(inizio[0], fine[0]), frequenze) / scena.prf) / scena.prf,
                 inizi=inizi - frequenze[0], fini=fini - frequenze[0], centri_rel=centri - inizio)
    tagli = np.linspace(0, k, nproc + 1).astype(int)
    y = np.empty((k, len(centri), 3))
    errore_look = 0.
    with ProcessPoolExecutor(max_workers=nproc, mp_context=multiprocessing.get_context("fork")) as ex:
        for i0, yb, err in ex.map(T42.blocco, zip(tagli[:-1], tagli[1:])):
            y[i0:i0 + len(yb)] = yb
            errore_look = max(errore_look, err)
    if not errore_look < 1e-12 or not np.isfinite(y).all():
        raise ValueError(f"Tracking non finito o look incrementale divergente ({errore_look})")
    dati, start = {}, 0
    for nome_g, g in gruppi.items():
        stop = start + g.size // 2
        dati["y_" + nome_g] = y[:, inversi[start:stop]].reshape(k, *g.shape[:-1], 3)
        dati["pixel_" + nome_g] = g
        start = stop
    (RADICE / "tracking").mkdir(parents=True, exist_ok=True)
    salva(RADICE / "tracking" / f"K{k}_{lavoro}.npz", **dati)
    info = {"lavoro": lavoro, "K": k, "linea": nome, "scarto_azimut_px": SCARTI[nome], "tipo": tipo, "parte": parte, "centro_hz": int(centro_hz),
            "bin_per_maschera": int(nbin), "riquadri": int(len(centri)), "striscia_range": [int(inizio[1]), int(fine[1])],
            "errore_DFT_relativo": errore_dft, "errore_look_relativo": errore_look, "errore_moduli_massimo_relativo": errore_moduli,
            "qualita_mediana_centro": float(np.median(dati["y_centro"][..., 2])),
            "processi": nproc, "secondi": time.monotonic() - avvio, "rss_picco_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            "fine_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (RADICE / "tracking" / f"K{k}_{lavoro}.json").write_text(json.dumps(info, indent=1) + "\n")
    print("tracking", info, flush=True)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
