"""Scrive ESITO_2HZ.md e RESULT_2HZ_EN.md dai 2 file di letture (nessun numero trascritto a mano nelle tabelle)."""
import json
from pathlib import Path
Q = Path(__file__).resolve().parent.parent
r = json.load(open(Q / "esiti/LETTURE_gap2.json")); lv = json.load(open(Q / "esiti/LIVELLI_gap2_dopo_il_sigillo.json"))
sig = (Q / "SIGILLO.txt").read_text().strip().split("\n")
NOMI = {"it": {"manu_reale_intera": "linea vera, banco centrale", "c1_reale_intera": "controllo 138 m a nord, banco centrale", "manu_reale_seconda": "linea vera, fetta a meno 19.750 Hz", "manu_reale_prima": "linea vera, fetta a più 19.750 Hz"},
        "en": {"manu_reale_intera": "his line, central bank", "c1_reale_intera": "control 138 m north, central bank", "manu_reale_seconda": "his line, slice at minus 19,750 Hz", "manu_reale_prima": "his line, slice at plus 19,750 Hz"}}
FI = {"it": {"F1": "parallele a 5 m", "F3": "miei fianchi del 1 dicembre"}, "en": {"F1": "parallels at 5 m", "F3": "my flanks of 1 December"}}


def tab(l):
    it = l == "it"; N = NOMI[l]; F = FI[l]; o = []
    def dec(x, d=2):
        s = f"{x:.{d}f}"; return s.replace(".", ",") if it else s
    o.append("## 1. " + ("Somma degli spostamenti" if it else "Do the shifts add up") + "\n")
    o.append(("Correlazione di Pearson lungo le 3.359 coppie fra lo spostamento a 2 Hz e la somma dei 2 spostamenti vicini a 1 Hz, riquadro centrale, per ognuna delle 149 posizioni. Mediana, minimo e massimo fra le posizioni. L'ultima colonna è il rapporto fra lo scarto quadratico medio a 2 Hz e quello a 1 Hz.\n" if it else
              "Pearson correlation along the 3,359 pairs between the 2 Hz shift and the sum of the 2 neighbouring 1 Hz shifts, central patch, for each of the 149 positions. Median, minimum and maximum over the positions. The last column is the ratio of the RMS shift at 2 Hz to that at 1 Hz.\n"))
    o.append("| " + ("serie | componente | mediana | minimo | massimo | rapporto RMS" if it else "series | component | median | minimum | maximum | RMS ratio") + " |\n|---|---|---|---|---|---|")
    for k, v in r["somma"].items():
        for c, cn in (("range", "range"), ("azimut", "azimut" if it else "azimuth")):
            p = v[c]["pearson_con_la_somma"]; o.append(f"| {N[k]} | {cn} | {dec(p['mediana'],4)} | {dec(p['min'],4)} | {dec(p['max'],4)} | {dec(v[c]['rapporto_rms_y2_su_y1'])} |")
    o.append("\n## 2. " + ("Mappa a 2 Hz contro mappa del 3 dicembre" if it else "2 Hz map against the 3 December map") + "\n")
    o.append(("Spearman su tutte le celle, finestra 1.990, filtri aperti, 2 componenti. La penultima colonna è la mediana del rapporto fra i punteggi, cella per cella, fra 0 e 100 m. Il protocollo nomina solo le parallele a 5 m. Le righe con i miei fianchi e l'ultima colonna, lo Spearman fra 0 e 100 m delle mappe di solo range, sono aggiunte dopo il lancio.\n" if it else
              "Spearman over all cells, window 1990, gates open, both components. The last but one column is the median ratio of the scores, cell by cell, from 0 to 100 m. The protocol names only the parallels at 5 m. The rows with my flanks and the last column, the Spearman from 0 to 100 m of the range-only maps, were added after the run.\n"))
    o.append("| " + ("serie | fianchi | 0-100 m | 8-100 m | normalizzate per quota | rapporto dei punteggi | solo range, 0-100 m" if it else "series | flanks | 0-100 m | 8-100 m | ranked per depth | score ratio | range only, 0-100 m") + " |\n|---|---|---|---|---|---|---|")
    for k, v in r["mappe"].items():
        a, f = k.split("|"); o.append(f"| {N[a]} | {F[f]} | {dec(v['rho_0_100'])} | {dec(v['rho_8_100'])} | {dec(v['rho_normalizzate_0_100'])} | {dec(v['mediana_rapporto_nuova_su_3dic'])} | {dec(lv[k + '|r']['rho_nuova_contro_3dic_0_100'])} |")
    o.append("\n## 3. " + ("Contro la figura X50 di Seyfzadeh del 25 novembre" if it else "Against Seyfzadeh's X50 figure of 25 November") + "\n")
    o.append(("Spearman fra 8 e 100 m, banco centrale, e quanti scorrimenti lungo la linea fanno uguale o meglio.\n" if it else "Spearman from 8 to 100 m, central bank, and how many shifts along the line do as well.\n"))
    o.append("| " + ("mappa | fianchi | Spearman | scorrimenti uguali o migliori | massimo degli scorrimenti" if it else "map | flanks | Spearman | shifts as high | best shift") + " |\n|---|---|---|---|---|")
    for k, v in r["figura07"].items():
        a, f = k.split("|"); nm = {"nuova": "2 Hz", "3dic": "3 dicembre, 1 Hz" if it else "3 December, 1 Hz"}[a]
        o.append(f"| {nm} | {F[f]} | {dec(v['rho'])} | {v['uguali_o_meglio']} {'su' if it else 'of'} {v['su']} | {dec(v['nullo_max'])} |")
    o.append("\n## 4. " + ("La sagoma dei 3 livelli come disegnata sulla figura X50 (sagoma A)" if it else "The outline of the 3 levels as drawn on the X50 figure (outline A)") + "\n")
    o.append(("Posizione è il numero di finestre di 13 posizioni che fanno uguale o meglio della striscia P131-143 fra 0 e 35 m. Quota è il numero di traslazioni in quota che fanno uguale o meglio, il limite è 5 su 230. Fra parentesi il 3 dicembre. Le righe di solo range e la colonna dei livelli sono aggiunte dopo il lancio.\n" if it else
              "Position is the number of windows of 13 positions doing as well as the stretch P131 to 143 from 0 to 35 m. Depth is the number of depth shifts doing as well, the limit is 5 of 230. In brackets, 3 December. The range-only rows and the column of the levels were added after the run.\n"))
    o.append("| " + ("serie | fianchi | componenti | posizione su 136 | quota su 230 | livelli 1, 2, 3" if it else "series | flanks | components | position of 136 | depth of 230 | levels 1, 2, 3") + " |\n|---|---|---|---|---|---|")
    for k, v in lv.items():
        a, f, c = k.split("|"); cn = {"ar": "2" if it else "both", "r": "solo range" if it else "range only"}[c]
        L = ", ".join(dec(x) for x in v["livelli_nuova"]); L0 = ", ".join(dec(x) for x in v["livelli_3dic"])
        o.append(f"| {N[a]} | {F[f]} | {cn} | {v['posizione_nuova']} ({v['posizione_3dic']}) | {v['quota_nuova']} ({v['quota_3dic']}) | {L} ({L0}) |")
    return "\n".join(o)


