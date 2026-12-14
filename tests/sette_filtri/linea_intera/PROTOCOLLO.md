# Prova sulla linea GCF5-GCF6 di Seyfzadeh con i filtri aperti (3 dicembre 2026)

Scritto e sigillato prima di calcolare qualunque cosa sulle sue 149 posizioni e sulle linee di controllo.
Impronte e ora in `SIGILLO_1.sha256` e `SIGILLO_1_UTC.txt`.

## 1. Cosa ha chiesto
Messaggio del 3 dicembre 2026, 14:05 UTC (`../43_manu_20261203/manu_risposta_20261203_1405.txt`).
- Far girare tutta la linea come l'ha fatta lui, per vedere se il procedimento di base dà un segnale riconoscibile dei 3 livelli alti del pozzo di Osiride, per forma, per posizione, per quota o per tutte e 3.
- Tutti i filtri aperti.
- Lui usa anche una linea di controllo negativa sul limite nord della cava di Cheope, il triangolo fra la rampa e la strada che scende verso la Sfinge.
- Lavorare solo su 3 moduli, cioè registrazione, correzione dei fianchi e fuoco in profondità.

## 2. Cosa so già e cosa no
- Ho visto la sua figura X50 del 25 novembre (fig. 07, "Range Only, Native grid") e l'ho misurata il 26 novembre (`../35_risposta_seyfzadeh_20261126/ESITO.md`). Lì la colonna P131-143 è la finestra da 13 posizioni più luminosa fra 0 e 35 m, e la sagoma a 3 livelli non dipende dalla quota (88 traslazioni in quota su 140 fanno uguale o meglio).
- Il 1 dicembre ho lavorato su 3 linee mie parallele al range, che passano da 3 a 11 m a nord della sua, e su 2 linee di controllo mie. Su quelle 5 linee la mappa segue la luminosità di lato dell'immagine con una correlazione di Spearman fra 0,145 e 0,316 a finestra 1.990 (`../42_sette_filtri_20261201/esiti/TABELLE_A1.md`).
- Sulle sue 149 posizioni e sulle 2 linee di controllo di questa prova non ho calcolato niente. Il codice è stato provato solo su una linea finta, 3.300 pixel di azimut a nord della sua, con 24 coppie, in una cartella di scarto.
- Ho guardato l'ampiezza dell'immagine per collocare la linea di controllo (`fig/slc_scelta_controllo.png`, `fig/slc_zoom_controllo.png`). La mappa di luminosità di lato lungo la sua linea non l'ho ancora calcolata. Si calcola dopo questo sigillo e si sigilla a sua volta prima del tracking (sezione 9).
- Non conosco K, finestra e disposizione dei fianchi della sua figura X50. Non conosco i pixel della sua linea di controllo.

## 3. Dati e banco
- ICEYE X50, prodotto 4806740, righe del TIFF da 12.800 a 14.335 (range) per tutte le 76.182 colonne (azimut). Passi 0,065632 m in azimut e 0,09762 m in range.
- Banco primario K = 3.360 coppie, maschere rettangolari da 1.772,85 Hz, R e O a 1 Hz, passo 1 Hz, O riusato come R successivo, niente deramp, centro del banco a 0 Hz. Sono i valori che ha dichiarato per la scansione 3 di Osiride. Scelta mia.
- Banco secondario K = 295, finestra 175 (i valori della sua scansione 1).
- Registrazione complessa su 128 x 128 a passo 0,01 pixel, poi sul nucleo 24 x 32 a passo 0,0001. È il codice del 1 dicembre, importato senza modifiche (`prog/traccia_linea.py` importa `bordi`, `spettro_1hz`, `blocco` da `../42_sette_filtri_20261201/traccia.py`).

## 4. Posizioni
- 149 posizioni, da P0 a P148, 1 per metro a partire da GCF5. Pixel = i suoi pixel degli estremi interpolati in linea retta e arrotondati. GCF5 azimut 40.164 e range 14.140, GCF6 azimut 40.359 e range 13.381, lunghezza 147,685 m.
- La nostra proiezione degli stessi punti (quote ellissoidiche 75,855 e 61,905 m interpolate) cade entro 0,18 pixel in azimut e 0,48 in range dai suoi (`prog/geometria.py`).
- Linea di controllo C1 = la stessa linea traslata di 2.100 pixel di azimut verso nord (138 m), fra la strada e l'orlo della cava. È la mia lettura della sua descrizione, i suoi pixel non li ho.
- Linea di controllo C2 = la stessa linea traslata di 1.300 pixel di azimut verso nord (85 m), su terreno aperto dentro il triangolo.
- Tutti i 487 riquadri di ogni linea stanno dentro la striscia che ho in locale.

