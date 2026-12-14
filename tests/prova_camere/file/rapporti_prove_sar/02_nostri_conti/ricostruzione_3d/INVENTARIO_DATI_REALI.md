# Dati reali disponibili e prossimo esperimento utile

Verifica del 4 settembre 2026. Inventario in sola lettura dei prodotti locali,
dei JSON, dei metadata SICD/CPHD e dei parametri per vettore (PVP). Non sono
stati caricati gli array complessi da gigabyte, ne scaricate nuove immagini.
Le dimensioni dei file sono state lette dal filesystem; gli hash completi non
sono stati ricalcolati in questa verifica. Le impronte precedenti restano in
`~/sar/FILE_USATI.md`.

## Quante osservazioni abbiamo

Sono presenti dati radar di **cinque acquisizioni distinte su Giza**: due
Capella e tre Umbra. Sono presenti anche SICD e CPHD della stessa acquisizione
su Mosul. Un prodotto CPHD e il SICD ottenuto dal medesimo passaggio non sono
due osservazioni indipendenti. Lo stesso vale per sezioni, finestre e
sottoaperture estratte da un unico prodotto.

| Passaggio | Prodotti locali | Durata | Vista / incidenza |
|---|---|---:|---|
| Capella-13, 2024-10-04 00:19:39 UTC | SLC + JSON | 32.868617740 s, intervallo JSON | left / 38.578641 gradi |
| Capella-13, 2024-09-16 21:57:11 UTC | SLC + JSON | 31.847119489 s, intervallo JSON | right / 44.892178 gradi |
| Umbra-05, 2023-02-07 07:58:29 UTC | SICD + CPHD + JSON | 1.270978 s SICD; 1.261981 s PVP utilizzabili | left / 36.753377 gradi SICD |
| Umbra-04, 2023-02-08 07:54:57 UTC | CPHD + JSON | 1.173833 s PVP utilizzabili | left / 29.449081 gradi CPHD |
| Umbra-04, 2023-03-08 07:57:55 UTC | SICD + JSON | 5.040918 s SICD | left / 35.276159 gradi |
| Umbra-05, Mosul, 2023-08-08 18:31:00 UTC | SICD + CPHD + JSON | 4.059582 s SICD; 4.049905 s PVP | right / 39.633359 gradi SICD |

La differenza fra durata del prodotto e intervallo PVP utilizzabile e reale:
alcuni vettori iniziali sono invalidi o marcati senza segnale. Anche i punti
geometrici di riferimento SICD e CPHD possono differire leggermente.

I file sono gia stati esplorati nelle analisi precedenti del dossier. Una nuova
procedura puo essere congelata prima di applicarla, ma non bisogna presentare
queste acquisizioni come dati mai visti prima dall'analista.

## Percorsi verificati

| Percorso assoluto | Byte |
|---|---:|
| `~/sar/data/slc_1004.tif` | 3644348054 |
| `~/sar/data/slc_0916.tif` | 3127416409 |
| `~/sar/data/meta_1004.json` | 170763 |
| `~/sar/data/meta_0916.json` | 166814 |
| `~/sar/umbra/cphd_0207.cphd` | 435296400 |
| `~/sar/umbra/sicd_0207.nitf` | 242922921 |
| `~/sar/umbra/cphd_0208.cphd` | 519921744 |
| `~/sar/umbra/sicd_0308.nitf` | 1703201865 |
| `~/sar/mosul/cphd_mosul.cphd` | 3368753832 |
| `~/sar/mosul/sicd_mosul.nitf` | 1794548187 |
| `~/sar/mosul/meta.json` | 7357 |

JSON Umbra locali:

- `~/sar/umbra/meta_2023-02-07-07-58-27_UMBRA-05.json`
- `~/sar/umbra/meta_2023-02-08-07-54-55_UMBRA-04.json`
- `~/sar/umbra/meta_2023-02-10-07-29-54_UMBRA-04.json`
- `~/sar/umbra/meta_2023-03-08-07-57-53_UMBRA-04.json`

Il 10 febbraio e documentato soltanto da metadata locali: vista right,
incidenza 34.745506 gradi, intervallo 4.994257 s. Non e un sesto dataset
complesso locale. La sola presenza del JSON non fornisce un segnale da elaborare.

