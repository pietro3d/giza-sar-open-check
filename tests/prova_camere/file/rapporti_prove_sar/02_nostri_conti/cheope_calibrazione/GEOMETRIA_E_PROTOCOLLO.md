# Cheope: geometria documentata e protocollo di calibrazione

Data: 2026-09-04. Questo documento verifica i bersagli, non dimostra che un satellite li osservi. Non contiene una tomografia nuova. Le coordinate storiche relative e quelle satellitari assolute sono tenute separate; i numeri non disponibili non vengono stimati.

## Risultato operativo

Possiamo preparare una prova molto piu pulita dell'interno di Cheope, ma i vecchi bersagli vanno prima corretti. La Camera del Re era rappresentata da un punto presso l'accesso, non dal centro; la Camera sotterranea aveva un errore di trascrizione di 5.7404 m verso est. Ho verificato visivamente entrambe le letture nelle scansioni originali, non soltanto nell'OCR.

E' emersa anche una fonte primaria per ancorare orizzontalmente la piramide: il rilievo GPS di Dash e Paulson del 2018. Questo migliora il precedente centro privo di provenienza. Non fornisce pero la quota ellissoidale del pavimento, ne un bilancio completo degli errori. Una trasformazione assoluta 3D precisa non e ancora disponibile.

## Sistemi di riferimento

Per Petrie uso `E` positivo verso est, `N` positivo verso nord e `z` sopra il pavimento storico esterno. La conversione adottata e `1 inch = 0.0254 m`. Petrie pubblica gli errori probabili: non sono automaticamente deviazioni standard o intervalli al 95%. La geometria originaria, l'irregolarita delle superfici e il raccordo al rilievo moderno introducono altre incertezze. Le cifre decimali seguenti mostrano il ricalcolo, non una precisione millimetrica nel SAR. Fonte: [Petrie, The Pyramids and Temples of Gizeh, 1883, introduzione e capitolo VII](https://pdfs.petrieproject.com/cu31924012038927.pdf).

Il vecchio `03_codice/validazione_stadi/geometry.py` impiega `latitude=29.979235`, `longitude=31.134202`, `pavement_altitude_m=60.0`. Non ho trovato in quel modello una fonte o un datum per la quota 60 m. Non e lecito considerarla indistintamente altezza sul mare o sull'ellissoide WGS84. Anche l'HAE dello SCP del SICD e una quota di riferimento della scena, non una misura del pavimento di Cheope.

### Nuovo ancoraggio orizzontale esterno

Dash pubblica per il caposaldo E1, sulla sommita, WGS84 `29 deg 58 min 45.00041 sec N`, `31 deg 08 min 03.05680 sec E`; nel reticolo GPMP lo stesso punto ha `N=99998.554`, `E=499997.917` m. Il centro della base e l'origine GPMP `(100000,500000)`. La fonte non assegna qui quota ellissoidale o covarianza GPS. [Dash, AERAGRAM 19-1, 2018, pp. 19-20](https://www.aeraweb.org/wp-content/uploads/2019/10/AG19_1.pdf).

Ricalcolo nostro: E1 decimale `(29.979166780555556,31.134182444444445)`; offset verso il centro `dN=1.446`, `dE=2.083` m. Applicando al primo ordine i raggi di curvatura WGS84 `M=6351356.991080 m`, `N_phi=6383474.179584 m`:

```
lat_c = lat_E1 + dN / M
lon_c = lon_E1 + dE / (N_phi * cos(lat_E1))
```

Gli incrementi sono in radianti. Ne risulta centro approssimativo `lat=29.97917982496438`, `lon=31.134204028499084`, assumendo gli assi GPMP allineati a nord/est geografici come descritti nell'articolo. Il vecchio centro risulta 6.116 m piu a nord e 0.196 m piu a ovest. Questo non certifica l'incertezza del nuovo centro: mancano dettagli su realizzazione/epoca geodetica, raccordo del reticolo e covarianze. La fonte distingue inoltre centro della base, E1 e base dell'asta: non sono lo stesso punto.

Non ho usato la coordinata derivata dell'asta pubblicata nella stessa fonte. Il testo converte un identico spostamento metrico N/E nello stesso incremento angolare N/E; per la longitudine occorre invece il fattore `cos(lat)`. Meglio partire dal caposaldo GPS E1 e dagli offset metrici, senza propagare quella semplificazione.

## Bersagli storici

### Camera del Re

Petrie, paragrafo 55, p. 83: parete nord 330.6 pollici a sud del centro; sud 537.0; est 305.1 a est; ovest 107.7 a ovest. I margini pubblicati sono 0.8 pollici N/S e 3.0 E/O, con correlazioni non fornite. Pavimento 1691.4-1693.7 e soffitto 1921.6-1923.7 pollici sopra il pavimento esterno, oltre all'errore probabile di 0.6 pollici. [Scansione primaria ispezionata, p. 83](https://archive.org/download/cu31924012038927/page/n121.jpg).

