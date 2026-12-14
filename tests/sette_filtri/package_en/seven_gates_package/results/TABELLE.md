## 1. Regolazione primaria (W=1990, b/a>0.1, Track 10, P=8, S aperto, modo aperto, settore tutto)
| Livello | D pozzo | D mescolato | D rumore | D piana / piana sud | D metà 1 / 2 | posto fra le 24 traslazioni | criteri passati | esito |
|---|---|---|---|---|---|---|---|---|
| L1 | -0.00049 | -0.00006 | +0.00114 | -0.00022 / -0.00021 | -0.00001 / -0.00004 | 1 su 19 | 0 su 7 (segno, mescolato, rumore, locali, ambientali, prima, seconda no) | NEGATIVO |
| L2 | +0.00088 | -0.00015 | -0.00041 | -0.00018 / -0.00045 | -0.00016 / -0.00004 | 22 su 24 | 4 su 7 (locali, prima, seconda no) | NEGATIVO |
| L3 | +0.00016 | -0.00003 | +0.00028 | -0.00003 / +0.00190 | +0.00035 / +0.00024 | 20 su 24 | 2 su 7 (rumore, locali, ambientali, prima, seconda no) | NEGATIVO |
Celle accese alla primaria (%): {'pozzo_L1': 18.61, 'piana': 18.9, 'rumore_L1': 29.62, 'mescolato_L1': 17.89}
Datum stradale (sensibilità): {'L1': (0.00046, 'NEGATIVO'), 'L2': (-0.00017, 'NEGATIVO'), 'L3': (-0.00013, 'NEGATIVO')}
Punteggio massimo nelle mappe alla primaria: {'osiride_L1_reale_nominale': 0.0125, 'osiride_L2_reale_nominale': 0.0097, 'osiride_L3_reale_nominale': 0.0109, 'osiride_L1_reale_mescolato': 0.0058, 'osiride_L2_reale_mescolato': 0.0088, 'osiride_L3_reale_mescolato': 0.0076, 'osiride_L1_rumore_nominale': 0.011, 'osiride_L2_rumore_nominale': 0.0097, 'osiride_L3_rumore_nominale': 0.0101, 'piana_reale_nominale': 0.011, 'piana_sud_reale_nominale': 0.0161}

## 2. Le 6480 combinazioni
| Bersaglio | POSITIVO | NEGATIVO | non valutabile |
|---|---|---|---|
| L1 vero | 0 | 6480 | 0 |
| L2 vero | 0 | 6480 | 0 |
| L3 vero | 0 | 6480 | 0 |
| finto L1+110 m | 0 | 6480 | 0 |
| finto L1+50 m | 0 | 6480 | 0 |
| finto L1+70 m | 0 | 6480 | 0 |
| finto L1+90 m | 0 | 6480 | 0 |
| finto L2+110 m | 0 | 6480 | 0 |
| finto L2+50 m | 0 | 6480 | 0 |
| finto L2+70 m | 0 | 6480 | 0 |
| finto L2+90 m | 0 | 6480 | 0 |
| finto L3+110 m | 0 | 6480 | 0 |
| finto L3+50 m | 0 | 6480 | 0 |
| finto L3+70 m | 0 | 6480 | 0 |
| finto L3+90 m | 0 | 6480 | 0 |
Frazione di POSITIVI: livelli veri 0 su 19440 = 0.000% | bersagli finti 0 su 77760 = 0.000% | rapporto n.d.
Combinazioni con i 3 livelli tutti POSITIVI: 0 | di cui con al massimo 1 finto POSITIVO: 0
Dove cadono i POSITIVI dei livelli veri (livello, filtro, valore: quante combinazioni):
Criteri passati su 7, distribuzione (veri): {0: 13368, 1: 2196, 2: 1044, 3: 762, 4: 1830, 5: 240} | (finti): {0: 62614, 1: 7435, 2: 3592, 3: 2262, 4: 1560, 5: 297}

## 3. Celle accese (%) al variare di b/a, W primario, Track 10, settore tutto, S aperto, modo aperto
| b/a > | P | pozzo L1 | piana | rumore L1 | mescolato L1 |
|---|---|---|---|---|---|
| 0.10 | 1 | 55.86 | 57.38 | 69.24 | 58.73 |
| 0.10 | 8 | 18.61 | 18.90 | 29.62 | 17.89 |
| 0.20 | 1 | 36.00 | 35.38 | 39.53 | 38.18 |
| 0.20 | 8 | 3.50 | 2.75 | 2.28 | 2.65 |
| 0.30 | 1 | 19.74 | 18.49 | 17.86 | 20.70 |
| 0.30 | 8 | 0.49 | 0.22 | 0.09 | 0.08 |
| 0.40 | 1 | 9.91 | 9.22 | 7.02 | 9.86 |
| 0.40 | 8 | 0.08 | 0.00 | 0.00 | 0.00 |
| 0.50 | 1 | 4.91 | 4.74 | 2.86 | 4.39 |
| 0.50 | 8 | 0.00 | 0.00 | 0.00 | 0.00 |
| 0.60 | 1 | 2.37 | 2.30 | 1.10 | 2.01 |
| 0.60 | 8 | 0.00 | 0.00 | 0.00 | 0.00 |
Differenza massima fra pozzo, piana e rumore su tutte le combinazioni: mediana 0.33 punti, massimo 23.47; combinazioni sopra 5 punti: 468 su 6480

## 4. Segnale piantato su L2 a 62,15 m (rms del modulo dei vettori 0.411 mm)
| W | A (volte rms) | combinazioni POSITIVE su 1.080 | alla regolazione primaria: D | esito | criteri falliti |
|---|---|---|---|---|---|
| 1990 | 0 | 0 | -0.00005 | NEGATIVO | segno, locali, prima, seconda |
| 1990 | 0.25 | 386 | +0.04957 | POSITIVO | nessuno |
| 1990 | 0.5 | 376 | +0.16837 | POSITIVO | nessuno |
| 1990 | 1.0 | 388 | +0.43180 | POSITIVO | nessuno |
| 1990 | 2.0 | 388 | +0.71174 | POSITIVO | nessuno |
| 1300 | 0 | 0 | -0.00149 | NEGATIVO | segno, mescolato, rumore, locali, ambientali, prima, seconda |
| 1300 | 0.25 | 696 | +0.05407 | POSITIVO | nessuno |
| 1300 | 0.5 | 705 | +0.18018 | POSITIVO | nessuno |
| 1300 | 1.0 | 657 | +0.45352 | POSITIVO | nessuno |
| 1300 | 2.0 | 660 | +0.73197 | POSITIVO | nessuno |

## 5. Fuoco per-look alla regolazione primaria: {'L1': (-0.00046, 'NEGATIVO'), 'L2': (0.00067, 'NEGATIVO'), 'L3': (0.00017, 'NEGATIVO')}