## Che cosa offrono i CPHD

Tutti e tre i CPHD letti dichiarano `Global.DomainType = FX`. Contengono storia
di fase complessa con coordinata di frequenza per vettore, relativa al punto
SRP. Non sono l'ADC grezzo del satellite. Sono comunque un punto di partenza
piu diretto della SLC per collegare il segnale ai tempi e alla geometria.

Sono disponibili `TxTime`, `RcvTime`, `TxPos`, `RcvPos`, `TxVel`, `RcvVel`,
`SRPPos`, `SC0`, `SCSS`, `aFDOP`, `aFRR1`, `aFRR2`, limiti FX/TOA e `SIGNAL`.
La ricostruzione deve rispettare compensazione SRP, convenzioni di fase,
coordinate FX variabili e maschere; una IFFT arbitraria non basta.

| Quantita CPHD | Giza 7 febbraio | Giza 8 febbraio | Mosul |
|---|---:|---:|---:|
| Vettori totali | 6966 | 6662 | 19467 |
| Campioni FX per vettore | 7775 | 9719 | 21599 |
| Vettori con TxTime finito | 6943 | 6640 | 19467 |
| Vettori con `SIGNAL=1` e PVP necessari finiti | 6920 | 6616 | 19467 |
| Primo / ultimo indice valido, base zero | 46 / 6965 | 46 / 6661 | 0 / 19466 |
| TxTime primo valido, s dall'epoca CPHD | 0.004754471333 | 0.004627005000 | 0.005270544000 |
| TxTime ultimo valido, s | 1.266735596667 | 1.178460290333 | 4.055175498667 |
| Durata utile, s | 1.261981125333 | 1.173833285333 | 4.049904954667 |
| PRF media sui vettori validi, Hz | 5482.649353 | 5635.382880 | 4806.532553 |
| Minimo / massimo passo, microsecondi | 182.373333 / 182.421333 | 177.440000 / 177.466667 | 206.341333 / 209.829333 |
| Range del riferimento CPHD, m | 635755.849920 | 591892.526919 | 665867.003617 |

Per Giza, controllare soltanto `isfinite(TxTime)` lascia dentro altri vettori
con `SIGNAL=0`: entrambi i file richiedono di escludere i primi 46 vettori con
la maschera verificata. Non sostituire NaN con zero e non ricostruire il tempo
con un `linspace` senza verificare i PVP effettivi. La maschera deve anche
controllare RcvTime, posizioni e coordinate FX prima di accedere al segnale.

Il reciproco della durata utile vale circa 0.7924 e 0.8519 Hz per i due CPHD
Giza. E la scala di risoluzione Fourier del record intero, non un limite
universale alla stima parametrica di una singola frequenza nota. Record di
questa durata sono poco adatti a separare modi molto vicini o a caratterizzare
vibrazioni lente. Sottoaperture piu brevi riducono ulteriormente il contenuto
temporale e la risoluzione spaziale disponibile per isolare un riflettore.

## Cosa sappiamo dai Capella

Portanti 9.600 GHz e 9.649999872 GHz; PRF variabili rispettivamente
10121.457490-10235.274851 Hz e 9710.497695-9796.750091 Hz. I metadata includono
traiettoria, geometria PFA, diagrammi antenna, guadagno dichiarato 49.58,
calibrazione e NESZ. Non forniscono la potenza trasmessa per questo esperimento,
la conversione termoacustica o la vibrazione effettiva del sito.

Usando `center_of_aperture.antenna_reference_point` meno
`image_geometry.scene_reference_point_ecef` si ottengono range
754207.873683 m e 818536.678708 m. Le velocita al centro sono 7263.627439 m/s e
7266.528384 m/s. Usare invece `center_pixel.target_position` produce range
754214.369193 m e 818542.074975 m: sono riferimenti differenti, non risultati
da mescolare. La banda azimutale processata non e la PRF delle vibrazioni.

## Verifica leggera del catalogo pubblico

