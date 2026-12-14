# Banco con coppie a 2 Hz e passo di 1 Hz sulla linea GCF5-GCF6, esito (4 dicembre 2026)

Seyfzadeh ha chiesto di vedere la stessa immagine del 3 dicembre con 1 solo cambio nel banco, coppie a 2 Hz spostate di 1 Hz, quindi sovrapposte a metà, con i filtri aperti. Ho tenuto gli stessi 3.361 look e ho accoppiato ogni look con il secondo dopo di lui, 3.359 coppie. Il resto è quello del 3 dicembre. Protocollo e previsioni sono in `PROTOCOLLO.md`, sigillati alle 2026-12-04T07:06:43Z prima del lancio (`SIGILLO.txt`). Con lo scarto a 1 Hz il codice ridà il tracking del 3 dicembre sulle coppie 1000-1111, con differenza massima di 9e-16 pixel.

## In breve
L'immagine resta vicina a quella del 3 dicembre. Sul banco centrale, con le parallele a 5 m, le 2 mappe concordano a 0,88, e la mappa nuova somiglia alla figura di Seyfzadeh come prima, 0,59 contro 0,60. I punteggi sono circa 1,6 volte più alti, quindi sulla scala di colore del 3 dicembre la mappa nuova appare più chiara e il pannello della differenza è quasi tutto positivo. Sul banco centrale lo spostamento in range a 2 Hz è la somma dei 2 spostamenti vicini a 1 Hz (0,9997), in azimut la correlazione è 0,69. Nessuna delle 3 previsioni sigillate ha tenuto per intero. La prima ha tenuto solo in range, la seconda ha dato 0,88 dove avevo scritto sopra 0,9, la terza è fallita su 2 statistiche. Con le parallele a 5 m e le 2 componenti la striscia P131-143 passa da 5 a 42 finestre su 136, e la variante che il 3 dicembre passava sul banco centrale, i miei fianchi con le 2 componenti, ora dà 9 su 230. Nella fetta a meno 19.750 Hz con i miei fianchi il test dei 3 livelli insieme dà ancora 0 su 230.

Aggiunto dopo il lancio, fuori dal protocollo. Con i miei fianchi le 2 mappe concordano a 0,97. In solo range, con le parallele a 5 m, concordano a 0,96 e la striscia resta a 3 finestre su 136. Con i miei fianchi in solo range, un'altra delle 40 varianti, il banco centrale va da 7 a 4 su 230 e passa. Il controllo a nord è stato rifatto solo sul banco centrale. La regola su P131 del 3 dicembre (40 varianti, controlli e rumore nella fetta) non è stata rifatta con questo banco.

## 1. Somma degli spostamenti

Correlazione di Pearson lungo le 3.359 coppie fra lo spostamento a 2 Hz e la somma dei 2 spostamenti vicini a 1 Hz, riquadro centrale, per ognuna delle 149 posizioni. Mediana, minimo e massimo fra le posizioni. L'ultima colonna è il rapporto fra lo scarto quadratico medio a 2 Hz e quello a 1 Hz.

| serie | componente | mediana | minimo | massimo | rapporto RMS |
|---|---|---|---|---|---|
| linea vera, banco centrale | range | 0,9997 | 0,9992 | 0,9998 | 1,64 |
| linea vera, banco centrale | azimut | 0,6887 | 0,6463 | 0,7853 | 2,17 |
| controllo 138 m a nord, banco centrale | range | 0,9997 | 0,9995 | 0,9998 | 1,66 |
| controllo 138 m a nord, banco centrale | azimut | 0,7153 | 0,6340 | 0,7736 | 2,11 |
| linea vera, fetta a meno 19.750 Hz | range | 0,9997 | 0,9989 | 0,9998 | 1,64 |
| linea vera, fetta a meno 19.750 Hz | azimut | 0,6720 | 0,5777 | 0,7932 | 2,46 |
| linea vera, fetta a più 19.750 Hz | range | 0,9997 | 0,9982 | 0,9998 | 1,66 |
| linea vera, fetta a più 19.750 Hz | azimut | 0,6429 | 0,5803 | 0,8418 | 2,52 |

## 2. Mappa a 2 Hz contro mappa del 3 dicembre

Spearman su tutte le celle, finestra 1.990, filtri aperti, 2 componenti. La penultima colonna è la mediana del rapporto fra i punteggi, cella per cella, fra 0 e 100 m. Il protocollo nomina solo le parallele a 5 m. Le righe con i miei fianchi e l'ultima colonna, lo Spearman fra 0 e 100 m delle mappe di solo range, sono aggiunte dopo il lancio.

