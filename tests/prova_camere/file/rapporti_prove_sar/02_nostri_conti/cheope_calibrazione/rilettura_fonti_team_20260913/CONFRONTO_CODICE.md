# Confronto del responsabile con il codice corrente

13 settembre 2026. Verifica statica, senza riaprire SLC, tracking o cubi.
I locatori di codice sono relativi a `03_codice/cheope_calibrazione`.
I riferimenti nuovi sono conservati in `fonti_paper`.

## Correzione sostanziale: la costruzione complessa ha una fonte

In `biondi_ships766.pdf`, articolo Remote Sensing 2019, 11, 766,
sezione 4, pagina 9, Biondi assegna gli spostamenti range e azimuth alle
componenti reale e immaginaria, rispettivamente. Il responsabile ha letto
direttamente questa pagina e la sezione 2.1 a pagina 4, non soltanto il
resoconto dell'agente. E il riferimento [49] dell'articolo Cheope.

`capella_integrazione/run_tracking.py:94` costruisce proprio
`Y = displacement[...,1] + 1j*displacement[...,0]`, cioe' range + i*azimuth.
`inversione_pubblica/tomography.py:8` espone la stessa convenzione.
La precedente descrizione come scelta *soltanto nostra* e' troppo forte:
esiste un precedente metodologico esplicito degli autori. Questo corregge
la provenienza della convenzione, non dimostra l'identita' di ogni stadio
del processore Cheope o una propagazione acustica misurata verso le camere.

Anche il tracking su immagini reali rilevate e' descritto nella fonte:
non e' corretto dedurre, dal solo uso del modulo della SLC nel tracker,
che abbiamo eliminato una fase complessa che quel metodo richiedeva di
conservare. Il modulo della SLC, il complesso degli spostamenti e il modulo
della tomografia sono tre oggetti distinti.

## Dove resta una differenza verificabile

| Stadio | Fonti | Implementazione attuale | Portata della differenza |
|---|---|---|---|
| Sottoaperture | Cheope sez. 3.1, Fig. 7; libro Fig. 20: banda azimuth parziale, master/slave traslati, range preservato | `capella_fullrange/inverse.py:42,64,87`: 513 finestre a meta' durata, maschere angolari PFA; inversa con tutti i bin range | Adattamento esplicito alla SLC Capella PFA, non identificazione con ogni prodotto CSG degli autori |
| Coppie | Ships 1637, sez. 2.2-2.3, pp. 6-8: master scorrevole e sottoaperture adiacenti | `capella_integrazione/run_tracking.py:76-84`: coppie adiacenti | Questa scelta ha una fonte; il calendario e il grado di sovrapposizione di ogni esperimento restano da distinguere |
| Correlazione | Ships 766, sez. 2.1 p. 4: correlazione normalizzata, SARPROZ, scelta di punti stabili e ad alta energia, correzione degli offset iniziali | `capella_integrazione/correlation.py:26-57`: patch 96x16, sottrazione media spaziale, Hann, correlazione FFT, picco parabolico; `run_tracking.py:76-78` passa ampiezze | La qualita' calcolata non normalizza separatamente ogni posizione del picco; non e' dimostrata equivalenza a SARPROZ. I testi usano sia intensita' sia magnitude/amplitude: la trasformazione esatta non va supposta identica |
| Selezione/correzione | Ships 1637 Tab. 2 p. 8; Mosul sez. III p. 6343: criteri di qualita', SNR e parametri espliciti per quegli esperimenti | `capella_integrazione/config.json`: `quality_rejection=null`, `saturation_rejection=null`; griglia regolare; nessuna correzione degli offset iniziali in `run_tracking.py` | Differenza concreta di pretrattamento. Le soglie degli altri esperimenti non sono automaticamente le soglie giuste per Cheope o per la nostra definizione di qualita' |
| Analisi modale | Ships 1637 sez. 2.3 pp. 7-8: interpolazione del vettore complesso, FFT, banco di filtri | I rami correnti passano dal tracking all'operatore in quota, senza riprodurre l'intera analisi modale di quell'articolo | Non basta aggiungere filtri arbitrari: servono significato dell'uscita, campionamento e raccordo con il modello tomografico |
| Frequenza | Libro kobo.436.1-443.1 discute la separazione master/slave e le vibrazioni distinguibili | `capella_finale/inversion.py:405-423`: stessa Y per le frequenze, cambiano Kz e inversa | Variare il dizionario non equivale necessariamente a variare la banda o il campionamento del segnale d'ingresso |
| Kernel | Cheope eq. 22 stampa un esponente con `2*pi*kz*t*z`; eq. 24 usa dagger e richiama DFT/compressione | `inversione_pubblica/tomography.py:22` usa `exp(i*Kz*z)`; geometria ricavata dai tempi medi delle coppie, `capella_finale/inversion.py:240,261` | Scelta interpretativa non letterale; il tempo d'acquisizione e' definito nel testo, ma il suo uso numerico nell'esponente e il raccordo al tempo di propagazione non sono risolti |
| Inversione | Testo Cheope e vulcani richiama DFT/compressione | Prima pinv/ridge; `fourier_verifica/operators.py:24` e `fourier_cavita/numerics.py:68` ora usano davvero la somma Fourier complessa | Non e' mancata la Fourier. Resta da verificare l'equivalenza del segnale e delle coordinate su cui la applichiamo |
| Sottrazione media temporale | Non identificata come stadio Cheope nelle fonti controllate | `capella_finale/inversion.py:57` e `fourier_cavita/numerics.py:73` nei soli rami demean | E' un nostro diagnostico. Non va confuso con la media spaziale della patch o con una correzione degli offset iniziali; annulla la colonna z=0 |
| Visualizzazione/geometria | Libro kobo.563.1 normalizza ogni modulo al proprio massimo; Fig. 44(c) parla di doppia riflessione; Spoleto 02:26-02:32 discute impronte fuori piano | Scala grafica fissata sulla prima data; geocodifica ECEF/PFA diretta dei campioni; nessun modello di doppia riflessione sonora | Le nostre sezioni non sono una riproduzione garantita del loro prodotto grafico/proiettivo. Una normalizzazione globale diversa, da sola, non cambia il rapporto fra medie di uno stesso cubo |

