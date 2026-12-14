"""Passo 2zc: le regioni di misura sulla faccia OVEST di Cheope, dalla sola geometria (nessun campione radar).

Pixel: gli stessi di 'ovestL' (passo2s_facce._pixel_larghi, piano di Petrie, margini larghi). Dentro la faccia:
0 <= quota <= 138,5 m e |nord| <= semi-lato alla quota. Per ogni colonna (distanza costante) la faccia occupa un
tratto di righe: le prime 78 righe del tratto sono la striscia 'S' (lato sud). La striscia 'N' (lato nord) sono 78 righe
che finiscono FUORI_N righe oltre l'ultima riga nominale: nell'immagine di intensita' il bordo nord-ovest scende piano e
arriva a -6 dB a +5,66 m oltre lo spigolo di Petrie (bordi_ovest.log). E' una scelta presa dall'immagine a piena apertura,
non dalla sola geometria: deviazione dichiarata nel paragrafo 23. Il corpo che si muove nel bersaglio finto ('corpo') e'
la faccia nominale allungata delle stesse FUORI_N righe a nord, cosi' il suo bordo coincide con quello della striscia.
Ogni pixel delle strisce prende la fascia di altezza (4 fasce uguali fra 0 e 138,5 m) dalla quota sul piano di Petrie.
Stampa per ogni bordo che cosa lo chiude (spigolo, base o tronco), intervalli e conteggi, e l'impronta delle maschere.
Uso: passo2zc_maschere.py
"""
import sys, os, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from passo2s_facce import _pixel_larghi, H, K, TOP, APEX
from comune import DERIVATI

NSTR = 78            # righe della striscia (paragrafo 16: 78 righe o meno)
FUORI_N = 24         # righe oltre lo spigolo nord nominale
MINRIGHE = 3 * NSTR  # colonne con un tratto piu' corto non si usano (le due strisce devono stare lontane)

if __name__ == "__main__":
    w, x0, ok, meta = _pixel_larghi()
    y, z = x0[..., 1], x0[..., 2]
    lato = np.maximum(H - np.maximum(z, 0.0) / K, 0.0)
    dentro = ok & (z >= 0) & (z <= TOP) & (np.abs(y) <= lato)
    nr, nc = dentro.shape
    print(f"pixel larghi {dentro.shape}, riga0 {meta['riga0']}, colonna0 {meta['colonna0']}; dentro la faccia ovest {int(dentro.sum())} pixel")
    fascia = np.clip((z / (TOP / 4)).astype(int), 0, 3)
    corpo = dentro.copy(); spanS = []; fuoriN = []
    reg = np.zeros(dentro.shape, np.int8)        # 0 niente; 1..4 striscia S fascia 1..4; 5..8 striscia N fascia 1..4
    tipo = {"S": [], "N": []}; usate = 0; buchi = 0; lung = []
    def chiude(r, c):
        m = {"spigolo sud": lato[r, c] + y[r, c], "spigolo nord": lato[r, c] - y[r, c], "base": z[r, c], "tronco": TOP - z[r, c]}
        return min(m, key=m.get)
    for c in range(nc):
        rr = np.flatnonzero(dentro[:, c])
        if len(rr) == 0: continue
        if rr[-1] - rr[0] + 1 != len(rr): buchi += 1; continue
        lung.append(len(rr))
        assert rr[-1] + FUORI_N < nr and ok[rr[-1] + 1:rr[-1] + FUORI_N + 1, c].all(), 'margine nord fuori dai pixel larghi'
        corpo[rr[-1] + 1:rr[-1] + FUORI_N + 1, c] = True
        if len(rr) < MINRIGHE: continue
        usate += 1
        s = rr[:NSTR]; n = np.arange(rr[-1] + FUORI_N - NSTR + 1, rr[-1] + FUORI_N + 1)
        spanS.append(z[s[-1], c] - z[s[0], c]); fuoriN.append(y[n[-1], c] - lato[n[-1], c])
        reg[s, c] = 1 + fascia[s, c]; reg[n, c] = 5 + np.clip((np.clip(z[n, c], 0, TOP) / (TOP / 4)).astype(int), 0, 3)
        tipo["S"].append(chiude(rr[0], c)); tipo["N"].append(chiude(rr[-1], c))
    lung = np.array(lung)
    print(f"colonne con faccia {len(lung)} (con buchi {buchi}); righe per colonna: minimo {lung.min()}, mediana {int(np.median(lung))}, massimo {lung.max()}; colonne usate (almeno {MINRIGHE} righe) {usate}")
    print(f"striscia S: quota che sale in 78 righe, mediana {np.median(spanS):+.2f} m (fra {min(spanS):+.2f} e {max(spanS):+.2f}); striscia N: ultima riga a {np.median(fuoriN):+.2f} m oltre lo spigolo nominale in direzione nord (fra {min(fuoriN):+.2f} e {max(fuoriN):+.2f}); corpo {int(corpo.sum())} pixel")
    for l in "SN":
        t = np.array(tipo[l]); print(f"bordo {l} chiuso da: " + ", ".join(f"{k} {int((t == k).sum())} colonne" for k in sorted(set(t))))
    print("regione  pixel   righe SLC           colonne SLC     quota m        nord m")
    for k in range(1, 9):
        m = reg == k
        if not m.any(): print(f"  {'SN'[(k - 1) // 4]}{(k - 1) % 4 + 1}     0"); continue
        r, c = np.nonzero(m)
        print(f"  {'SN'[(k - 1) // 4]}{(k - 1) % 4 + 1}  {int(m.sum()):7d}   {r.min() + meta['riga0']}..{r.max() + meta['riga0']}   {c.min() + meta['colonna0']}..{c.max() + meta['colonna0']}   "
              f"{z[m].min():6.1f}..{z[m].max():6.1f}   {y[m].min():+7.1f}..{y[m].max():+7.1f}")
    h = hashlib.sha256(reg.tobytes() + corpo.tobytes()).hexdigest()
    np.savez_compressed(f"{DERIVATI}/maschere_cheope_ovest.npz", reg=reg, dentro=dentro, corpo=corpo)
    json.dump(dict(sha256=h, forma=list(reg.shape), riga0=meta["riga0"], colonna0=meta["colonna0"], righe_striscia=NSTR, fuori_nord=FUORI_N, min_righe=MINRIGHE,
                   fasce_m=[0, TOP / 4, TOP / 2, 3 * TOP / 4, TOP]), open(f"{DERIVATI}/maschere_cheope_ovest.json", "w"), indent=1)
    print(f"sha256 delle maschere: {h}")
