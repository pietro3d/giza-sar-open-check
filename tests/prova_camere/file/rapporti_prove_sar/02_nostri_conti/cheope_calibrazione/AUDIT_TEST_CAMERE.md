# Audit del test sulle camere di Cheope

Revisione del 4 settembre 2026, in sola lettura di `geometry.py`,
`run_protocol.py`, `subaperture.py`, `tracking.py` e `analysis.py` in
`03_codice/validazione_stadi/`. Nessun vecchio risultato e stato modificato.

Possiamo fare un nuovo esperimento piu corretto sui CPHD. Prima di cercare
camere, pero, bisogna correggere errori geometrici reali e dimostrare che il
nuovo front-end distingue le osservazioni esterne necessarie. La vecchia
calibrazione era una trasformazione di un indice spettrale: non conteneva
ancora un operatore fisico che separasse due profondita.

## 1. Errori geometrici da correggere prima di elaborare

Il confronto con Petrie e stato controllato indipendentemente dall'agente
incaricato della geometria anche sulle scansioni primarie. La scansione della
tabella p.95 e stata poi ispezionata direttamente anche in questo audit.

| Elemento | Vecchio codice | Problema concreto |
|---|---|---|
| Sotterranea | `east_m=251.9*0.0254`, riga 45 | Il riepilogo riporta **25.9** pollici E: 0.65786 m, non 6.39826 m. Scarto ricalcolato: **5.74040 m**. |
| Re | E=284.4, S=330.9 pollici, riga 37 | E un punto del pavimento presso l'accesso, non il centro della camera. Dalle pareti di paragrafo 55: centro E=98.7, S=433.8 pollici, cioe (2.50698,-11.01852) m. Distanza dal vecchio punto: **5.39252 m**. |
| Regina | media E=(72+308)/2, riga 29 | La tabella combina un punto del tetto occidentale con l'angolo N.E.; non due estremi omologhi del pavimento. La distanza di 236 pollici non concorda con la lunghezza del pavimento, 227.50 pollici. Serve una ricostruzione dichiarata del contorno, non quella media implicita. |

