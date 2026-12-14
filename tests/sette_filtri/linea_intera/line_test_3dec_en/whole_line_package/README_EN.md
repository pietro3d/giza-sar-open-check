# Seyfzadeh's whole line GCF5-GCF6 with the gates open, ICEYE X50 (3 December 2026)

Everything in this package was produced on 3 December 2026. The protocol and the predictions were hashed before the tracking, and the hashes are here so that anyone can check that the files were not changed afterwards. A third seal covers a check added in the evening, with its reading rule written before the run.

## Timeline (UTC)
- 14:05 Seyfzadeh's message asking for the whole line, gates open.
- 18:02:12 seal 1, protocol and code (`SIGILLO_1.sha256`).
- 18:05:22 seal 2, prediction from the image amplitude alone (`SIGILLO_2.sha256`).
- 18:05:40 to 18:55:22 tracking, 10 runs.
- After 19:05 the statistics, then the checks added after seeing the results (section 7 of the result).
- In the evening an adversarial review of the result, then a second round on the draft of the reply, by the same reviewer and by an independent review. Their corrections are in the result, and the 7 earlier versions of the Italian file are in the package (`ESITO.v1_prima_dei_revisori.md`, `ESITO.v2_prima_delle_correzioni_del_revisore.md`, `ESITO.v3_prima_del_secondo_giro.md`, `ESITO.v4_prima_del_terzo_giro.md`, `ESITO.v5_prima_del_quarto_giro.md`, `ESITO.v6_prima_del_quinto_giro.md`, `ESITO.v7_prima_del_sesto_controllo.md`). `prog/addendum_dopo6.py` redoes the counts of the second round.
- 20:21:08 seal 3, addendum 3 (`SIGILLO_3.sha256`). It covers the reading rule, the 2 new programs, the launcher and the reference numbers for a check decided after seeing the results. The bank at minus 19,750 Hz, the one where the 3 levels pass, run on the 2 control lines and on noise.
- 20:21:13 to 20:45:46 the 3 trackings, the 120 maps and the statistics of addendum 3 (section 7.12 of the result).
- After 20:46 a third round of review on addendum 3, by the same 2 reviewers, and the counts they asked for or pointed to (`prog/addendum_dopo7.py` to `addendum_dopo11.py`). These are not sealed. The main one applies the sealed measure J of addendum 3, unchanged, at every start along each line and not only at the fixed position.
- In the fourth round of review, on the final text, by the same 2 reviewers, `prog/addendum_dopo12.py` repeats the reviewers' counts with the code of the test and adds follow-up checks, also not sealed. J counted on the 8 variants with flanks F3 alone, the starts matched across the 2 banks, a window centred on the fixed position, and the passes with the side brightness taken out. A fifth round and a short sixth check covered only the sentences changed after the fourth, and the count of the passes that stay with the side brightness taken out.

## What to read first
1. `RESULT_EN.md`, the result (translation of `44_linea_manu_20261203/ESITO.md`).
2. `PROTOCOL_EN.md` and `PREDICTION_L_EN.md`, translations of the 2 sealed files `PROTOCOLLO.md` and `PREVISIONE_L.md`. The Italian files are the hashed ones. `ADDENDUM_3_EN.md` is the translation of `ADDENDUM_3_FETTA_MENO.md`, its numbers are in `esiti/ADDENDUM_3_FETTA_K3360.json`.
3. `44_linea_manu_20261203/esiti/TABELLE_K3360.md`, all tables for the bank of 3,360 pairs. `TABELLE_K295.md` for the bank of 295.
4. Figures in `44_linea_manu_20261203/fig/`. `linea_manu_K3360_en.png` is my map, the amplitude prediction, Seyfzadeh's figure read back from its colours and control line C1. `normalizzate_K3360_en.png` has the 3 lines with their amplitude prediction below. `controlli_K3360_en.png` has shuffled pairs and noise. `tre_fette_K3360_en.png`, added afterwards, has the maps of the 3 disjoint slices of the spectrum with flanks F1 and F3. `addendum3_K3360_en.png` has the bank at minus 19,750 Hz on the true line, on the 2 control lines and on noise, with flanks F3 and F1. `J_lungo_la_linea_K3360_en.png` has the measure J of addendum 3 at every start along the line, for the 9 series.