## 5. Correzione dei fianchi
Si salvano gli spostamenti grezzi di tutti i riquadri e le correzioni si applicano dopo, così ogni variante parte dagli stessi dati.
- **F1, primaria.** La sua disposizione come l'ha descritta a Dan per X50. 10 riquadri 128 x 128 per lato su 2 parallele alla linea a 5 m al suolo (76 pixel di azimut e da 2 a 3 di range), distribuiti da P0 a P148. Per ogni coppia la mediana geometrica dei 10 vettori di ogni lato, poi la media dei 2 lati. 1 vettore C(k) per coppia, sottratto a tutte le posizioni. Poi la conversione in metri.
- F1m. Come F1 con la media aritmetica dei 10 vettori al posto della mediana geometrica (lui scrive "geometrically averaged" e "geometric mean", la mediana geometrica è quella che usava la replica della v1.9).
- F2. Come F1 con le 2 parallele a 42 pixel di azimut.
- F3. La nostra del 1 dicembre. Fianchi a 40 pixel di azimut per ogni posizione, mediana geometrica di 3 posizioni vicine per lato, media dei 2 lati.
- F0. Nessuna correzione.

## 6. Fuoco e mappa
- Fuoco lineare, kz(k) = meno 2 pi k dt / s, con k contato dal centro del banco, dt = T/B, s = lambda r sin theta / (2 v perp) al look centrale, lambda 0,0807 m. Sulla sua linea 1 pixel di azimut vale 0,1003 m di profondità. È il nostro fuoco, cumulativo dal centro del banco. Il suo è incrementale e la formula coi numeri non l'ho.
- Fit con coseno e seno senza intercetta sulle 2 componenti, R quadro aggiustato (n = 2W, p = 4), su ogni finestra di W coppie consecutive. Quote da 0,25 a 149,75 m a passo 0,5.
- Finestra primaria W = 1.990 (scansione 3, scelta mia). Sensibilità a 1.300, 2.500 e 3.360.
- **Mappa a filtri aperti** = per ogni posizione e quota, il punteggio più alto fra tutte le finestre, con lo zero come minimo. Nessuna soglia sul rapporto b/a, persistenza 1, vicini 1, partenza libera, modi liberi, tutto il banco.
- Varianti. Soglia b/a sopra 0,10 (il suo minimo). Solo la componente in range (la sua figura X50 è "range only").
- **Mappa normalizzata** = ogni cella diventa il suo rango percentile fra le 149 posizioni alla stessa quota. Toglie le fasce che corrono su tutta la linea e rende confrontabili le quote. Le statistiche della sagoma si calcolano sulla mappa normalizzata. La versione senza normalizzazione va in sensibilità.

## 7. Le 2 letture e come si misurano
### 7.1 Lettura sua. I 3 livelli del pozzo si riconoscono
Sagoma A, primaria, come l'ha disegnata lui sulla figura X50. Livello 1 da P137 a P143 fra 5,3 e 8,2 m. Livello 2 da P134 a P143 fra 19,3 e 22,1 m. Livello 3 da P131 a P143 fra 28,2 e 33,5 m.
Sagoma B, come disegnata sulle figure X33 (9,4-11,9, 23,2-26,0, 32,4-34,7 m). Sagoma C, il modello con le quote dal pavimento del passaggio (6,97-9,62, 20,75-23,55, 29,77-34,27 m, livello 2 fino a P144, livello 3 fino a P142). B e C in sensibilità.

Valore della sagoma = media delle 3 medie di livello. Si confronta con la stessa sagoma traslata.
- **Quota** (primaria). La sagoma al suo posto contro la stessa sagoma traslata solo in quota, da 5 m più su a 115 m più giù a passi di 0,5 m, escluse le traslazioni sotto i 3 m. 230 confronti.
- **Quota a posizione libera** (primaria). Lui scrive che la posizione sopra il vuoto conta meno della forma e delle quote. Quindi il massimo lungo la linea della sagoma alle quote giuste (137 posizioni) contro il massimo lungo la linea alle quote traslate. 230 confronti.
- Posizione. La colonna P131-143 fra 0 e 35 m contro le altre 136 finestre da 13 posizioni.
- 2 dimensioni. La sagoma al suo posto contro tutte le traslazioni in posizione e in quota non vicine (32.885).

Riconosciuta = meno del 2,5% dei confronti fa uguale o meglio, in almeno 1 delle 2 statistiche primarie. Con 2 statistiche il rischio di un falso riconoscimento è intorno al 5%. Su 200 mappe casuali lisciate il criterio ne ha riconosciute 16. Una sagoma piantata a 3 deviazioni standard viene riconosciuta 30 volte su 30 al suo posto e 28 su 30 spostata di 20 posizioni.

### 7.2 Lettura mia. La mappa è l'immagine dei riflettori di lato
Luminosità di lato L = per ogni posizione e quota z, la potenza dell'immagine sulle 32 colonne di range del nucleo, a z / 0,1003 pixel di azimut dalla posizione, sommata sui 2 lati e lisciata su PRF / W pixel. È la funzione della prova A1 del 1 dicembre (`prova_A.luminosita`), importata senza modifiche. Dipende solo dall'ampiezza dell'immagine.
- **Correlazione** (primaria). Spearman fra la mappa a filtri aperti e L sulle celle da 8 m in giù, con la scala kappa = 1. Si confronta con la stessa correlazione dopo aver fatto scorrere L lungo la linea di almeno 8 posizioni (134 scorrimenti) e con L presa 200 e 400 colonne di range più in qua.
- Scala. La stessa correlazione con kappa da 0,5 a 2,0. Se la mappa è l'immagine di lato il massimo cade a kappa fra 0,9 e 1,1.
- Confermata = meno del 5% degli scorrimenti fa uguale o meglio e il massimo cade fra 0,9 e 1,1.

