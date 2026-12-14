# Continuazione: firma delle camere e larghezza radar

5 settembre 2026. Continuazione richiesta dall'utente dopo il precedente
checkpoint. Non sono stati cambiati i vecchi cubi, gli operatori o le
coordinate per inseguire una figura favorevole. Sono state affrontate due
obiezioni concrete alla nostra prova, non svolta una nuova ricerca 3D.

## La correzione favorevole agli autori

Il criterio dell'ultima calibrazione cercava potenza media maggiore dentro
Re e Regina. Non e l'unica firma descritta dagli autori: il libro associa
l'imbocco della Grande Galleria a un calo del segnale e definisce la
grandezza visualizzata come modulo. A Spoleto viene descritta una galleria
di Mosul come blu/buia. Le fonti e i riferimenti precisi sono nel
[rapporto dedicato](firma_cavita/RAPPORTO_FONTI.md).

Abbiamo quindi congelato, prima di nuovi punteggi, un solo criterio:
media del modulo nel guscio / media del modulo dentro la camera. Il
punteggio congiunto e il minore dei rapporti di Re e Regina. Nove frequenze
e 31 offset globali restano quelli precedenti; anche ciascuna delle 24
coppie traslate riceve il proprio fit sulla 1004. Sulla 0916 ciascuna coppia
mantiene la propria selezione, senza riaccordatura. Tutte e quattro le
varianti vengono riportate, non solo quella piu favorevole.

**Nessuna variante supera lo screening congiunto**, ne sulla prima data
ne sulla seconda. Anche senza invocare la soglia euristica 2, i controlli
traslati ottengono sempre un punteggio maggiore delle posizioni Re/Regina.
La soglia e la classifica non sono livelli di significativita statistica.
Le aree traslate non sono certificate vuote.

Il risultato apparentemente piu favorevole riguarda la Regina nella
variante elevazionale positiva: rapporto 3.363 sulla 1004 e 2.578 sulla
0916. Tuttavia il box attraversa il piano z=0, che il nostro operatore
annulla per costruzione. Il Re, nello stesso ramo, vale soltanto 1.198 e
1.050. Non abbiamo isolato una camera: la fascia scura interessa molte
altre posizioni alla stessa quota. Il rapporto registra questo problema
geometrico senza modificare a posteriori la selezione.

I [risultati completi](firma_cavita/RAPPORTO.md) includono tutti i controlli
e l'intersezione col piano nullo. Sei test sintetici superati; la verifica
indipendente ha ricontrollato 132 file, 200 selezioni e 48 contrasti, con
errore massimo dei contrasti 2.22e-16. Sono controlli del calcolo, non
accuratezza fisica del sensore. I cubi restano quelli delle strisce 1024.

## Immagini Reali, Non Rilevamenti

Le nuove figure usano il modulo dei cubi reali, non rumore sintetico o
immagini generate. Sezione E=5 m, N=-30..50 m, quota sopra il basamento
ipotizzato 0..80 m. Stessa scala assoluta fra le due date, normalizzata
al percentile 99 dell'intera sezione 1004. Nessun nuovo filtro, maschera
di camere o smoothing; l'interpolazione serve solo alla proiezione sulla
griglia. Il passo grafico 0.25 m non e risoluzione dimostrata.

- [Elevazionale, segno positivo](figure_deficit/DEFICIT_slant_plane_elevation_plus.png).
- [Elevazionale, segno negativo](figure_deficit/DEFICIT_slant_plane_elevation_minus.png).
- [Norma baseline, segno positivo](figure_deficit/DEFICIT_los_perpendicular_baseline_norm_plus.png).
- [Norma baseline, segno negativo](figure_deficit/DEFICIT_los_perpendicular_baseline_norm_minus.png).

Il tratteggio indica posizioni note, non trovate dal programma. Il piano
nullo e segnalato quando attraversa la sezione. Grigio significa fuori
copertura. I campi numerici delle figure sono conservati negli NPZ;
808 campioni grafici sono stati verificati con interpolazione indipendente.

## Il Controllo A Larghezza Completa

Nuovo elaboratore FFT2 a blocchi: mantiene tutta la larghezza del raster
Capella fino all'ultima trasformata inversa. Non carica simultaneamente
tutti i grandi array in memoria di lavoro; controlla una riserva stimata
di 15 GiB di memoria disponibile e usa al massimo due worker. Checkpoint e
hash dei blocchi permettono la ripresa e rifiutano dati modificati.

Si confrontano sei finestre di meta apertura e tre coppie adiacenti per
data/segno, sulla stessa ROI e con le stesse 2501 patch. Nessun fit di
guadagno, riallineamento o scarto selettivo. Il taper e applicato al raster
intero: la prova riguarda insieme ritaglio e apodizzazione, non attribuisce
tutte le differenze al solo ritaglio.

Undici test numerici sono passati, inclusa l'equivalenza con FFT2/IFFT2
complete su piccoli TIFF complessi, padding e coordinate non nulle,
interruzione/ripresa bit-identica e rilevamento di blocchi corrotti.
I round trip sui dati reali hanno errori relativi complessi 3.883e-7
(1004) e 3.724e-7 (0916): il nuovo elaboratore ricostruisce correttamente
la sorgente ritagliata e apodizzata entro l'arrotondamento numerico.

Entrambe le date sono complete. Gli shift cambiano circa 7-15% rispetto
alle strip1024 e 5-9% rispetto alle strip2048, pur con differenze delle
immagini inferiori all'1%. Questo quantifica un limite del nostro input,
non un errore fisico misurato del satellite. Il dettaglio con tutte le
componenti e nel [rapporto full-range](capella_fullrange/RAPPORTO.md).
Risultati e verifiche indipendenti sono conservati per entrambe le date.

Questo NON e ancora il ricalcolo completo dei 513 look e dell'inversione
delle camere a larghezza piena. Il confronto circoscritto quantifica un
limite del precedente input e lascia disponibili gli spettri interi per
un'eventuale catena completa; non recupera i campioni radar originali.

## Che Cosa Si Puo Concludere

Abbiamo corretto una nostra scelta troppo restrittiva della firma e
migliorato il controllo del trattamento dei dati. Non abbiamo validato
le camere note e non e stata avviata una ricerca scientificamente
validata degli otto pozzi di 648 m sotto Chefren.

La migliore obiezione di un ingegnere dalla loro parte resta concreta:
il nostro h e una realizzazione condizionale, non la copia certificata
del loro programma; inoltre una patch fortemente correlata non e
necessariamente una cella con un solo scatterer, condizione indicata nel
paper. Il deficit medio del box e ancora una nostra generalizzazione
delle indicazioni qualitative, non una legge fisica fornita dagli autori.

Questa obiezione impedisce di chiamare gli esiti negativi una confutazione
universale. Non trasforma pero i loro disegni in una misura verificata.
Restano da dimostrare il legame fisico cavita-campo vibratorio-osservabile
radar, la localizzazione in profondita e il trasferimento a bersagli
non usati per calibrare. Blu da solo non significa vuoto.

Il passo tecnico aperto e propagare un input strumentalmente controllato
all'intera serie temporale e verificare le condizioni delle celle radar,
non continuare ad aggiungere firme finche una figura assomiglia a una
camera. Anche un futuro successo dentro Cheope non autorizzerebbe da
solo l'estrapolazione a 648 m sotto un'altra piramide.