E stato interrogato soltanto l'elenco oggetti del prefisso
`sar-data/tasks/ad hoc/Pyramids of Giza/` del bucket pubblico Umbra, con massimo
200 risultati; la risposta non era troncata. Nessun prodotto radar e stato
scaricato. [Elenco del prefisso verificato](https://umbra-open-data-catalog.s3.amazonaws.com/?list-type=2&prefix=sar-data%2Ftasks%2Fad%20hoc%2FPyramids%20of%20Giza%2F&max-keys=200).

Nel prefisso risultano CPHD per il 7 e l'8 febbraio, gia locali. Per l'8 marzo
risultano GEC, metadata e SICD, senza un oggetto CPHD. Per il 10 febbraio
risultano metadata e un TIFF di 921756176 byte, nel sottoprefisso
`e00923b7-7a71-4c44-bff6-0765c38a8273/`. Il nome del TIFF non ne certifica la
natura complessa; i campioni e il formato effettivo non sono stati verificati.
Non risulta dunque da questa lista un nuovo CPHD Giza pronto a fornire un
passaggio ulteriore. La verifica riguarda questo prefisso, non tutti i
cataloghi o possibili dati commerciali.

## Procedura operativa piu utile

1. Costruire un estrattore CPHD sul 7 febbraio: maschere PVP, correzione
   geometrica per un riflettore esterno, focalizzazione delle sottoaperture e
   tempo associato a ciascuna finestra. Confrontare la focalizzazione statica
   con il SICD dello stesso passaggio. Questo e un controllo di elaborazione,
   non una seconda osservazione indipendente.
2. Aggiungere in modo dichiarato un riflettore sintetico di moto noto al
   dominio CPHD, con le stesse coordinate FX e geometria, e verificare recupero
   in presenza del ritorno reale. Non moltiplicare indiscriminatamente tutta
   la scena per la fase del bersaglio. Fissare in anticipo ampiezze, frequenze,
   finestre, controlli immobili e criterio di successo.
3. Misurare solo cio che viene recuperato con unita fisiche: moto LOS,
   frequenza e incertezza. Applicare i parametri congelati all'8 febbraio,
   tenendo conto della diversa geometria e dell'eccitazione non simultanea.
4. Confrontare poi con Capella e SICD dell'8 marzo per la parte trasferibile,
   verificando la corrispondenza spettro PFA-tempo. Per una validazione
   sperimentale del moto serve una misura indipendente sincronizzata, assente
   in questi file. Le iniezioni non sostituiscono quella misura.

Non e ancora giustificato trasformare queste tracce in volumi sotterranei.
Mancano una relazione verificata fra vibrazione osservata e sottosuolo,
parametri del mezzo, sorgente/strategia passiva e una soluzione praticabile
per il segnale diretto e il fondo. Il fondo privo di cavita disponibile nel
simulatore non e una seconda misura che abbiamo a Giza.

`TxTime` fornisce il tempo degli impulsi radar. Non identifica automaticamente
il tempo zero di un'onda acustica rilevabile. La sorgente Ricker isolata e nota
del dimostratore 3D non equivale al treno di impulsi reale del satellite:
servono generazione termoelastica, energia e risposta temporale verificabili.

Date diverse non consentono di triangolare le tre componenti dello stesso
moto istantaneo: le onde e le sorgenti possono essere cambiate. Simulare piu
LOS della medesima onda e un esperimento simultaneo ideale. Per passaggi reali
servono ipotesi aggiuntive, ad esempio stabilita dei parametri modali, e la
validazione deve riguardare quelle ipotesi.

Questo non esclude in generale l'imaging passivo: la correlazione di rumore
ambientale puo contenere informazione di propagazione se osservazioni e
ipotesi lo consentono. Non dimostra che i pochi secondi disponibili qui siano
sufficienti. [Shapiro et al., 2005](https://doi.org/10.1126/science.1108339).
Una verifica sperimentale piu recente mostra anche come una sorgente isolata
possa alterare i tempi e le dispersioni ricavati dalle correlazioni:
[Schippkus, Snieder e Hadziioannou, 2022](https://seismica.library.mcgill.ca/article/view/195).

Per il primo anello, esiste gia una validazione su riflettori vibranti con
misure simultanee a terra; il confronto corretto e con una procedura di
questo tipo, non con il riconoscimento visivo di camere:
[Vattulainen et al., 2026](https://doi.org/10.1109/ACCESS.2026.3652346).