## Checking the seals
From the folder that contains `44_linea_manu_20261203/`, `42_sette_filtri_20261201/` and `35_risposta_seyfzadeh_20261126/`:

    sha256sum -c 44_linea_manu_20261203/SIGILLO_1.sha256
    sha256sum -c 44_linea_manu_20261203/SIGILLO_2.sha256
    sha256sum -c 44_linea_manu_20261203/SIGILLO_3.sha256

6 files of the seals are not in the package and will be reported as missing. `esiti/L_K3360.npz` (89 MB) and `esiti/L_K295.npz` (44 MB) are the side brightness arrays, recomputed from the SLC by `prog/analisi.py L`. `filo_intero_20261203.txt` and `43_manu_20261203/manu_risposta_20261203_1405.txt` are copies of the public YouTube thread, which I do not republish here. `42_sette_filtri_20261201/lib/finestre.so` is a compiled library, built from `42_sette_filtri_20261201/finestre_native.cpp`, which is in the package. `prog/lancia_addendum3.sh` is the launcher of addendum 3, a shell script with the folder paths of my machine. It runs `traccia_controlli_fetta.py` for the 3 new series with K = 3,360 and 28 processes, then `addendum_fetta.py mappe 8`, then `addendum_fetta.py statistiche`, and writes the start and end times. I send any of them on request.

## Raw vectors for a module by module comparison
`44_linea_manu_20261203/vettori/` holds, for positions P0, P74, P131, P137, P142 and P148 at K = 3,360, 1 CSV with 1 row per pair. Columns are the pair number, the centre of the R and O masks in Hz, the raw displacement Y in azimuth and range pixels, the match quality, the flank correction C(k) of layout F1 in pixels, and the corrected displacement q in metres. `placement_pixels.csv` has the pixel of every position, `flank_patches_pixels.csv` those of the 20 flank patches.

## Words in the Italian tables
- sagoma = the 3-level shape. A as drawn on the X50 figure, B as drawn on the X33 figures, C from the model.
- quota = depth statistic. quota a posizione libera = depth with free position. colonna = column P131-143 between 0 and 35 m. 2 dimensioni = shifts in position and depth.
- "57 su 230" = 57 of 230 comparisons do as well or better than the shape in its place.
- riconosciuta = recognized, fewer than 2.5% of the comparisons in at least 1 of the 2 primary statistics.
- linea vera = Seyfzadeh's line. mescolato = shuffled pairs. rumore = noise scene with the same spectral moduli. prima and seconda = the banks centred at plus 19,750 Hz and minus 19,750 Hz. C1 and C2 = the line moved 138 m and 85 m north.
- fianchi = flanks. F1 is my reading of the layout he described for another line of the X50 scene (10 patches per side on 2 parallels 5 m away, geometric median per side), F1m the same with the arithmetic mean, F2 with the parallels at 42 azimuth pixels, F3 mine of 1 December, F0 none.
- ar = azimuth and range together. r = range only. aperta = open gates. ba10 = with b/a above 0.10.
- luminosità di lato, or L = side brightness, the amplitude prediction. kappa = the scale factor between azimuth offset and depth, 1 is the nominal one.
- scorrimenti = circular shifts of L along the line. "0 su 134" = none of the 134 shifts gives a correlation as high.
- In addendum 3, J = the number of the 40 open-gate variants in which shape A passes the depth statistic at the fixed position with all 3 levels at 0.60 or more. congiunta = that joint condition. partenza = a start, the position where level 3 begins when the shape is moved along the line (P131 is the fixed one). scatta lungo la linea = the starting positions of 137 at which the depth statistic fires when the shape is moved along the line.

## Data
ICEYE open data, Spotlight product 4806740 of 2 June 2025 over Giza. `get_x50_tiles.py` in the package of 2 December downloads the strip used here.
OpenStreetMap roads in `fig/osm_strade_20261203.json` are copyright OpenStreetMap contributors, ODbL.
