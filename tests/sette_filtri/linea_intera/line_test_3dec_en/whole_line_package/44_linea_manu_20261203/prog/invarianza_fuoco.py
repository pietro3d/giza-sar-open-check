"""Conto di controllo sul fuoco: il fit con coseno e seno a coefficienti liberi non cambia se al numero d'onda si somma una costante
(origine del conteggio delle coppie) o se gli si cambia segno. Usa i vettori del 1/12 (linea osiride_L1), non quelli della prova nuova."""
from comune import *
import json
import configurazione as cfg
import filtri
from focalizzazione import FuocoGeometrico
S = Scena("X50")
linee = {l["nome"]: l for l in cfg.da_fonti(S)}
geo = FuocoGeometrico(S, json.loads((R42 / "replica/ice/ice_slc.json").read_text())["properties"])
kz, _ = geo.numeri_onda(linee["osiride_L1"]["punti"], 0, 0)
kz = kz["lineare"]
q = np.load(R42 / "tracking/K3360_intera_osiride_L1_reale.npz")["q"]
Z = cfg.PROFONDITA
i, w = 32, 1990
base, _ = filtri.finestre(q[:, i], kz[i], Z, w)
passo = abs(np.diff(kz[i])).mean()
for nome, k2 in (("origine spostata di 1.680 coppie (dal centro al bordo del banco)", kz[i] + 1680 * passo), ("origine spostata di 500,3 coppie", kz[i] + 500.3 * passo),
                 ("segno cambiato", -kz[i])):
    altro, _ = filtri.finestre(q[:, i], k2, Z, w)
    print(f"{nome}: differenza massima del punteggio {np.abs(altro - base).max():.2e} (punteggio massimo {base.max():.4f})")
alt, _ = filtri.finestre(q[:, i], kz[i] * 1.25, Z, w)
print("pendenza moltiplicata per 1,25: differenza massima alla stessa quota %.3f; confrontando la quota z con z/1,25 la mappa e' la stessa a meno della griglia" % np.abs(alt - base).max())
