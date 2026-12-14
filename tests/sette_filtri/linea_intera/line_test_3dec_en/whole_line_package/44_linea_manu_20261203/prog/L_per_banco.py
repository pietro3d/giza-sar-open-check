"""Controllo aggiunto DOPO aver visto i risultati (3 dicembre 2026, dopo le 19:20 UTC). Non sta nel protocollo e non decide niente.
La luminosità di lato L del protocollo viene dall'ampiezza dell'immagine a banda intera (79.000 Hz). Ogni banco usa solo una fetta
di circa 5.133 Hz (3.360 Hz di centri + 1.772,85 Hz di maschera) attorno al proprio centro: 0 Hz, +19.750 Hz (prima), -19.750 Hz (seconda).
Qui L si ricalcola sull'immagine formata dalla sola fetta di ogni banco (stessa funzione prova_A.luminosita, stessa lisciatura, stessa scala)
e si confronta ogni mappa con la L di ogni fetta. Se la mappa è l'immagine dei riflettori di lato visti in quella fetta, vince la diagonale.
Uso: SAR_K=3360 L_per_banco.py  ->  esiti/L_PER_BANCO_K3360.json, esiti/L_per_banco_K3360.npz"""
import json, os, sys, time
os.environ.setdefault("SAR_K", "3360")
from comune import *
import analisi as an, sagome as sg
from prova_A import luminosita
from scipy import fft, ndimage, stats

S, _, _ = an.comuni()
K, W1 = an.K, an.W1
assert K == 3360
NAZ = 76182
centro = np.rint(pixel_linea(np.arange(NPOS, dtype=float))).astype(int)
dn_pred = an.cicli_per_coppia() * S.prf
KAPPA = (0.5, 0.8, 0.9, 1.0, 1.1, 1.2, 1.5, 2.0)
max_righe = int(np.ceil(dn_pred.max() / min(KAPPA))) + 5
R0, R1 = int(centro[:, 1].min() - 20), int(centro[:, 1].max() + 20)
t0 = time.monotonic()
slc = S.leggi(np.array([0, R0]), np.array([NAZ, R1])).astype(np.complex64)
print("striscia letta", slc.shape, f"{time.monotonic()-t0:.0f} s", flush=True)
f = fft.fftfreq(NAZ, d=1 / S.prf)
sp = fft.fft(slc, axis=0, workers=8)
pot_intera = float((np.abs(slc) ** 2).mean())
del slc
MEZZA = K / 2 + 1772.85 / 2
class Fetta:
    def __init__(self, img): self.img = img
    def leggi(self, a, b): return self.img[a[0]:b[0], a[1] - R0:b[1] - R0]

L = {}
for parte, c in an.CENTRI.items():
    m = np.abs(f - c) <= MEZZA
    sub = fft.ifft(sp * m[:, None], axis=0, workers=8)
    print(f"fetta {parte}: centro {c} Hz, {int(m.sum())} bin su {NAZ} ({m.sum()*S.prf/NAZ:.0f} Hz), potenza media {float((np.abs(sub)**2).mean())/pot_intera:.4f} della banda intera", flush=True)
    fetta = Fetta(sub)
    for linea, scarto in an.LINEE_L.items():
        grezza = luminosita(fetta, centro + np.array([scarto, 0]), max_righe, 0)
        lum = ndimage.uniform_filter1d(grezza, max(1, int(round(S.prf / W1))), axis=1, mode="nearest")
        for kappa in KAPPA:
            dn = dn_pred / kappa
            L[f"{parte}|{linea}|{kappa:.1f}"] = np.stack([np.interp(dn[i], np.arange(lum.shape[1]), lum[i]) for i in range(len(lum))]).astype(np.float32)
    del sub
del sp
np.savez_compressed(RADICE / "esiti" / f"L_per_banco_K{K}.npz", **L)

def rho(a, b):
    v = sg.Z >= 8.0
    return float(stats.spearmanr(a[:, v].ravel(), b[:, v].ravel()).statistic)
