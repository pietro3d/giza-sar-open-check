"""Conti aggiunti DOPO l'addendum 3 e dopo il terzo giro di revisione (non sigillati).
La misura J dell'addendum 3, senza cambiarla (numero delle 40 varianti a filtri aperti in cui la sagoma A passa la statistica
della quota con tutti e 3 i livelli ad almeno 0,60), calcolata in ognuna delle 137 partenze lungo la linea e non solo alla
posizione fissata, sulle 9 serie. Dice quanto spesso J è almeno 1 in un punto qualunque di una linea di controllo o del rumore.
Uso: SAR_K=3360 addendum_dopo9.py PROCESSI -> esiti/ADDENDUM_DOPO9_K{K}.json"""
import json, sys, itertools, multiprocessing
from concurrent.futures import ProcessPoolExecutor
from comune import *
import analisi as an, sagome as sg
import addendum_fetta as af

SERIE = {**af.VECCHI, **af.NUOVI}
A = af.A
VARIANTI = list(itertools.product(an.FIANCHI, an.COMP, an.WS))


def una(compito):
    lavoro, f, c, w = compito
    n = sg.normalizza(an.carica_mappa(lavoro, "nominale", f, c, w))
    cong, scatta = [], []
    for dp in sg._dp_validi(n, A):
        a0 = sg.sagoma(n, A, dp, 0.0)
        nulli = [x for x in (sg.sagoma(n, A, dp, dz) for dz in sg.DZ if abs(dz) >= sg.ESCLUSO_Z) if x is not None]
        if sum(x >= a0 for x in nulli) / len(nulli) < sg.SOGLIA:
            scatta.append(131 + dp)
            liv = af.livelli(n, [((p0 + dp, p1 + dp), zz) for (p0, p1), zz in A])
            if min(liv) >= af.LIVELLO_ALTO:
                cong.append(131 + dp)
    return lavoro, f"{f}|{c}|{w}", scatta, cong


if __name__ == "__main__":
    compiti = [(l, f, c, w) for l in SERIE for f, c, w in VARIANTI]
    out = {l: {"J_per_partenza": {}, "varianti": {}} for l in SERIE}
    with ProcessPoolExecutor(max_workers=int(sys.argv[1]), mp_context=multiprocessing.get_context("fork")) as ex:
        for lavoro, nome, scatta, cong in ex.map(una, compiti, chunksize=4):
            out[lavoro]["varianti"][nome] = {"scatta": scatta, "congiunte": cong}
            for p in cong:
                out[lavoro]["J_per_partenza"][p] = out[lavoro]["J_per_partenza"].get(p, 0) + 1
    tot = [0, 0]
    for l, d in out.items():
        j = d["J_per_partenza"]
        d["J_per_partenza"] = {str(p): j[p] for p in sorted(j)}
        d["partenze_con_J_almeno_1"] = sorted(j)
        d["n_partenze_con_J_almeno_1"] = len(j)
        d["n_partenze_con_J_almeno_6"] = sum(1 for v in j.values() if v >= 6)
        d["J_massimo"] = max(j.values()) if j else 0
        d["J_alla_posizione_fissata"] = j.get(131, 0)
        d["partenze"] = 137
        if not l.startswith("manu_reale"):
            tot[0] += len(j); tot[1] += 137
        print(f"{l:22s} J a P131 = {d['J_alla_posizione_fissata']} | partenze con J>=1: {len(j):2d} su 137, con J>=6: {d['n_partenze_con_J_almeno_6']:2d}, J massimo {d['J_massimo']} | {d['J_per_partenza']}", flush=True)
    out["controlli_e_rumore"] = {"partenze_con_J_almeno_1": tot[0], "partenze": tot[1]}
    print("controlli e rumore insieme:", tot)
    p = an.ESITI / f"ADDENDUM_DOPO9_K{an.K}.json"
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("scritto", p)