| serie | fianchi | 0-100 m | 8-100 m | normalizzate per quota | rapporto dei punteggi | solo range, 0-100 m |
|---|---|---|---|---|---|---|
| linea vera, banco centrale | parallele a 5 m | 0,88 | 0,89 | 0,87 | 1,58 | 0,96 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | 0,97 | 0,97 | 0,97 | 1,71 | 0,99 |
| controllo 138 m a nord, banco centrale | parallele a 5 m | 0,89 | 0,89 | 0,88 | 1,55 | 0,95 |
| controllo 138 m a nord, banco centrale | miei fianchi del 1 dicembre | 0,96 | 0,96 | 0,95 | 1,80 | 0,98 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | 0,91 | 0,92 | 0,90 | 1,65 | 0,94 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | 0,97 | 0,98 | 0,96 | 1,69 | 0,98 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | 0,93 | 0,93 | 0,92 | 1,51 | 0,97 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | 0,97 | 0,97 | 0,97 | 1,62 | 0,98 |

## 3. Contro la figura X50 di Seyfzadeh del 25 novembre

Spearman fra 8 e 100 m, banco centrale, e quanti scorrimenti lungo la linea fanno uguale o meglio.

| mappa | fianchi | Spearman | scorrimenti uguali o migliori | massimo degli scorrimenti |
|---|---|---|---|---|
| 2 Hz | parallele a 5 m | 0,59 | 0 su 133 | 0,12 |
| 3 dicembre, 1 Hz | parallele a 5 m | 0,60 | 0 su 133 | 0,13 |
| 2 Hz | miei fianchi del 1 dicembre | 0,36 | 0 su 133 | 0,15 |
| 3 dicembre, 1 Hz | miei fianchi del 1 dicembre | 0,37 | 0 su 133 | 0,15 |

## 4. La sagoma dei 3 livelli come disegnata sulla figura X50 (sagoma A)

Posizione è il numero di finestre di 13 posizioni che fanno uguale o meglio della striscia P131-143 fra 0 e 35 m. Quota è il numero di traslazioni in quota che fanno uguale o meglio, il limite è 5 su 230. Fra parentesi il 3 dicembre. Le righe di solo range e la colonna dei livelli sono aggiunte dopo il lancio.

| serie | fianchi | componenti | posizione su 136 | quota su 230 | livelli 1, 2, 3 |
|---|---|---|---|---|---|
| linea vera, banco centrale | parallele a 5 m | 2 | 42 (5) | 63 (57) | 0,81, 0,53, 0,36 (0,83, 0,63, 0,50) |
| linea vera, banco centrale | parallele a 5 m | solo range | 3 (3) | 75 (81) | 0,71, 0,66, 0,51 (0,62, 0,67, 0,52) |
| linea vera, banco centrale | miei fianchi del 1 dicembre | 2 | 45 (35) | 9 (4) | 0,93, 0,61, 0,36 (0,91, 0,63, 0,39) |
| linea vera, banco centrale | miei fianchi del 1 dicembre | solo range | 40 (37) | 4 (7) | 0,94, 0,62, 0,36 (0,90, 0,62, 0,37) |
| controllo 138 m a nord, banco centrale | parallele a 5 m | 2 | 33 (33) | 79 (95) | 0,46, 0,74, 0,59 (0,51, 0,77, 0,50) |
| controllo 138 m a nord, banco centrale | parallele a 5 m | solo range | 56 (45) | 123 (112) | 0,49, 0,65, 0,46 (0,54, 0,68, 0,48) |
| controllo 138 m a nord, banco centrale | miei fianchi del 1 dicembre | 2 | 41 (38) | 81 (99) | 0,71, 0,59, 0,50 (0,69, 0,59, 0,49) |
| controllo 138 m a nord, banco centrale | miei fianchi del 1 dicembre | solo range | 47 (43) | 96 (98) | 0,71, 0,56, 0,46 (0,70, 0,57, 0,48) |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | 2 | 70 (55) | 16 (28) | 0,61, 0,58, 0,49 (0,57, 0,62, 0,50) |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | solo range | 53 (57) | 13 (25) | 0,70, 0,64, 0,50 (0,60, 0,64, 0,51) |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | 2 | 12 (8) | 0 (0) | 0,74, 0,67, 0,65 (0,75, 0,70, 0,67) |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | solo range | 8 (8) | 0 (0) | 0,77, 0,71, 0,67 (0,74, 0,71, 0,67) |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | 2 | 26 (21) | 82 (95) | 0,58, 0,51, 0,71 (0,56, 0,56, 0,73) |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | solo range | 29 (27) | 77 (91) | 0,59, 0,54, 0,68 (0,56, 0,55, 0,71) |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | 2 | 71 (74) | 152 (145) | 0,41, 0,38, 0,59 (0,42, 0,40, 0,58) |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | solo range | 78 (76) | 151 (145) | 0,42, 0,37, 0,56 (0,41, 0,40, 0,56) |