### 7.3 Se valgono tutte e 2
- La sagoma si misura anche sulla sola L (cosa prevede la luminosità di lato per i 3 livelli) e sul residuo, cioè la mappa normalizzata meno la parte che la retta ai minimi quadrati attribuisce a L normalizzata.

## 8. Controlli
- Coppie mescolate (seme 1901) e rumore a moduli conservati (seme 4) sulla linea vera. Le 2 metà dello spettro (centri a più e meno 19.750 Hz). Le 2 linee di controllo C1 e C2 con la sagoma alle stesse posizioni e quote.
- Confronto con la sua figura 07 riletta dai colori (148 posizioni, da 0 a 100 m). Spearman fra la nostra mappa e la sua, e fra la sua e L con kappa da 0,5 a 2,0, con gli stessi scorrimenti. Questo confronto non è cieco perché la sua figura la conosco.
- Esplorativa, non decide niente. La sagoma con le quote moltiplicate per un fattore da 0,5 a 2,0, per vedere se un fuoco con un'altra scala la farebbe comparire.

## 9. Ordine dei passi
1. Sigillo 1 su questo file e sul codice (ora).
2. `analisi.py L` calcola la luminosità di lato sulle 3 linee. Scrivo `PREVISIONE_L.md` con quello che L prevede per la sagoma e per le zone accese. Sigillo 2 sul file di L e sulla previsione.
3. Tracking. K = 3.360 sulla linea vera (reale, rumore, 2 metà), su C1 e su C2. K = 295 sulla linea vera (reale, rumore), su C1 e su C2.
4. `analisi.py mappe`, `analisi.py statistiche`, figure (scala di colore dai percentili 2 e 99,5 della mappa della linea vera, la stessa per i controlli).
5. Revisore avversario, poi revisione indipendente, poi la bozza della risposta.

## 10. Regola di lettura, fissata ora
Mappa che decide = linea vera, fianchi F1, 2 componenti, W = 1.990, filtri aperti, normalizzata, sagoma A.
1. **I 3 livelli si riconoscono** se la sagoma è riconosciuta (7.1).
2. **Non li produce il procedimento** se la stessa statistica non è riconosciuta sulle coppie mescolate e sul rumore, e nelle 2 metà dello spettro meno del 20% dei confronti fa uguale o meglio.
3. **Non vengono dai riflettori di lato** se la stessa statistica resta riconosciuta sul residuo e non è riconosciuta sulla sola L.

Esiti possibili e come li scrivo.
- 1, 2 e 3 veri. Sulla sua linea i 3 livelli si vedono e la luminosità di lato non li spiega. Lo scrivo così, ed è un risultato contro la mia lettura su questa linea.
- 1 e 2 veri, 3 falso. Si vedono, e li prevede anche la sola ampiezza dell'immagine.
- 1 vero, 2 falso. La sagoma esce anche senza segnale o non si ripete nelle 2 metà.
- 1 falso. Con i filtri aperti i 3 livelli non si riconoscono, né al loro posto né altrove lungo la linea.
In ogni caso riporto a parte l'esito di 7.2 e i numeri delle linee di controllo. Una sagoma riconosciuta su C1 o su C2 conta come falso riconoscimento del criterio.

Tutto il resto è sensibilità e si riporta per intero, qualunque cosa dica. Fianchi F1m, F2, F3, F0. Solo range. W 1.300, 2.500, 3.360. Soglia b/a 0,10. Senza normalizzazione. Sagome B e C. K = 295 con W = 175.

## 11. Cosa mi aspetto
- Correlazione con la luminosità di lato a kappa 1 fra 0,10 e 0,40, con meno del 5% degli scorrimenti uguali o migliori e il massimo fra 0,9 e 1,1.
- Sagoma A non riconosciuta in nessuna delle 2 statistiche primarie.
- Sulla colonna P131-143 non faccio previsioni prima di aver visto L. La scrivo nel passo 2.

## 12. Limiti
- La disposizione dei fianchi sulla sua linea non è pubblica. F1 è la mia lettura di quello che ha scritto a Dan.
- Il fuoco è il nostro. Se il suo ha un'altra forma, e non solo un'altra scala, questa prova non lo riproduce.
- K e finestra della sua figura X50 non li ha dati.
- C1 è la mia lettura della sua linea di controllo.
- La sua figura 07 è letta dai colori.
- Un esito negativo su questa linea dice che la nostra replica non mostra i 3 livelli dove li ha disegnati. Non dice che sotto non c'è niente.