testa_it = f"""# Banco con coppie a 2 Hz e passo di 1 Hz sulla linea GCF5-GCF6, esito (4 dicembre 2026)

Seyfzadeh ha chiesto di vedere la stessa immagine del 3 dicembre con 1 solo cambio nel banco, coppie a 2 Hz spostate di 1 Hz, quindi sovrapposte a metà, con i filtri aperti. Ho tenuto gli stessi 3.361 look e ho accoppiato ogni look con il secondo dopo di lui, 3.359 coppie. Il resto è quello del 3 dicembre. Protocollo e previsioni sono in `PROTOCOLLO.md`, sigillati alle {sig[2]} prima del lancio (`SIGILLO.txt`). Con lo scarto a 1 Hz il codice ridà il tracking del 3 dicembre sulle coppie 1000-1111, con differenza massima di 9e-16 pixel.

## In breve
L'immagine resta vicina a quella del 3 dicembre. Sul banco centrale, con le parallele a 5 m, le 2 mappe concordano a 0,88, e la mappa nuova somiglia alla figura di Seyfzadeh come prima, 0,59 contro 0,60. I punteggi sono circa 1,6 volte più alti, quindi sulla scala di colore del 3 dicembre la mappa nuova appare più chiara e il pannello della differenza è quasi tutto positivo. Sul banco centrale lo spostamento in range a 2 Hz è la somma dei 2 spostamenti vicini a 1 Hz (0,9997), in azimut la correlazione è 0,69. Nessuna delle 3 previsioni sigillate ha tenuto per intero. La prima ha tenuto solo in range, la seconda ha dato 0,88 dove avevo scritto sopra 0,9, la terza è fallita su 2 statistiche. Con le parallele a 5 m e le 2 componenti la striscia P131-143 passa da 5 a 42 finestre su 136, e la variante che il 3 dicembre passava sul banco centrale, i miei fianchi con le 2 componenti, ora dà 9 su 230. Nella fetta a meno 19.750 Hz con i miei fianchi il test dei 3 livelli insieme dà ancora 0 su 230.

Aggiunto dopo il lancio, fuori dal protocollo. Con i miei fianchi le 2 mappe concordano a 0,97. In solo range, con le parallele a 5 m, concordano a 0,96 e la striscia resta a 3 finestre su 136. Con i miei fianchi in solo range, un'altra delle 40 varianti, il banco centrale va da 7 a 4 su 230 e passa. Il controllo a nord è stato rifatto solo sul banco centrale. La regola su P131 del 3 dicembre (40 varianti, controlli e rumore nella fetta) non è stata rifatta con questo banco.

"""
testa_en = f"""# Bank with pairs cut at 2 Hz and moved by 1 Hz on the line GCF5 to GCF6, result (4 December 2026)

Seyfzadeh asked to see the same image as on 3 December with 1 change in the bank, pairs cut at 2 Hz and moved by 1 Hz, so that consecutive pairs overlap by half, with the gates open. I kept the same 3,361 looks and paired each look with the second one after it, 3,359 pairs. Everything else is as on 3 December. Protocol and predictions are in `PROTOCOL_2HZ_EN.md` (translation of `PROTOCOLLO.md`, the hashed file), sealed at {sig[2]} before the run (`SIGILLO.txt`). With a cut of 1 Hz the code gives back the tracking of 3 December on pairs 1000 to 1111, with a largest difference of 9e-16 pixels.

## In short
The image stays close to that of 3 December. On the central bank, with the parallels at 5 m, the 2 maps agree at 0.88, and the new map resembles Seyfzadeh's figure as before, 0.59 against 0.60. The scores are about 1.6 times higher, so on the colour scale of 3 December the new map looks brighter and the difference panel is mostly positive. On the central bank the 2 Hz range shift is the sum of the 2 neighbouring 1 Hz shifts (0.9997), in azimuth the correlation is 0.69. None of the 3 hashed predictions held in full. The first held in range only, the second gave 0.88 where I had written above 0.9, the third failed on 2 statistics. With the parallels at 5 m and both components the stretch P131 to 143 goes from 5 to 42 windows of 136, and the variant that passed on the central bank on 3 December, my flanks with both components, now gives 9 of 230. In the slice at minus 19,750 Hz with my flanks the test of the 3 levels together still gives 0 of 230.

Added after the run, outside the protocol. With my flanks the 2 maps agree at 0.97. With range only and the parallels at 5 m they agree at 0.96, and the stretch stays at 3 windows of 136. With my flanks and range only, another of the 40 variants, the central bank goes from 7 to 4 of 230 and passes. The northern control was rerun on the central bank only. The P131 rule of 3 December (40 variants, controls and noise in the slice) was not rerun with this bank.

"""
(Q / "ESITO_2HZ.md").write_text(testa_it + tab("it") + "\n", encoding="utf-8")
(Q / "RESULT_2HZ_EN.md").write_text(testa_en + tab("en") + "\n", encoding="utf-8")
print("scritti")