Le impostazioni del tracker sono una priorita' operativa piu' concreta di
un nuovo giro di frequenze dell'inversa. Tuttavia correggerle non garantisce
che emerga informazione sulle cavita'. Neppure la pubblicazione di una
convenzione complessa trasforma due shift apparenti in una funzione di
propagazione acustica certificata.

Il riferimento sui vulcani, sezione 2.3 pagina 8, specifica anche la
focalizzazione ortogonale allo slant range e una successiva geocodifica
3D. La geocodifica non e' quindi una nostra aggiunta priva di antecedenti:
cio' che rimane da dimostrare e' l'equivalenza delle trasformazioni concrete,
incluso il trattamento dei contributi e delle riflessioni fuori piano.

La doppia riflessione e' indicata per la Figura 44(c), non e' qui estesa a
ogni tomogramma degli autori. Analogamente, la relazione qualitativa con
`B_shift` non dimostra che ogni frequenza richieda un nuovo tracking:
la legge numerica e il ruolo delle diverse frequenze vanno prima distinti.

## Ricalcoli e controlli

`ricalcoli.py` e `RICALCOLI.json` conservano sei controlli superati:
pseudoinversa diversa dall'aggiunto in un esempio esplicito; Fourier del
codice uguale alla DFT su griglia DFT; effetto algebrico dello scambio
range/azimuth; annullamento z=0 introdotto dal demean; risoluzioni
`3.714285714...` e `0.928571428...` dalle due sostituzioni stampate;
`30/4000 = 0.0075` secondi come solo esempio di tempo di tragitto.

Nessuno di questi controlli usa dati radar o costituisce un nuovo test di
rilevamento. Le due risoluzioni del modello non sono profondita' massime.
Il riferimento al possibile raddoppio della frequenza longitudinale nel
testo non giustifica automaticamente anche il raddoppio dell'apertura.

Il responsabile ha ricalcolato separatamente anche i numeri aggiuntivi
riportati in `PAPER.md`: periodo 0.5 ms per PRF 2000 Hz, PRF
4347.826086956522 Hz per 0.23 ms, Nyquist 8.333333333333334 Hz nell'esempio
ideale di 200 intervalli in 12 s; per lo sviluppo dell'oscillatore a quinto
ordine, errori assoluti 9.59660129140616e-12 e 7.494005416219807e-14 nei due
esempi scalari dichiarati. Questi ultimi controlli non sono nuove prove SAR
e non vengono conteggiati fra i sei del file `RICALCOLI.json`.

Sono stati letti direttamente dal responsabile anche i passaggi del libro
kobo.291-293, 534-545 e 563, Spoleto 02:11-02:45, la coppia Fourier nella
slide recuperata a 02:21:16, la schermata con curve colore 230457 e pagina
27 dell'allegato dell'editore. I resoconti specialistici dichiarano la
copertura piu' ampia effettuata dai tre lettori.
