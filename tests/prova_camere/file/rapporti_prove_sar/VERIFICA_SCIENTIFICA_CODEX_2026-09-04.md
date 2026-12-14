# Verifica scientifica indipendente del dossier Biondi-Malanga

Data della verifica: 4 settembre 2026.

**Aggiornamento successivo:** i nuovi controlli positivi e le correzioni alle
nostre conclusioni sono raccolti in
[Due controlli fisici e il collegamento che manca](02_nostri_conti/validazione_fisica/SINTESI.md).
Distinguere sempre il nostro surrogato dal programma degli autori e le
simulazioni dalla verifica sul sito reale.

## Verdetto immediato

- **IMPRECISO - descrizione del metodo nel dossier.** La divisione in due stadi e corretta, ma manca il passaggio decisivo pubblicato dagli autori: `Y` e una serie complessa di spostamenti stimati mediante coregistrazione/pixel tracking. Il "modulo" mostrato nelle figure e il modulo del tomogramma finale `h`, non una licenza a sostituire `Y` con il modulo di prodotti interferometrici.
- **FALSO - gli script 80-84 sono una replica del metodo pubblicato.** Costruiscono `Y_k = S_{k+1} conj(S_k)`, applicano `abs(Y)-media`, usano un `Kz` adimensionale arbitrario e non eseguono il pixel tracking. Testano un surrogato diverso.
- **FALSO - il dossier ha dimostrato che il segnale vero non supera lo shuffle.** La soglia `vero/shuffle >= 3` non e un test a tre sigma. Con 999 permutazioni, Cheope Capella 4/10 rifiuta il null del surrogato (`p=0,003`). Questo non dimostra il sottosuolo: l'ordine contiene una risposta Doppler strumentale deterministica che lo shuffle distrugge.
- **FALSO - il divario di ampiezza e 17.826 volte.** Sono stati confrontati `23 nm` di moto fisico con `0,41 mm` di spostamento apparente nell'immagine senza applicare al primo velocita e fattore `R/V`. Il margine teorico favorevole e circa `4x` nel tratto Peterson valido 5-10 Hz, non `17.826x`.
- **CONFERMATO - il metodo pubblico non sostiene scientificamente le strutture dichiarate.** Mancano un modello elastodinamico diretto, parametri riproducibili, dati e codice, calibrazione della profondita, incertezza, null validi e una validazione cieca con verita a terra. Le formule pubblicate contengono inoltre errori dimensionali, matriciali e aritmetici.
- **IMPRECISO - "i nostri conti smentiscono definitivamente Biondi".** I conti e i sintetici mostrano che le immagini ottenute dal surrogato non sono diagnostiche del sottosuolo. Non falsificano un algoritmo privato diverso e non provano che sotto Giza non esistano strutture.
- **FALSO - il lavoro Biondi-Malanga e oggi una dimostrazione scientifica valida.** Le conclusioni vanno oltre cio che i dati e il modello pubblicato consentono. La rivista ha ritirato l'articolo dichiarando che un'indagine ha confermato gravi difetti metodologici ed errori statistici che ne compromettono le conclusioni. La notice non elenca pero i singoli errori: [MDPI, 10 agosto 2026](https://www.mdpi.com/2072-4292/18/16/2679).

Il giudizio non equivale a dire che le strutture dichiarate siano certamente assenti. La loro esistenza e **NON VERIFICABILE** con il materiale reso pubblico e richiede geofisica indipendente o riscontro diretto.

## 1. Metodo ricostruito dalle fonti degli autori

La catena descritta nel paper e la seguente:

1. Da una singola SLC focalizzata si costruiscono coppie master/slave di sotto-bande Doppler traslate lungo lo spettro (`01_loro/paper_2022_pagina_MDPI.txt:152-202`).
2. Per ogni posizione spettrale si stima lo shift sub-pixel fra master e slave mediante pixel tracking/coregistrazione (`...MDPI.txt:320-338`).
3. Gli shift istantanei alimentano il vettore complesso `Y=[y(1),...,y(k)]` (`...MDPI.txt:421-437`). Il paper non specifica in modo riproducibile come combinare shift di azimut e range in ciascun `y(k)`.
4. Si postula `Y=A(Kz,z)h(z)` e si calcola `h=A^dagger Y`, con `Kz_i=4*pi*Bperp_i/(lambda*r_i*sin(theta))` (`...MDPI.txt:441-501`).
5. Le figure sono dette "tomography magnitude images" (`...MDPI.txt:611`). Si rappresenta quindi naturalmente `|h|`, non `A^dagger |Y|`.

**CONFERMATO - il primo stadio ha antecedenti reali.** Il micro-Doppler e la stima di moto da sotto-aperture SAR sono tecniche reali su bersagli che si muovono in modo misurabile.

**IMPRECISO - "il primo stadio non e in discussione".** La validita generale della tecnica non valida automaticamente la specifica stima su roccia quasi ferma, ne il correlatore semplificato del dossier. Servono sensibilita, coerenza e controllo positivo sullo stesso osservabile.

**FALSO - il secondo stadio ha nel paper un modello fisico sufficiente.** Non e derivato alcun operatore elastodinamico che colleghi cavita, materiale, sorgente, propagazione, attenuazione, riflessioni e moto superficiale osservato. La matrice `A` e una steering matrix TomoSAR a cui viene inserita una lunghezza d'onda acustica, senza una funzione di Green del mezzo.

**FALSO - il modello lineare e coerente come scritto.** `A` e dichiarata `k x F`, `Y` e `k x 1`, ma `h` e dichiarata `1 x F`, per cui `Ah` non e definito. La matrice visualizzata ha inoltre orientamento `F x k`. Una trasposizione puo correggere il refuso, non il modello fisico mancante (`...MDPI.txt:441-485`).

**FALSO - la scala pubblicata e calcolata correttamente.** Nel preprint `6000/12500=0,48 m`, `A=42 km` e `delta_z=3,71 m` sono coerenti (`paper_2022_RemoteSensing_testo.txt:671-685`). Nella versione pubblicata viene scritto `6000/25000=0,24 m`, pur dichiarando `f=12500 Hz`, e si dice `A=42 km` usando poi `2*84000` al denominatore: il risultato `0,92 m` beneficia di due fattori due ingiustificati (`paper_2022_pagina_MDPI.txt:503-521`).

**FALSO - i parametri di acquisizione pubblicati sono internamente compatibili.** `PRF=2 kHz` implica `PRT=0,5 ms`, non `0,23 ms`; quest'ultimo implica circa `4,35 kHz` (`...MDPI.txt:1129-1143`).

**CONFERMATO - manca una validazione controllata.** Il referee piu tecnico chiese ampiezza minima, direzione del moto, contributi laterali, multipath, assi metrici e un esperimento su bersaglio noto; osservo anche che gli overlay apparivano scalati a occhio (`01_loro/peer_review_report.txt:857-868`). Un altro referee dichiaro di non saper valutare le equazioni (`:827-833`); un terzo disse che la validita richiedeva scavi o altra geofisica (`:834-840`).

**CONFERMATO - gli stessi autori ammettono il limite di validazione.** Il paper dice che solo una conferma sul campo puo validare l'ipotesi (`...MDPI.txt:881-887`) e che il metodo non distingue ancora pieno e vuoto (`:840`).

**CONFERMATO - la riproducibilita originale non e possibile.** Il paper identifica parzialmente le acquisizioni per data, orbita, beam e polarizzazione (`...MDPI.txt:1145-1160`), ma non fornisce product ID/checksum, associazione scena-tomogramma, dati, codice o parametri completi e dichiara `Data Availability: Not applicable` (`:899-905`). Non posso verificare le SLC COSMO-SkyMed originali ne il software privato.

**IMPRECISO - narrativa della sorgente.** Nel paper il moto deriva da rumore sismico, Cairo e vento (`...MDPI.txt:332-338`). Nelle conferenze Biondi aggiunge conversione fotone-fonone e paragona i burst radar alla dinamite (`01_loro/conferenza_spoleto_2026-07-27_GIZA_punta_iceberg.md:635-656`). Nessuna delle due sorgenti e quantificata nel modello diretto.

## 2. Audit dei dieci calcoli

### 1. Geolocalizzazione e layover

**CONFERMATO.** `138,7*cos(38,58 gradi)=108,43 m`; diviso per `0,249827 m` fa `434,0` campioni di slant range. Equivalentemente il layover in ground range e `138,7/tan(38,58 gradi)=173,87 m`, cioe circa `434,0` colonne da `0,4006 m`. Il valore RPC riportato di circa 432 differisce di due campioni ed e compatibile con quota/altezza e proiezione RPC non approssimate. Questo verifica geometria e geocodifica, non il sottosuolo.

### 2. Campionamento e frequenza massima

**CONFERMATO - aritmetica.** Con l'approssimazione scelta, `B_D=0,8*7264/0,0450=129,1 kHz`, `sqrt(B_D*T)` e circa `2060`, `f_N=N/(2T)` da `0,365 Hz` per `N=24` a `31,3 Hz` per `N~2059`; servirebbero circa `821.725` campioni in 32,869 s per Nyquist a 12,5 kHz. Il CPHD Capella ha un tetto grezzo di circa `5,1 kHz`; il `PRF=2 kHz` del paper darebbe `1 kHz`.

**IMPRECISO - "2059 istantanee indipendenti".** E un limite tempo-banda ottenuto imponendo una particolare partizione; le finestre al 50% del codice sono correlate, non istantanee indipendenti. Inoltre nel paper `12,5 kHz` viene anche scelto come parametro di scala acustica, non dimostrato come frequenza temporale effettivamente stimata.

**CONFERMATO - incompatibilita osservativa.** Se `12,5 kHz` rappresenta davvero una vibrazione da misurare impulso per impulso, e sopra Nyquist sia nei CPHD aperti sia nei parametri PRF pubblicati.

### 3. Amplificazione `R/V`

**CONFERMATO con condizioni.** Per moto radiale lento, lo shift azimutale e `Delta x = v_r R/V`. `754210/7263,6=103,83 s`; per `A=1 mm`, `f=0,2 Hz`, lo spostamento picco-picco ideale e `2*(2*pi*f*A)*R/V=260,96 mm`. Finestra finita, media di sotto-apertura, orientamento del moto e decorrelazione ne riducono la risposta.

### 4. Attenuazione elastica

**CONFERMATO - formula e numeri condizionati.** Per un mezzo omogeneo constant-Q, la perdita di ampiezza e `8,6859*pi*f*L/(Qv)` dB. Con i valori assunti si ottengono calcare `0,955 / 9,55 / 95,5 / 1193,8 dB` e granito `0,0637 / 0,637 / 6,37 / 79,6 dB` a `10/100/1000/12500 Hz`.

**IMPRECISO - conclusione universale.** `Q`, velocita, percorso e conversioni non sono misurati a Giza. Il doppio percorso e pertinente alla narrativa radar-attiva, non necessariamente a ogni possibile sorgente ambientale. "Dove torna non risolve, dove risolve non torna" e un buon vincolo qualitativo, non una dimostrazione per ogni mezzo o inversione con priori.

### 5. Bilancio delle ampiezze

**IMPRECISO - `23 nm`.** L'integrazione del modello NHNM Peterson nel suo intervallo documentato 5-10 Hz da `22,50 nm RMS`, quindi il numero e buono. Il dossier lo ottiene pero trattando `5,1e-17 m^2/Hz` come costante da 5 a 15 Hz; il modello Peterson termina a 10 Hz. Fonte primaria: [USGS OFR 93-322](https://pubs.usgs.gov/publication/ofr93322).

**CONFERMATO - aritmetica della formula scelta per `0,41 mm`.** La formula scritta produce `0,00906` celle e circa `0,41 mm`. Una forma pubblicata comunemente, senza l'ulteriore `1/sqrt(2)`, darebbe circa `0,0128` celle o `0,58 mm`; in ogni caso e un limite ideale assunto con `gamma=0,95`, 100 punti indipendenti e oversampling ideale, non la precisione misurata del correlatore usato.

**FALSO - `17.826x = 85 dB`.** `23 nm` e spostamento fisico; `0,41 mm` e shift apparente. Integrando il NHNM 5-10 Hz, la velocita RMS e circa `0,99 micrometri/s`; moltiplicata per `R/V` produce `0,103 mm` di shift apparente. Il rapporto ideale e quindi circa `0,41/0,103=4,0`, cioe `12 dB`. Estendendo l'approssimazione costante del dossier a 15 Hz si ottengono circa `0,153 mm`, quindi `2,7x` o `8,5 dB`.

**IMPRECISO - anche `4x` non e una soglia operativa esatta.** E un limite superiore favorevole al segnale prima della media temporale: le sotto-aperture usate dal tracker arrivano a Nyquist `0,49-0,98 Hz`, quindi non ricostruiscono direttamente la banda 5-10 Hz e la finestra ne attenua la velocita media. Per una soglia corretta serve propagare lo spettro attraverso le finestre effettive e misurare probabilita di rivelazione/falso allarme.

**CONFERMATO - dispersioni misurate, ma IMPRECISO chiamarle soglia.** Rieseguendo `18_precisione.py` risultano `80,95 mm` con 32 sotto-aperture e `60,62 mm` con 64. Sono la dispersione spaziale/temporale degli shift selezionati in quella ROI, comprendono bias e scena, e non sono da sole una curva ROC di rivelazione. Rispetto allo shift NHNM ideale di circa `0,1 mm`, indicano comunque centinaia di volte di margine mancante nella realizzazione concreta.

**FALSO - controllo positivo end-to-end riuscito.** `24_controllo_positivo.py` recupera grossolanamente il solo span picco-picco da circa 1 mm in su, ma la correlazione con la forma d'onda e circa zero; non attraversa pixel tracking, `abs(Y)-media`, inversione e statistica finale. `13_valida_sintetico.py` produce errori da centinaia a centomila per cento su bersaglio ideale. Manca un controllo positivo dell'intera catena finale.

### 6. Formula della profondita

**CONFERMATO - aritmetica di `CALCOLI.md` come scritta.** Con denominatore complessivo `2A=84000 m`, `v/f=0,48 m` e `R=650 km`, `delta_z=3,714 m`; le varianti sono `2,476 / 1,548 / 0,929 / 0,248 m`, e a 30 Hz `1031,75 m`.

**FALSO - coerenza fra documenti e script.** `19_sensibilita.py` definisce invece `A=84000 m` e divide ancora per `2A`, ottenendo `1,857 m`, non `3,714 m`. Il paper pubblicato usa una terza combinazione e dichiara `0,92 m`.

**FALSO - `delta_z` e automaticamente "metri per bin".** La formula e presentata come risoluzione, non come passo della griglia o calibrazione assoluta. I 256 bin del codice sono zero-padding/interpolazione di 31 valori e restano `z in [-1,1]` senza unita.

**IMPRECISO - "648 m diventa 432/270/162/43 m".** Il rapporto lineare con `v/f` e corretto se si conserva lo stesso indice di profondita e la stessa formula. Non e documentato che i 648 m di Chefren siano stati ottenuti con quella identica griglia; quindi il ricalcolo dimostra non-identificabilita della scala, non ricalibra un dato originale verificabile.

### 7. Contrasto e shuffle

**CONFERMATO - output salvati.** I valori `1,529`, `1,192`, `1,283` ecc. sono riproducibili per la catena surrogata.

**FALSO - criterio `3x`.** Tre volte un rapporto `max/mediana` non significa tre deviazioni standard e non e un criterio comune universale. Non e nel paper. Con 8-10 permutazioni il p-value minimo corretto e rispettivamente `1/9` o `1/11`.

**FALSO - "nessuna scena supera il null".** Ricalcoli con pixel completi danno:

| Scena | Permutazioni | Osservato | Null media +/- sd | p unilaterale |
|---|---:|---:|---:|---:|
| Capella Cheope 4/10 | 999 | 1,529 | 1,197 +/- 0,086 | 0,003 |
| Capella Chefren | 249 | 1,509 | 1,198 +/- 0,086 | 0,004 |
| Capella Cheope 16/9 | 249 | 1,533 | 1,199 +/- 0,099 | 0,016 |
| Capella deserto | 249 | 1,331 | 1,214 +/- 0,101 | 0,160 |
| Umbra Chefren | 999 | 1,317 | 1,250 +/- 0,098 | 0,247 |

**FALSO - lo shuffle conserva tutte le statistiche rilevanti.** Conserva valori e pixel, ma distrugge l'inviluppo di guadagno dipendente dall'indice Doppler, l'eteroschedasticita per `k` e le correlazioni create dalle finestre sovrapposte. I profili medi di `|Y_k|` di Cheope, deserto, seconda scena e Chefren correlano `0,9987-0,9995`. Un rigetto dello shuffle puo quindi essere interamente strumentale.

### 8. "Blu" e luminosita

**CONFERMATO ma riferito a una pipeline diversa.** `r=0,92506` si riproduce usando `|Y|` senza rimozione della media. La catena finale `|Y|-media` da `r=0,89222`; la fase da `-0,07109` senza rimozione della media e `-0,09364` con rimozione.

**IMPRECISO - inferenza causale.** La forte correlazione e attesa perche il prodotto interferometrico scala come il quadrato dell'ampiezza locale e manca una normalizzazione di coerenza. Dimostra che la luminosita e un grande confondente; non dimostra da sola che ogni zona blu sia solo ombra e mai un vuoto.

### 9. Gravimetria

**CONFERMATO - ordine di grandezza.** `80^3*2500=1,28e9 kg`; trattando la cavita come massa puntiforme con centro a `688 m`, `GM/r^2=1,805e-7 m/s^2=18,05 microGal`. L'approssimazione puntiforme e adeguata all'ordine di grandezza.

**CONFERMATO - sensibilita strumentale, IMPRECISO - rilevabilita sul sito.** Strumenti e procedure di alta precisione operano nell'ordine di pochi microGal; NOAA riporta `1,1 microGal` come accuratezza stimata FG5 ([NOAA](https://repository.library.noaa.gov/view/noaa/61802/noaa_61802_DS1.pdf)). Separare un'anomalia larga e profonda da geologia, quota, falda e deriva richiede pero un survey progettato: `18 microGal` teorici non garantiscono una scoperta sul campo.

### 10. Potenza radar al suolo

**CONFERMATO - aritmetica condizionata.** Le due ipotesi producono `2,98 microW/m^2` e `0,094 microW/m^2`; i rapporti rispetto a `1000 W/m^2` sono circa `3,36e8` e `1,06e10`.

**NON VERIFICABILE - parametri del trasmettitore.** Il dossier non documenta che potenza, duty cycle e guadagno siano quelli delle acquisizioni effettive.

**IMPRECISO - confronto col Sole.** Irradianza ottica broadband e impulso radar coerente non hanno la stessa frequenza, assorbimento o meccanismo di accoppiamento. Il confronto mostra che l'energia media e piccola, ma non e da solo un limite quantitativo sulla conversione fononica. Servirebbero coefficiente di assorbimento, efficienza di conversione e risposta meccanica misurata.

## 3. Audit della pipeline e dei quattro risultati richiesti

### Pipeline

**FALSO - `Y` corretto.** `80_modulo_completo.py:15-21` usa prodotti interferometrici a lag zero e multilook, non shift stimati dal coregistratore. `08_pixeltracking.py` esiste, ma non alimenta gli script 60, 80, 81, 82 o 84.

**IMPRECISO - sotto-aperture fedeli.** Con `n=6500,N=32`, `05_pipeline.py` usa finestre Hanning di 393 bin sovrapposte al 50%, circa il 6% della banda. Il paper descrive coppie master/slave larghe circa meta banda e traslate.

**FALSO - tomogramma fisico.** `Kz=4*2*pi*k/K` non usa baseline, lunghezza d'onda, range, angolo o traiettoria. `z` e adimensionale. L'operazione e un matched filter/aggiunto, non una pseudoinversa fisicamente calibrata.

**FALSO - sottrazione della media documentata.** `abs(Y)-mean(abs(Y))` non compare nelle fonti. Impone `h(0)=0`, genera tacca e sidelobe e, rendendo reale l'ingresso, forza la simmetria `|h(-z)|=|h(z)|`.

**CONFERMATO - allineamento interno del surrogato.** Shape, reshape e multilook sono coerenti: `SLC -> (32,6500,800) -> Y (31,812,400) -> tomo (256,812,400)`. Ho verificato che `cheope_Y.npz` coincide bit per bit con `Y_from` sulla porzione ricalcolata.

**FALSO - sign flip come esperimento.** Dopo aver reso reale `Y`, l'identita del profilo al cambio di segno e una tautologia Fourier, non una scoperta empirica sull'asse sopra/sotto.

### Risultato 1: rimescolamento

**CONFERMATO - appaiamento meccanico nel surrogato.** Stessi pixel, stessi valori e stesso operatore; cambia l'associazione fra le 31 righe gia derivate e `Kz`.

**FALSO - conclusione del dossier.** Il test non usa il `Y` pubblicato, il null non e exchangeable per la risposta spettrale dipendente da `k`, la soglia `3x` e arbitraria e diverse scene Capella mostrano invece una differenza statisticamente significativa. Il risultato non conferma Biondi: mostra soprattutto che il surrogato conserva ordinamento strumentale.

**CONFERMATO numericamente ma IMPRECISO - "le colonne restano, correlazione 0,86".** Lo script integra prima su profondita e range e correla un profilo azimutale 1D di 400 punti, in una ROI rigida diversa da quella delle figure, mediando cinque shuffle. Sullo stesso ritaglio le correlazioni 2D sono circa `0,65-0,79`, non `0,86`. Inoltre il contrasto globale media 324.800 pixel e puo diluire qualunque struttura locale.

### Risultato 2: deserto

**CONFERMATO - numeri.** I profili del surrogato correlano `0,939` Capella, `0,915` Umbra, `0,943/0,998` per Chefren/deserto e `0,9994` diga/terreno.

**IMPRECISO - interpretazione.** I 256 campioni sono una DTFT sovracampionata di soli 23/31 valori, duplicata per simmetria, e condividono quasi lo stesso inviluppo Doppler. Le ROI non sono appaiate per luminosita, layover, tessitura o SNR, e "deserto senza cavita" non ha verita a terra. E un forte controllo di non-specificita del disegno, non una falsificazione dell'algoritmo pubblicato.

### Risultato 3: dato grezzo

**CONFERMATO - calcolo numerico limitato.** Rieseguendo `36_microdoppler_controllo.py`, l'energia media dei gruppi estremi e `22063,5` contro `29,8`, circa `740x`. Dopo normalizzazione separata alla mediana, i rapporti forti/deboli sono `0,931`, `0,853`, `0,969`, `0,997` nelle bande 50-200, 200-500, 500-1000 e 1000-2750 Hz. Il file fornito arriva a `2750,4 Hz`, non esattamente 2741.

**IMPRECISO - "stessa curva".** Le forme sono molto simili in media, ma non identiche; oltre 2 kHz la correlazione bin-per-bin e circa `0,10` perche domina il rumore. Sotto 50 Hz i gruppi differiscono (`1,84` nello script completo).

**FALSO - causalita dimostrata "e la piattaforma, non la pietra".** Le celle sono bin di range che aggregano l'intera striscia iso-range prima della focalizzazione azimutale, non pixel localizzati sulla piramide. Il test esclude una grande differenza media fra gruppi di potenza nel range osservato; non localizza la sorgente, non misura la sensibilita a una componente debole e non copre 12,5 kHz.

### Risultato 4: sintetico

**CONFERMATO - numeri salvati.** `r=0,949317` sulla sezione, `0,957700` sulle colonne, `0,914972` sul profilo z; senza inviluppo spettrale `0,897295 / 0,946437 / 0,755591`. Il seed non e fortunato: 20 repliche danno `0,9477 +/- 0,0055` sulla sezione filtrata e `0,8899 +/- 0,0084` prima dello smoothing.

**CONFERMATO ma statisticamente debole - contrasto sintetico.** `1,298537 / 1,213807 = 1,069805` e corretto, ma la media shuffle usa soltanto sei permutazioni (`sd` circa `0,0666`, errore standard circa `0,027`).

**IMPRECISO - "puro rumore con solo due proprieta".** Il rumore iniziale e gaussiano complesso e non copia la fase reale, ma riceve una mappa `b` di circa 5,2 milioni di valori estratta dalla stessa ROI e quasi alla stessa scala del multilook, oltre a 6500 valori dell'inviluppo spettrale. Il filtro crea anche covarianza azimutale.

**FALSO - "correlazione sull'intera immagine".** `84_sintetico_catena.py:26` prende solo meta asse z, righe `250:750`, media 40 colonne range e filtro `7x13`. La correlazione e `0,7616` sul volume 3D, `0,6479` sul sottovolume, `0,8918` dopo la media range e `0,9493` dopo smoothing. Tolti i profili marginali di riga e colonna dalla sezione filtrata resta `0,6262`.

**CONFERMATO - sufficienza degli artefatti.** Usando l'inviluppo del deserto al posto di Cheope si ottiene ancora circa `0,950`; gli inviluppi Cheope/deserto correlano `0,9967`. Spostando la mappa di luminosita di 1000 righe, la correlazione delle colonne crolla da circa `0,967` a `-0,023`. Quindi il surrogato dimostra bene che radiometria superficiale e risposta spettrale bastano a generare colonne e bande simili.

**IMPRECISO - esclusione del sottosuolo.** Una prova di sufficienza e non-identificabilita non dimostra che nel dato reale non possa coesistere una componente fisica piu debole. Soprattutto, vale per la pipeline `abs(interferogramma)`, non per il pixel tracking pubblicato.

## 4. Dati, provenienza e riproducibilita

**CONFERMATO.** Tutti i dieci file locali elencati in `FILE_USATI_con_checksum.md` hanno byte e SHA-256 dichiarati.

**CONFERMATO.** I principali risultati JSON/NPZ sono ricalcolabili con l'ambiente `~/sar/venv` e gli script copiati oggi in `~/sar/code` coincidono con le copie del dossier per i file principali.

**IMPRECISO.** Gli script del dossier importano ed eseguono file assoluti da `~/sar/code`; la cartella non e quindi autosufficiente e le copie potrebbero divergere in futuro.

**FALSO - inventario Umbra in `01_loro/dossier_dati_aperti.md`.** Le righe 117-128 dicono che Umbra non ha scene Giza, mentre `FILE_USATI_con_checksum.md:11-14` fornisce URL pubblici funzionanti della cartella `Pyramids of Giza` e i file sono presenti/verificati. Questa nota va corretta, pur non alterando i test gia eseguiti.

**FALSO - attribuzione della frase sul modulo.** `00_LEGGIMI_PRIMA.md:43-46` la attribuisce a Malanga nella conferenza di Spoleto. La frase presente nel materiale e pronunciata da Biondi in `conferenza_citta_nascosta_atto_finale.txt:135-136`; parla di "modulo della fase" e rappresentazione del modulo finale in modo ambiguo. Non descrive `abs(Y)-media`.

**NON VERIFICABILE.** I dati COSMO-SkyMed e il programma usati nel paper 2022 non sono pubblici. I risultati Capella/Umbra non sono una replica degli input originali.

## 5. Confronto con la replica precedente

Ho letto `04_replica_precedente/` solo dopo l'audit sopra.

**CONFERMATO - accordo.** Ricostruisce correttamente pixel tracking, `Y` complesso, `h=A^dagger Y` e modulo finale; individua l'assenza di calibrazione, gli errori `0,48/0,24 m` e `42/84 km`, la carenza di verita a terra e la non ripetibilita dei dettagli.

**IMPRECISO - accordo con una correzione.** La sua implementazione del tracking e piu vicina al front-end pubblicato rispetto agli script 80-84 e i controlli su scena sintetica, deserto e due acquisizioni mostrano che le ricostruzioni scelte non sono specifiche del sottosuolo. Il vecchio test sulle camere note non e invece valido come localizzazione: proietta nel raster la quota interna della cavita, mentre l'ipotesi del metodo richiede di osservare la superficie esterna sovrastante. Il protocollo corretto, documentato nell'addendum e in `03_codice/validazione_stadi/`, fallisce il bersaglio cieco e la ripetizione indipendente.

**IMPRECISO - "implementazione della catena degli autori".** Anche la replica precedente deve scegliere numero e forma delle sotto-bande, correlatore, combinazione degli shift, integrazione, `Kz`, zero e scala. E una implementazione plausibile/favorevole, non la replica esatta di un metodo sufficientemente specificato.

**IMPRECISO - risoluzione geometrica di 5,7 km come confutazione totale.** E un argomento forte contro l'uso della formula TomoSAR elettromagnetica con baseline lungo-traccia; non confuta da solo una ipotetica inversione elastodinamica in cui la profondita sia codificata nel moto superficiale. Quest'ultima resta pero assente dal paper.

**FALSO - bilancio di ampiezza espresso come confronto diretto tracking/moto.** Anche la replica precedente confronta in piu punti spostamento fisico con dispersione dello shift d'immagine senza applicare coerentemente `v_r R/V`. L'ordine di grandezza del deficit concreto resta grande, ma non con i rapporti pubblicati.

**IMPRECISO - certezza "alta" che nessun metodo possibile produca informazione.** E alta la certezza che il paper e le implementazioni fornite non giustifichino le conclusioni. Non e alta, con dati e software originali assenti, la certezza di aver falsificato ogni possibile algoritmo elastodinamico non pubblicato.

## 6. Migliore obiezione di un ingegnere radar favorevole a Biondi

> Non avete implementato il nostro estimatore. Mancano le coppie master/slave larghe e traslate, la coregistrazione SARPROZ sovracampionata, il vettore complesso degli shift, i `Kz` geometrici e la nostra calibrazione. Avete preso prodotti interferometrici, buttato la fase prima dell'inversione e trasformato la radiometria; il sintetico riceve inoltre la mappa esatta della piramide. Avete falsificato il vostro codice, non il nostro metodo.

**CONFERMATO - questa obiezione regge pienamente contro il dossier attuale presentato come replica o confutazione diretta.** E il punto piu importante da correggere pubblicamente.

**FALSO - questa obiezione convalida le strutture dichiarate.** Un algoritmo non pubblicato non e evidenza scientifica. Restano senza risposta il forward model, le unita, la scala, l'attenuazione, la sensibilita, i parametri contraddittori, i dati/codice assenti e la validazione cieca.

## 7. Perche grafici e video sembrano mostrare davvero pozzi e camere

**CONFERMATO - le forme sono reali come output grafico.** Non sono necessariamente immagini inventate: una trasformata di dati SAR reali produce strutture visive ripetibili.

**CONFERMATO - le colonne possono seguire la superficie.** Nella pipeline del dossier l'ampiezza locale entra quadraticamente e viene estesa lungo z; punti brillanti, ombre e layover generano strisce verticali legate alla geometria del monumento.

**CONFERMATO - le bande possono seguire il processore.** Finestre, supporto Doppler, campioni iniziali/finali deboli, sottrazione della media e modulo producono lobi orizzontali comuni a piramide, deserto e sintetico.

**IMPRECISO - ripetizione fra satelliti uguale indipendenza fisica.** Sensori SAR diversi condividono geometria, finestratura, speckle, layover e la stessa superficie monumentale; un artefatto sistematico puo ripetersi centinaia di volte.

**IMPRECISO - una sezione 2D equivale a un volume localizzato.** Gli autori stessi spiegano che nelle prime ricostruzioni contributi davanti, dietro, sopra e sotto entravano insieme; assemblare sezioni e overlay CAD non risolve automaticamente il problema fuori piano.

**CONFERMATO - la presentazione aumenta la salienza.** Modulo, palette, percentile/autoscale per pannello, smoothing, ritagli scelti dopo l'ispezione e overlay di forme attese trasformano bande e colonne generiche in oggetti molto convincenti all'occhio. Questo spiega la forza visiva senza richiedere frode.

**NON VERIFICABILE - motivo personale per cui continuano ad affermarlo.** Non ci sono dati per attribuire intenzioni. La spiegazione compatibile con le fonti e che interpretino la ripetibilita di artefatti sistematici come conferma, facciano affidamento su un algoritmo privato e su validazioni qualitative/NDA, e non applichino controlli ciechi capaci di separare superficie, processore e sottosuolo. Non ho elementi per dire che sappiano che il risultato e sbagliato.

## 8. Conclusione e correzioni necessarie

**FALSO - il lavoro Biondi-Malanga, nella forma pubblica, e scientificamente valido.** Non dimostra pozzi a 648 m, camere da 80 m o risoluzione metrica. Il difetto decisivo non e la sola attenuazione o un singolo null: manca un modello diretto verificabile che faccia della trasformata degli shift una profondita, e mancano calibrazione e validazione indipendente. Le equazioni e i parametri pubblicati sono inoltre contraddittori.

**IMPRECISO - il dossier attuale li ha gia smentiti con una replica fedele.** Ha trovato confondenti reali e importanti, ma gli script finali trasformano l'osservabile sbagliato e usano statistica non valida. Le conclusioni pubbliche devono essere ristrette a: "la descrizione pubblica non e riproducibile/validata e una pipeline surrogata genera forme analoghe da superficie e risposta radar".

Correzioni prioritarie al materiale gia pubblicato:

1. Ritirare `17.826x` e `85 dB`; sostituirli con il confronto coerente in velocita/shift e dichiararne tutte le ipotesi.
2. Ritirare la soglia `vero/shuffle >= 3` come criterio comune; pubblicare distribuzioni permutazionali, p-value, statistiche preregistrate e correzione per confronti multipli.
3. Non chiamare gli script 80-84 replica del metodo; chiamarli esplicitamente pipeline surrogata basata su prodotti interferometrici di ampiezza.
4. Descrivere `0,949` come correlazione di una sezione selezionata, mediata e filtrata, condizionata sulla mappa radiometrica della stessa ROI; interpretarla come sufficienza/non-identificabilita, non esclusione.
5. Limitare il micro-Doppler grezzo a un confronto di bin di range fino a circa 2,75 kHz; non attribuire causalmente il residuo alla piattaforma senza localizzazione e modello di sensibilita.
6. Correggere `0,925` contro `0,892`, l'incoerenza `A=42/84 km`, la confusione risoluzione/bin e l'inventario Umbra.
7. Il prossimo test decisivo deve implementare davvero il pixel tracking pubblicato, usare un forward model `h -> Y`, un controllo positivo end-to-end e dati hold-out/blind con geometria nota. Se gli autori non rendono disponibili parametri, codice e risultati grezzi, la conclusione corretta resta "non verificabile e non validato", non "replicato e definitivamente falsificato".