| Quantita derivata | Metri |
|---|---:|
| Intervallo E pareti | -2.73558 a 7.74954 |
| Intervallo N pareti | -13.63980 a -8.39724 |
| Centro del rettangolo delle pareti | E 2.50698, N -11.01852 |
| Pavimento, irregolarita rilevata | z 42.96156 a 43.01998 |
| Soffitto, irregolarita rilevata | z 48.80864 a 48.86198 |

La riga `King's Chamber, floor` del riepilogo p. 95 non designa il centro del volume. Il vecchio `(E=7.22376,N=-8.40486)` e vicino alla soglia nel settore nord-est. Se si vuole un bersaglio, va dichiarato se si tratta di accesso, centro in pianta, pavimento o intero volume. La stessa camera non fornisce prove indipendenti contando separatamente pavimento e soffitto.

### Camera della Regina

Petrie paragrafi 40-42 e riepilogo 64: angolo N.E. `E=308`, `N=102.0`, `z=834.4` pollici; punto del tetto a meta della parete ovest `E=72`, `N=0.3`, `z=1078.7`. Dimensioni medie in pianta 226.47 per 205.85 pollici; lunghezza E/O al pavimento 227.50. Altezza media delle pareti 184.47 e del colmo 245.1 pollici. Il pavimento e irregolare e il riferimento delle altezze e una risega, non un pavimento finito uniforme. [Petrie, capitolo VII](https://pdfs.petrieproject.com/cu31924012038927.pdf).

Ricalcolo: angolo N.E. `(7.82320,2.59080,21.19376)` m; punto tetto ovest `(1.82880,0.00762,27.39898)` m; dimensioni medie `5.752338 x 5.228590` m, lunghezza al pavimento `5.778500` m; altezza pareti `4.685538` m, colmo `6.225540` m.

C'e una discrepanza da non nascondere: la differenza E dei due punti riassuntivi e 236 pollici, mentre la lunghezza misurata e circa 226-228. La media `(72+308)/2` del vecchio codice mescola inoltre punti a quote diverse. Non la tratto come un centro topografico esatto. Per ora sono utilizzabili il punto N.E. esplicitamente documentato e la dimensione del locale; un footprint derivato da questi deve essere marcato come approssimazione e mantenere traccia della discrepanza. Per una sagoma metrica rigorosa serve riconciliare tavole/rilievi o ottenere il modello laser moderno.

### Grande Galleria

E' una struttura inclinata, non un bersaglio puntiforme. Dal riepilogo Petrie: estremo inferiore dell'ascendente all'ingresso della galleria `(E=7.28980,N=41.32072,z=21.65604)` m; estremo sud virtuale del pavimento della galleria `(7.22376,-1.56718,42.90060)` m. Sono riferimenti geometrici diversi, non vertici sufficienti a definire l'intero volume: il pavimento e interrotto al tratto iniziale, vi sono rampe e gradino sommitale. Paragrafi 39 e 45-47. [Petrie, capitolo VII](https://pdfs.petrieproject.com/cu31924012038927.pdf).

La descrizione moderna del lavoro ScanPyramids riporta lunghezza 46.7 m, altezza 8.6 m e larghezza da 2.1 a 1.0 m. E' utile come bersaglio di forma e orientazione, non per attribuire un centro artificiale al massimo di una mappa. [Morishima et al., 2017, manoscritto degli autori](https://arxiv.org/html/1711.01576).

### Cinque camere di scarico sopra il Re

Petrie paragrafi 62-63 descrive cinque spazi sovrapposti, travi/pavimenti di granito e murature laterali anche calcaree. Esistono dimensioni parziali in pianta, ma non ho ricavato da quei paragrafi una tabella completa di quote di pavimenti e soffitti con errori per tutte e cinque. Non assegno cinque centri o cinque profondita inventate. Il numero di camere e la sovrapposizione sono vincoli utilizzabili, non ancora cinque target 3D precisi. [Petrie, pp. 91-94](https://pdfs.petrieproject.com/cu31924012038927.pdf).

Sono soprattutto una prova di risoluzione verticale: un unico lobo largo che comprende Re e camere superiori non vale sei ritrovamenti. Se il Re e usato per accordare il metodo, il complesso soprastante non e un controllo statisticamente indipendente dello stesso peso di un'altra zona. Una misura congelata che ne separasse davvero i diversi livelli sarebbe comunque informativa; occorrono prima quote e funzione di risposta risolutiva documentate.

### Camera sotterranea

Benche fuori dall'interno in elevazione, serve correggere il vecchio controllo. Il riepilogo originale p. 95 da al centro `E=25.9 +/- 2`, `N=-203 +/- 2`, `z_tetto=-1056 +/- 2` pollici. Ricalcolo: `(0.65786,-5.15620,-26.82240)` m, errore probabile pubblicato 0.0508 m per voce, senza covarianze. Il vecchio `251.9` e una lettura errata. Non confondere la quota del tetto con pavimento o centro del volume. [Scansione primaria, p. 95](https://archive.org/download/cu31924012038927/page/n133.jpg).

Non la proporrei come prima prova del nuovo tentativo limitato all'interno della piramide: estende il dominio nel substrato e richiede un modello fisico ulteriore. Rimane un possibile test successivo, separato.

## Bersagli ScanPyramids

### North Face Corridor

Le dimensioni e le incertezze sono pubblicate, ma nel sistema locale dello Chevron. La Tabella 1 fornisce stime Nagoya/CEA distinte:

| Parametro | Nagoya | CEA |
|---|---:|---:|
| Larghezza, m | 2.02 +/- 0.06 | 1.87 +/- 0.11 |
| Altezza, m | 2.18 +/- 0.17 | 1.86 +/- 0.12 |
| Lunghezza, m | 9.06 +/- 0.07 | 9.23 +/- 0.48 |
| Distanza estremita nord dallo Chevron, m | 0.84 +/- 0.05 | 0.45 +/- 0.22 |
| Offset trasversale, m | 0.03 +/- 0.04 | -0.07 +/- 0.11 |
| Quota locale fondo, m | 0.72 +/- 0.13 | 1.34 +/- 0.53 |
| Inclinazione, gradi | -0.3 +/- 1.5 | -1.9, -4.7/+7.2 |

L'origine z e un punto dello Chevron, non il pavimento della piramide; il fondo e descritto solo come circa 20 m sopra il suolo. La parametrizzazione e un parallelepipedo equivalente da muografia, non il rilievo esatto di ogni pietra. Non medio le due stime ignorando errori sistematici e modelli. [Procureur et al., Nature Communications 14, 1144, 2023, Fig. 3, Tab. 1 e Methods, DOI 10.1038/s41467-023-36351-0](https://pmc.ncbi.nlm.nih.gov/articles/PMC9981702/).

La localizzazione ha anche una verifica GPR/ultrasuoni di prossimita: non radar satellitare. Serve a motivare il bersaglio come realta esterna al metodo da provare. [Elkarmoty et al., NDT & E International, 2023, DOI 10.1016/j.ndteint.2023.102809, deposito dell'autore](https://pdxscholar.library.pdx.edu/cengin_fac/702/).

E' il miglior candidato a controllo non usato per accordare Re/Regina, perche si trova in un'altra parte della piramide. Non e pero gia una maschera WGS84 pronta: serve raccordare il punto Chevron al medesimo rilievo esterno. Occorre inoltre mostrare che il segnale non e semplicemente il forte scattering delle strutture visibili dello Chevron e del suo intorno.

### Big Void

Nel 2017 il lavoro originale dimostra una regione a densita ridotta sopra la Grande Galleria, lunga almeno 30 m e con sezione comparabile. Non determina in modo univoco se sia orizzontale, inclinata, singola o formata da vuoti adiacenti. La distanza 40-50 m citata rispetto ai rivelatori della Regina non deve diventare automaticamente una quota verticale di 40-50 m. Nel 2023 le due ipotesi di orientazione sono ancora mostrate come alternative. [Morishima et al., DOI 10.1038/nature24647](https://arxiv.org/html/1711.01576), [Procureur et al., Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9981702/).

Non fornisco coordinate inventate del suo centro. Puo essere un controllo secondario di compatibilita con una regione di incertezza fissata da fonti indipendenti; non puo essere usato contemporaneamente per scegliere la profondita e poi dichiarare che la profondita e giusta. Per un punteggio quantitativo servono i vincoli/volumi di localizzazione pubblicati o il loro modello 3D, con la relativa incertezza.

## Protocollo proposto

1. Correggere e congelare la geometria esterna usando soli riferimenti esterni. Non spostare la piramide o la quota del pavimento per far coincidere i massimi interni. Registrare datum, epoca se disponibile, fonte, errori e componenti mancanti; mantenere `null` per quote non determinate.
2. Verificare CPHD contro SICD sullo stesso piano di riferimento e su scatterer esterni, senza chiamare questo una conferma delle camere. SICD e CPHD della stessa acquisizione non sono due osservazioni indipendenti.
3. Definire l'osservabile fisica e la sua risposta spaziale prima di proiettare una camera sul radar. Se il modello misura moto della superficie, non e dimostrato che la superficie esattamente sopra una camera sia il suo sensore privilegiato. Una proiezione geometrica di una cavita invisibile non costituisce il forward del moto.
4. Per la sola calibrazione utilizzare Regina e Re, come due regioni fisiche, con un unico insieme limitato di parametri globali. Non parametri diversi per ciascuna stanza. Se la discrepanza Regina non e risolta, impiegare soltanto un riferimento esplicitamente documentato e una tolleranza dichiarata, non una sagoma precisa fittizia.
5. Congelare algoritmo, frequenze, filtri, regolarizzazione, soglie, frame, visualizzazione e criteri di successo prima di aprire i punteggi dei controlli. Conservare anche tutti i tentativi falliti e il numero di configurazioni provate. Il blu e gli altri colori possono essere scelti prima, non per esaltare a posteriori la figura attesa.
6. Controllo principale: NFC escluso dalla selezione dei parametri, una volta raccordato allo stesso frame. Controlli secondari: forma/orientazione della Grande Galleria e compatibilita del Big Void. Re e camere di scarico devono essere trattati come un gruppo correlato; le sovrapposizioni in pianta vanno confrontate con la risposta risolutiva reale, non decise dalla distanza dei pixel colorati.
7. Usare regioni di confronto prive di cavita note, dichiarandole cosi: non sappiamo che siano certamente piene. Aggiungere simulazioni nulle realistiche della sola superficie, con speckle/PSF/maschere confrontabili. Correggere il test per la ricerca su molti parametri e posizioni; non confrontare il massimo selezionato con un singolo pixel casuale.
8. Ripetere il test congelato su un'altra acquisizione senza riallineare le camere o riscegliere il filtro. Acquisizioni di date diverse testano ripetibilita della struttura stimata, non triangolano un identico campo di vibrazione istantaneo. Le sottoaperture dello stesso passaggio sono dati dipendenti e non nuovi satelliti.

Le camere note sono gia state viste durante i tentativi precedenti. La loro esclusione da un nuovo fit e utile ma non rende retroattivamente cieca tutta la ricerca: per una conferma forte servono regole congelate e dati non usati per scegliere il metodo. Un eventuale risultato positivo mostrerebbe una capacita limitata ai bersagli, condizioni e risoluzione effettivamente verificati; non autorizzerebbe da solo l'estrapolazione a centinaia di metri.

### Layover e separabilita

Due bersagli sono separabili se le risposte previste nelle osservazioni differiscono oltre rumore, artefatti e incertezza geometrica. Non basta che abbiano coordinate 3D diverse. Camere sovrapposte possono contribuire alla stessa zona di superficie e allo stesso insieme di celle radar; viceversa punti vicini a terra possono separarsi in range per quota. Servono traiettoria, superficie 3D, range-Doppler e modello di trasferimento meccanico. La PSF di una normale immagine SAR non e automaticamente la PSF di una tomografia acustica derivata.

Per questo non presento ora una tabella di separazioni SAR numeriche delle camere: mancano ancora una quota esterna affidabile e, soprattutto, l'operatore fisico validato che associa cavita al moto osservato. Il nuovo ancoraggio orizzontale aiuta concretamente il primo passo, senza risolvere il secondo.

## Cheope non e Chefren

La conferenza locale distingue lo Zed all'interno di Khnum-Khufu a `00:52-00:53` dalle strutture profonde attribuite a Khafre/Chefren da `00:54` in avanti; a `01:03` descrive il modello 3D sotto Khafre. Fonte primaria locale: `01_loro/conferenza_biondi_intervento_separato.txt`. Il complesso Re/camere di scarico di Cheope non e la presunta rete di pilastri profondi sotto Chefren. La proposta di verificarli in successione nello stesso volume confonde due luoghi e due condizioni geologiche. Anche un successo dentro Cheope richiederebbe una prova ulteriore, distinta, per l'affermazione dei 648 m sotto Chefren.

La priorita rivendicata nella conferenza per il corridoio dello Chevron non e usata come ground truth: il lavoro primario ScanPyramids2023 dichiara esplicitamente il rilevamento iniziale nel 2016. La geometria del controllo deve venire dai rilievi e dalle misure indipendenti, non dal CAD che stiamo cercando di verificare.

## Pendenze realmente aperte

- Quote HAE del riferimento esterno e raccordo metrico Petrie/GPMP/Chevron, con errori: non determinate qui.
- Discrepanza delle coordinate riepilogative della Regina: individuata, non risolta arbitrariamente.
- Quote individuali delle cinque camere di scarico e maschera probabilistica del Big Void: non acquisite in forma numerica affidabile.
- Modello che predica il moto della superficie dalle cavita, sorgenti effettive, risposta misurabile e PSF inversa: non fornito dalla sola geometria.

Non genero un `targets.json` eseguibile che trasformerebbe queste parti incomplete in verita precise. I numeri sopra permettono di correggere gli errori dimostrati e progettare il test; i campi mancanti devono restare visibili.
