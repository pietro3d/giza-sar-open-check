# Geometrie holdout: che cosa possiamo davvero confrontare

## Risultato operativo

La Grande Galleria e la parte orientale della camera sotterranea possono essere interrogate come sottoinsiemi nominali di cavita note, con limiti geometrici dichiarati. Il Big Void puo essere considerato attraverso localizzazioni muografiche pubblicate, **non** attraverso una stanza precisa inventata. Il North Face Corridor ha dimensioni locali documentate, ma qui manca il raccordo metrico del suo riferimento esterno alle coordinate SAR.

Questo lavoro ha aperto soltanto fonti e moduli geometrici, mai intensita o punteggi radar holdout. Il protocollo e in `PROTOCOLLO.md`; i dati grezzi, le scelte nominali e le incognite sono separati in `source_inputs.json` e `targets.json`. Nessun risultato del presente lavoro puo sostituire il requisito di riconoscere Re e Regina in maniera ripetibile.

## Grande Galleria e sotterranea

Petrie fornisce per la GG il riferimento meridionale del pavimento virtuale `(284.4,-61.7,1689.0)` pollici E,N,z, il profilo di misura inclinato di 26 gradi 16 primi 40 secondi, la lunghezza sul pendio di 1883.6 pollici e larghezze del tetto di 40.9 e 41.3 pollici. Le rampe, le mensole e il grande gradino impediscono di trattare l'intera struttura come un parallelepipedo uniforme. Il pavimento virtuale non coincide ovunque con una superficie fisica conservata. [Petrie, sezioni 45-47, pp. 71-75](https://pdfs.petrieproject.com/cu31924012038927.pdf).

Ricalcoli: riferimento meridionale `(7.22376,-1.56718,42.90060)` m; lunghezza inclinata 47.84344 m; larghezza superiore 1.03886-1.04902 m. I decimali rendono controllabile la conversione `inch * 0.0254`, non dichiarano precisione del radar. La lunghezza del pavimento e quella del tetto non sono intercambiabili.

Il nostro sottoinsieme GG e un tratto centrale lungo 30 m in N, largo 0.9 m, fra 1 e 7.5 m sopra il profilo nominale. Evita le estremita, le rampe e le mensole. **E una scelta geometrica prudente dell'analista**, non un nuovo rilievo. L'altezza locale del pavimento e modellata da `z=z_sud-(N-N_sud)*tan(26d16m40s)`, mentre l'asse E interpola i riferimenti Petrie. Non si spaccia questa retta per il pavimento reale centimetro per centimetro.

Per la sotterranea Petrie documenta il quadrilatero delle pareti, il tetto e una differenza sostanziale tra le due meta: nella parte occidentale restano localmente appena 10 pollici di altezza libera; la parte orientale ha un pavimento approssimativamente 140 pollici sotto il tetto, irregolare. L'area intorno al pozzo scende ulteriormente. [Petrie, sezione 37, pp. 59-60, e riepilogo a p. 95](https://pdfs.petrieproject.com/cu31924012038927.pdf).

Il quadrilatero E,N ricalcolato in metri e `(7.69366,-1.016)`, `(7.60984,-9.2964)`, `(-6.46430,-9.2964)`, `(-6.36524,-1.016)`. Il riferimento del tetto e `(0.65786,-5.15620,-26.82240)`. Le altezze libere indicative diventano 0.254 m a ovest e 3.556 m a est. Il core prescelto usa soltanto la parte orientale superiore: E=2.5..6.5 m, N=-8..-3 m, z=-28.3224..-27.3224 m. **Non esiste qui una mappa completa del pavimento**: `floor_height_map` e `complete_void_mesh` restano nulli.

Le scansioni p. 59, 60 e 71 sono state ispezionate direttamente, evitando errori dell'OCR nelle tabelle. Gli errori probabili storici, le irregolarita fisiche e gli errori di raccordo sono campi distinti: nessuno e stato ribattezzato intervallo al 95%.

## Big Void

Lo studio del 2017 localizza una struttura o insieme di strutture sopra la GG, con lunghezza minima 30 m; non decide fra forma orizzontale e inclinata. La Fig. 2g-i pubblica quattro triangolazioni, una per fascia angolare, con quote riferite al pavimento della Regina. Sono localizzazioni di parti dell'anomalia, non quattro camere o un contorno volumetrico. Le barre sono legate alle finestre angolari della triangolazione; la loro trasformazione in un involucro di aria non e giustificata. [Morishima et al., Nature 2017](https://doi.org/10.1038/nature24647), [Fig. 2 originale dell'editore](https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fnature24647/MediaObjects/41586_2017_Article_BFnature24647_Fig2_HTML.jpg).

La muografia e sensibile al materiale integrato lungo direzioni di osservazione, non alla stessa grandezza del nostro modulo SAR. L'argomento del paper sui 40-50 m dai rivelatori non va convertito automaticamente in un'altezza verticale: per il confronto ho letto l'asse verticale esplicito della figura. I dettagli della triangolazione sono stati verificati anche nel manoscritto degli autori, identificato come versione antecedente alla revisione, non confuso con la figura pubblicata. [Manoscritto v2, Fig. 2 e Methods](https://arxiv.org/pdf/1711.01576v2).

### Digitizzazione riproducibile

Il JPEG originale e conservato intatto con hash. `source_inputs.json` registra pixel dei centri, estremi delle barre, calibrazione degli assi e verso. Due pixel di tolleranza di lettura equivalgono a circa 0.47 m per asse; sono aggiunti anche due pixel per l'incertezza di lettura dei riferimenti degli assi. Queste sono tolleranze manuali dichiarate, non errori statistici stimati. Le barre E/O sono troppo piccole per ricavarne larghezze statistiche affidabili: restano `null`.