Riferimenti primari: [Petrie, riepilogo p.95](https://archive.org/download/cu31924012038927/page/n133.jpg),
[pareti della camera del Re](https://archive.org/download/cu31924012038927/page/n121.jpg),
[volume completo, paragrafi 37, 41, 55 e 64](https://pdfs.petrieproject.com/cu31924012038927.pdf).

Nel nuovo manifesto ogni bersaglio deve essere un volume con pavimento,
soffitto, contorno e incertezza, tutti nello stesso riferimento. Non mescolare
due quote-pavimento con un punto-tetto e interpretarli come centri dei vuoti.
La discrepanza della Regina va mantenuta esplicita finche non sia risolta.

Il vecchio centro WGS84, il basamento a 60 m e il guscio piramidale sono
approssimazioni (`geometry.py:54-80`). La quota assoluta deve essere compatibile
con il datum richiesto dai metadata RPC/CPHD: quota sul basamento, altezza
ellissoidica e altezza sul livello del mare non sono intercambiabili.
Non abbiamo qui verificato un rilievo moderno che determini questi offset.

## 2. Che cosa viene realmente osservato in superficie

`rpc_pixel()` proietta un punto sulla superficie esterna alla stessa X,Y del
bersaglio. Questa scelta evita di attribuire al radar un riflettore nascosto
alla quota della camera. Rimane, pero, l'ipotesi non dimostrata che la traccia
verticalmente sopra una camera sia la sua osservazione rappresentativa.
Un campo elastico puo distribuire la risposta su piu facce e strutture.

La sola proiezione RPC non verifica visibilita, ombra, sovrapposizione radar
di punti distinti (layover) o riflessioni multiple. Serve una mesh esterna,
anche semplificata ma dichiarata, con normali, geometria di vista e maschera
di visibilita per ciascun passaggio. Un punto in ombra non e un controllo
equivalente a uno illuminato. Una griglia fitta non risolve il layover.

Controllo numerico effettuato sui vecchi RPC, conservando il guscio esistente:

| Punto | Pixel 4 ottobre, riga/colonna | Pixel 16 settembre, riga/colonna |
|---|---:|---:|
| Regina, vecchio punto | 63098 / 7258 | 65920 / 5375 |
| Re, vecchio punto | 62906 / 7258 | 65830 / 5400 |
| Re, centro derivato dalle pareti | 62927 / 7255 | 65719 / 5404 |
| Sotterranea, vecchio punto | 62979 / 7253 | 65866 / 5387 |
| Sotterranea, E corretto a 25.9 pollici | 63063 / 7242 | 65779 / 5377 |

Questi numeri mostrano che gli errori cambiano davvero il dato estratto; non
sono nuove geolocalizzazioni certificate. Il modello esterno stesso va verificato.

Con i pixel spacing del 4 ottobre, le vecchie patch corrispondono a circa
5.393 x 6.410 m e 10.787 x 12.820 m negli assi dell'immagine. Non sono
necessariamente queste le dimensioni del footprint sulla faccia inclinata.
Nella patch maggiore i due vecchi punti Re/Regina condividono il 25% dei
pixel. Il punto sotterraneo condivide ancora piu campioni con i train.
Non si possono quindi trattare automaticamente quei punteggi come indipendenti.

Le camere di scarico sovrastano la camera del Re con footprint largamente
sovrapposto. Assegnando la stessa X,Y alla proiezione esterna si ottiene
esattamente la stessa traccia radar, qualunque quota interna si scriva accanto.
Per distinguerle servono informazione verticale e un operatore che la utilizzi.
Una colonna colorata nella loro posizione non soddisfa questa condizione.

## 3. Che cosa abbiamo imparato dal vecchio front-end

- `subaperture.py` usa tutta l'estensione azimutale della SLC, evitando il
  precedente FFT-crop locale. E un miglioramento della lavorazione numerica.
  Tuttavia la trasformata lungo le righe di una SLC PFA non e da sola una
  sequenza temporalmente calibrata: servono geometria, convenzioni e tempi.
- Le 33 finestre larghe meta banda, distribuite per produrre 32 coppie,
  condividono circa **96.875%** della banda fra vicine. Una correlazione di
  tracking intorno a 0.94 e coerente anche con scene quasi identiche e ferme.
  Assenza di saturazione dimostra solo che il massimo non e sul bordo di ricerca.
- Il tracker riceve solo ampiezze, dopo `abs()` delle immagini. Moltiplicare
  lo shift di immagine per il pixel spacing produce uno spostamento negli
  assi immagine, non automaticamente una deformazione LOS della pietra.
  Il nesso dipende da focalizzazione, derivata del moto e finestra; va misurato
  con un controllo positivo che attraversi il nuovo front-end.
- `run_protocol.py:223` sottrae una mediana comune; `analysis.py:25-29`
  rimuove media/trend e poi fa la DFT. Queste operazioni possono togliere
  anche modi fisici comuni e impongono il minimo DC. La fascia blu centrale
  non era una cavita. La correlazione nominale/null passava da 0.951 a 0.056
  escludendo DC e vicini: non sosteneva una somiglianza strutturale del 95%.
- Le prove sintetiche precedenti hanno mostrato un legame fra alcuni moti
  e spostamenti apparenti. Non hanno trasformato le vecchie curve reali in
  misure sperimentalmente verificate del moto superficiale di Cheope.

I vecchi risultati negativi e lo stress test restano utili per mostrare
fragilita, artefatti e selezione a posteriori della famiglia implementata.
Gli errori geometrici e la risposta del front-end impediscono di presentarli
come una replica definitiva del metodo privato o una confutazione di ogni
possibile misura geofisica sulle cavita note.

## 4. Perche due punti non identificano l'asse di profondita

In `analysis.py:61-92` si cercano due bin favorevoli e si impone
`z=a+b*k`. Fra i due pavimenti usati c'e una differenza ricalcolata di
21.80336 m. Con i bin 24 e 28 la pendenza risulta precisamente
`21.80336/4 = 5.45084 m/bin`. Una retta per due punti passa sempre da quei
punti: non rimane alcun grado di liberta per verificarne la forma.

La ricerca dei bin aggiunge scelte discrete ai due coefficienti della retta.
Le alternative di patch, filtro, segno, FFT e smoothing aggiungono ulteriori
tentativi. I p nominali ottenuti dopo questa ricerca non sono significativita
corrette. L'overfitting sperimentato in precedenza dimostra questo rischio.

Inoltre `fit_calibration()` riceve la quota del holdout e scarta le rette
che la manderebbero fuori griglia. Non guarda il suo spettro, ma la sua
geometria entra gia nella selezione. Quindi la dicitura "scelto solo sui due
train" era troppo forte. Fissare prima un dominio completo di valutazione,
senza usare il singolo holdout per scegliere quale candidato mantenere.

La DFT restituisce frequenza rispetto all'indice delle coppie; con un CPHD
correttamente trattato si potra ottenere frequenza temporale. Nessuna delle
due diventa profondita per il solo fatto di conoscere due quote. Una stessa
frequenza puo interessare molte zone attraverso modi globali o una sorgente
comune. Per un volume serve una relazione predittiva fra cavita e osservabili:
tempi/Green, modi meccanici o un modello empirico verificato su dati indipendenti.
Nel codice esaminato tale relazione non e presente.

## 5. Vincolo concreto dei CPHD lunghi circa 1.2 secondi

Le durate utili PVP gia misurate nel dossier sono 1.261981125333 s e
1.173833285333 s. Ricalcolando, `1/T` vale **0.792404878** e
**0.851909732 Hz**. A 4.32 Hz contengono circa **5.45** e **5.07 cicli**.
E il passo Fourier del record, non un divieto universale di stima parametrica
piu precisa di un'oscillazione isolata nota. Modi vicini, transienti e trend
restano pero difficili da distinguere con cosi pochi cicli.

Accorciare le sottoaperture migliora la localizzazione temporale e peggiora
quella azimutale. A parita del resto, la larghezza azimutale della risposta
impulsiva cresce approssimativamente come l'inverso della durata della
sottoapertura. Finestre da 0.1 s, rispetto a 1.2 s, possono allargare la PSF
di circa un fattore 12: il valore concreto va misurato con quella geometria.
Non basta dunque avere migliaia di impulsi per seguire separatamente due
riflettori esterni distanti pochi metri.

Le finestre sovrapposte non sono altrettante osservazioni indipendenti.
La risposta temporale del filtro va registrata e verificata per iniezione;
il suo passo non ne determina da solo la banda utile. Per esempio, una
media rettangolare ha risposta sinc, ma non va imposta al pixel tracker
senza verificarne effettivamente il comportamento.

I due passaggi sono separati nel tempo e con geometria diversa. Una cavita
persistente non garantisce lo stesso spettro grezzo quando cambia la sorgente
ambientale. La replica deve riguardare la predizione geometrica di un modello
che tenga conto della misura, non l'identita cieca dei colori o delle ampiezze.

## 6. Test minimo da fissare prima delle immagini delle camere

1. **Congelare la geometria.** Volumi Re/Regina come train, Grande Galleria
   come primo holdout geometrico, scarico come verifica verticale separata,
   sotterranea come successivo holdout piu profondo. Coordinate corrette,
   pavimenti/soffitti e incertezze in un manifesto. Non usare una superficie
   esterna adattata finche le camere sembrano comparire.
2. **Validare focalizzazione e footprint esterni.** Prima usare bersagli
   esteriori e il SICD dello stesso passaggio per controllare registrazione
   e convenzioni. Misurare PSF e interferenza fra punti con le sottoaperture
   realmente scelte. Il SICD e un controllo del processore, non una seconda
   acquisizione. Mascherare ombra e layover; se due footprint non sono
   separabili, dichiarare il limite anziche contare due rilevazioni.
3. **Validare il moto osservabile.** Iniettare riflettori localizzati di moto
   noto nelle coordinate FX e nella geometria CPHD, sul fondo reale, con
   posizioni e ampiezze prefissate. Includere i corrispondenti bersagli fermi.
   Non applicare una fase comune all'intera scena. Scegliere il front-end
   da questi test prima di vedere i punteggi Re/Regina.
4. **Calibrare soltanto un modello dichiarato.** Se esiste un operatore
   capace di predire osservabili da un volume, i due train possono stimarne
   pochi parametri globali gia definiti. Se si conserva solo una retta
   frequenza-quota, chiamarla prova empirica esplorativa: fissare famiglia,
   verso, banda, dominio e intero budget di selezione. Il suo eventuale
   successo sui due train non e ancora una tomografia validata.
5. **Congelare e valutare l'holdout.** La Grande Galleria va cercata come
   struttura estesa inclinata, non come un punto scelto dopo. Le camere di
   scarico richiedono separazione di livelli oltre la risoluzione verticale
   misurata: una sola traccia/colonna condivisa col Re non vale. La sotterranea
   va valutata con la coordinata corretta e come volume, non sul vecchio pixel.
6. **Verificare su altra acquisizione e sui controlli.** Stesso algoritmo,
   stessi iperparametri e medesima regola geometrica. Applicare prima le
   trasformazioni di vista previste dal modello. Mancanza di SNR o visibilita
   produce un test non conclusivo, non un segnale nullo artificiosamente
   conteggiato come assenza della camera.

Soglie ingegneristiche proposte, da registrare prima dell'analisi delle camere:
errore del moto iniettato entro il 20% nella banda dichiarata, correlazione
temporale almeno 0.9, errore di geolocalizzazione entro meta della PSF misurata.
Queste soglie sono scelte di protocollo, non prestazioni gia ottenute.
Se il test positivo fallisce alla scala d'interesse, il test delle camere si
ferma per insufficiente capacita strumentale del front-end.

Per un eventuale volume, il successo deve riguardare posizione, estensione
e separabilita con tolleranze derivate prima da PSF e incertezza geometrica.
Salvare prima picchi/componenti cercati sull'intero volume ammissibile, poi
confrontarli con le geometrie holdout. Leggere soltanto il valore del voxel
gia indicato dalla camera nota non equivale a localizzarla autonomamente.
Non sono ammesse tolleranze allargate dopo aver visto dove cade il massimo.
La stessa definizione di "vuoto" e la stessa scala colore devono valere su
train, holdout e controlli. Il blu non e un osservabile fisico di cavita.

## 7. Controlli e false scoperte

I decoy del vecchio test non sono roccia piena certificata. Il loro rank e
un confronto con altri punti del sito, non una frequenza sperimentale di
falsi allarmi su volumi certamente privi di cavita. Le patch sovrapposte
riducono inoltre l'indipendenza del campione.

Il vecchio `feature_matrix()` distingue due famiglie di facce ma non il segno
N/S/E/W: puo quindi appaiare faccia illuminata e faccia in ombra. La stessa
selezione di decoy congelata fra viste opposte puo perdere l'appaiamento.
Nel nuovo test fissare una regola basata su faccia, visibilita, incidenza,
brillantezza e PSF, e verificare che sia soddisfatta in entrambe le acquisizioni.

Controlli minimi complementari:

- Scena sintetica immobile con stessa geometria CPHD e scattering esterno;
  stima quali anomalie produca da solo il processore, senza inferire il
  sottosuolo della scena reale.
- Bersaglio sintetico mobile localizzato piu fondo reale, e identico bersaglio
  fermo: separano sensibilita al moto da precisione numerica o speckle.
- Randomizzazione spaziale per blocchi compatibili con geometria e footprint,
  ricalibrando l'intera procedura su ogni replica nulla. Una permutazione dei
  singoli pixel correlati non fornisce una distribuzione nulla affidabile.
- Per metodi che usano coerenza fra punti, surrogate che conservano spettri
  individuali e distribuzioni di ampiezza ma alterano le relazioni fra tracce.
  Se il metodo usa solo potenze, questo controllo puo restare invariato per
  costruzione: occorre dirlo, non attribuirgli un significato che non ha.

Se si riportano p-value dopo ricerca di parametri, rifare tutta la selezione
in almeno 999 repliche nulle e usare il massimo punteggio sui target/parametri
testati; la validita dipende comunque dalla giustificazione del nullo.
Una soglia familiare del 5% e una scelta proposta, non una garanzia automatica.
Le geometrie delle camere sono gia note e queste acquisizioni sono state
esplorate: il nuovo esercizio sara una verifica interna congelata, non un
esperimento integralmente mai visto. Una conferma forte richiede ulteriori dati.

## 8. Conseguenza operativa

L'avanzamento concreto ora e l'estrazione CPHD di osservabili esterne con
tempi, unita, footprint e soglia di recupero misurati. Questo corregge una
debolezza reale del vecchio esperimento. Il passaggio al volume potra essere
tentato come ipotesi esplicita e falsificabile; non e gia fornito dalla DFT
ne dalle due quote delle camere.

Un eventuale successo su Re, Regina e holdout renderebbe sensato un controllo
successivo piu impegnativo. Non giustificherebbe automaticamente otto pozzi
a 648 m sotto un'altra piramide: profondita, mezzo, geometria e sensibilita
richiederebbero una validazione ulteriore prima di interpretare quelle forme.

Nota di riproducibilita: la vecchia `cache_signature()` non include codice,
intera `PyramidReference` e modello della superficie. Una modifica delle quote
esterne puo quindi riusare shift prodotti dai vecchi pixel. Nel nuovo front-end
includere nell'identita della cache codice, metadata, geometria ECEF/mesh,
punti realmente estratti, finestre/PVP e checksum dei dati memorizzati.