ris = {"nota": "calcolato dopo aver visto i risultati, non nel protocollo sigillato", "matrice_linea_vera": {}, "kappa": {}, "scorrimenti": {}, "controlli": {}, "sagoma_su_L_di_fetta": {}, "L_fetta_contro_L_intera": {}}
MAPPE = {"intera": "manu_reale_intera", "prima": "manu_reale_prima", "seconda": "manu_reale_seconda"}
print("\nMatrice sulla linea vera: mappa del banco (riga) contro L della fetta (colonna), kappa 1, e contro L a banda intera del protocollo")
Lint = an.carica_L("manu", W1, 0, 1.0)
for pm, lavoro in MAPPE.items():
    t = an.carica_mappa(lavoro)
    r = {pl: rho(t, L[f"{pl}|manu|1.0"].astype(float)) for pl in an.CENTRI}
    r["banda_intera"] = rho(t, Lint)
    ris["matrice_linea_vera"][pm] = r
    print(f"  mappa {pm:8s}: " + " | ".join(f"L {k} {v:+.3f}" for k, v in r.items()))
    ris["kappa"][pm] = {f"{k:.1f}": rho(t, L[f"{pm}|manu|{k:.1f}"].astype(float)) for k in KAPPA}
    print(f"     kappa (L della propria fetta): " + " ".join(f"{k}:{v:+.3f}" for k, v in ris["kappa"][pm].items()))
    ris["scorrimenti"][pm] = sg.spearman_scorrimenti(t, L[f"{pm}|manu|1.0"].astype(float))
    print(f"     scorrimenti lungo la linea: {ris['scorrimenti'][pm]['uguali_o_meglio']}/{ris['scorrimenti'][pm]['su']} (massimo {ris['scorrimenti'][pm]['nullo_max']:+.3f})")
print("\nLinee di controllo (banco centrato): mappa contro L della fetta a 0 Hz e contro L a banda intera")
for linea, lavoro in (("c1", "c1_reale_intera"), ("c2", "c2_reale_intera")):
    t = an.carica_mappa(lavoro)
    r = {"fetta_intera": rho(t, L[f"intera|{linea}|1.0"].astype(float)), "fetta_prima": rho(t, L[f"prima|{linea}|1.0"].astype(float)), "fetta_seconda": rho(t, L[f"seconda|{linea}|1.0"].astype(float)),
         "banda_intera": rho(t, an.carica_L(linea, W1, 0, 1.0)), "scorrimenti_fetta_intera": sg.spearman_scorrimenti(t, L[f"intera|{linea}|1.0"].astype(float))}
    ris["controlli"][linea] = r
    print(f"  {linea}: fetta 0 Hz {r['fetta_intera']:+.3f} ({r['scorrimenti_fetta_intera']['uguali_o_meglio']}/{r['scorrimenti_fetta_intera']['su']}) | fetta +19.750 {r['fetta_prima']:+.3f} | fetta -19.750 {r['fetta_seconda']:+.3f} | banda intera {r['banda_intera']:+.3f}")
print("\nSagoma sulla sola L di ogni fetta, linea vera (quota / quota a posizione libera / colonna)")
for parte in an.CENTRI:
    l = L[f"{parte}|manu|1.0"].astype(float); d = {}
    for s in "ABC":
        r = sg.tutte(l, sg.SAGOME[s])
        d[s] = {"quota": r["quota"]["uguali_o_meglio"], "libera": r["quota_libera"]["uguali_o_meglio"], "su": r["quota"]["su"], "colonna": r["posizione"]["uguali_o_meglio"], "riconosciuta": bool(r["riconosciuta"])}
    ris["sagoma_su_L_di_fetta"][parte] = d
    ris["L_fetta_contro_L_intera"][parte] = rho(l, Lint)
    print(f"  fetta {parte}: " + " | ".join(f"{s}: {d[s]['quota']}/{d[s]['su']}, {d[s]['libera']}/{d[s]['su']}, colonna {d[s]['colonna']}/136{' RICONOSCIUTA' if d[s]['riconosciuta'] else ''}" for s in "ABC") + f" | rho con L a banda intera {ris['L_fetta_contro_L_intera'][parte]:+.3f}")
(RADICE / "esiti" / f"L_PER_BANCO_K{K}.json").write_text(json.dumps(ris, indent=1, ensure_ascii=False))
print(f"\nfatto in {time.monotonic()-t0:.0f} s")