Nel frame grafico N,W,z i centri sono circa `(6,0,43)`, `(17.5,-0.5,45)`, `(27,0,42)`, `(33.5,0,37.5)` m. Un raccordo **soltanto grafico e condizionale** identifica N=0 con il muro sud della Regina, W=0 con l'asse della GG e z=0 con il pavimento della Regina. La regola fissata e:

```text
E_Petrie = 7.25678 - W_fig
N_Petrie = -2.63779 + N_fig
z_Petrie = 21.19376 + z_fig
```

Questo raccordo usa contorni geometrici pubblicati, non dati radar. Il controllo sul riferimento settentrionale del pavimento GG lascia circa 0.36 m di differenza; il riferimento Regina conserva inoltre le incertezze del catalogo storico. E prevista una sensibilita di registrazione di +/-1 m per componente. **Non e un errore topografico misurato o garantito**; `survey_transform_to_petrie` rimane nullo.

Con tale ipotesi, i quattro riferimenti cadono approssimativamente a N=3.5,15,24.5,31 m e z=64,66,63,58.5 m sopra il pavimento esterno, vicino all'asse GG. Il JSON contiene i ricalcoli non arrotondati e gli intervalli N-z ottenuti dalle barre piu le tolleranze. Non contiene centro del Big Void, metri cubi, spessore, orientamento unico, mesh o cono 3D con precisione fittizia.

**Uso consentito:** confronto regionale delle quattro varianti e delle due date, con sovrapposizione dei riferimenti muografici. **Uso non consentito:** classificare tutta una scatola di 30 m come aria, cercare il massimo che le assomiglia meglio, oppure contare i quattro punti come quattro verifiche indipendenti. Una somiglianza regionale non ripara il fallimento delle camere di calibrazione; un'assenza nel SAR non smentisce la muografia.

## North Face Corridor

Il lavoro 2023 fornisce due stime indipendenti in Tabella 1, conservate separatamente nell'archivio. Nagoya: larghezza 2.02 +/-0.06 m, altezza 2.18 +/-0.17 m, lunghezza 9.06 +/-0.07 m; CEA: 1.87 +/-0.11 m, 1.86 +/-0.12 m, 9.23 +/-0.48 m. L'altezza CEA nel testo e 1.85 m anziche 1.86 m: la differenza viene registrata, non corretta silenziosamente. La tabella usa X positivo verso SUD e Y verso OVEST; la x del disegno Fig. 3 ha il verso opposto. Forma cuboide e parametri sono un modello, non una mesh esatta della cavita. [Procureur et al., Nature Communications 2023, Tabella 1 e Fig. 3](https://www.nature.com/articles/s41467-023-36351-0).

L'origine e un punto specifico del Chevron: faccia nord, centro E/O e incrocio inferiore delle travi inclinate. Non ne ho ricavato un raccordo topografico verificato a Petrie/ECEF. I circa 20 m sul terreno non sono una quota HAE. La covarianza completa manca; la sezione trasversale e inferiore alla patch di tracking. Per questi motivi il NFC e esplicitamente considerato, ma **non e idoneo qui a un punteggio SAR georeferenziato preciso**. Il supplemento riporta inoltre risultati per singoli rivelatori CEA, senza risolvere il datum globale mancante. [Supplemento originale, Tabella 1](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41467-023-36351-0/MediaObjects/41467_2023_36351_MOESM1_ESM.pdf).

## Quota, risoluzione e valore del test

Il campionamento geometrico a 0.5 m serve a integrare volumi nominali. Non cambia la risoluzione della patch di tracking, circa 4 m nelle coordinate native radar, ne rende indipendenti i campioni sovrapposti. In particolare una GG larga circa 1-2 m non autorizza a pretendere pareti separate in un'immagine con quel supporto.

`PyramidFrame` richiede HAE esplicita. L'offset scelto sulle camere Re/Regina resta lo stesso per tutti gli holdout e per la seconda data. E stato testato che usare `H0+offset` con z_Petrie equivale a usare H0 con `z_Petrie+offset`, senza doppia correzione. Il piano annullato da PA deve restare segnalato anche nelle diagnostiche holdout.

La migliore obiezione favorevole agli autori resta che il nostro operatore h, la firma e la risposta spaziale non sono identificati univocamente con il loro procedimento privato. Quindi il fallimento del nostro modello non dimostra l'impossibilita universale di una misura acustica passiva. Ma la stessa obiezione impedisce anche di chiamare una coincidenza una replica o validazione del loro metodo: occorrerebbero previsione fisica, parametri riproducibili e successo fuori campione, non soltanto colori interpretabili.

## Verifiche eseguite

Undici test automatici controllano conversioni, riferimenti, segni, campionamento, null obbligatori, assenza di un volume Big Void inventato e quota/rotazione ECEF. Nessun cubo radar e necessario per eseguirli. `manifest.json` fissa gli hash di fonti, protocollo, coordinate congelate e codice. Il file CERN scaricato durante la ricerca e una presentazione generale contenente una riproduzione, non una fonte usata per le coordinate; l'HTML restituito al posto del PDF Nature e conservato come risposta HTML, non etichettato come PDF riuscito.

```bash
~/sar/venv/bin/python 03_codice/cheope_calibrazione/holdout_geometria/geometry.py
~/sar/venv/bin/python -m unittest discover -s 03_codice/cheope_calibrazione/holdout_geometria -p 'test_*.py' -v
```
