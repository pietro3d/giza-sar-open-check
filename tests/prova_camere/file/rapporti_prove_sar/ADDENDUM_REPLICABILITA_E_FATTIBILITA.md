# Addendum: replicabilita e fattibilita nel caso favorevole

Data: 4 settembre 2026.

**Aggiornamento successivo:** leggere prima
[Due controlli fisici e il collegamento che manca](02_nostri_conti/validazione_fisica/SINTESI.md).
Sono stati costruiti controlli positivi radar e acustici. Le precedenti
conclusioni generali su impossibilita, ritaglio prima della FFT, Nyquist e
uguaglianza delle mappe fra passaggi sono ristrette o corrette in quella nota.
Il testo sotto resta come storico: non e una replica del software privato
degli autori e non dimostra l'assenza di strutture sotto Giza.

Questo addendum distingue tre domande che non sono equivalenti:

1. Si possono produrre immagini simili a quelle mostrate nelle conferenze?
2. Si puo replicare esattamente il procedimento Biondi-Malanga?
3. Si puo progettare un esperimento valido per cercare strutture a 648 m?

## Verdetto breve

- **CONFERMATO - immagini qualitativamente simili sono riproducibili.** Una trasformazione di sequenze di sotto-aperture, seguita da modulo, contrasto, tagli e rendering 3D, puo generare strutture visivamente persuasive. Questo non identifica la causa fisica delle strutture.
- **FALSO - il lavoro originale e replicabile dal materiale pubblico.** Il paper pubblicato identifica parzialmente le acquisizioni per data, orbita, beam e polarizzazione, ma non fornisce product ID/checksum, associazione scena-tomogramma, parametri completi, definizione numerica di `Y`, calibrazione di profondita, regolarizzazione, ROI, scala colore e fusione 3D. Una nuova implementazione sarebbe una variante plausibile, non una replica.
- **FALSO - il metodo pubblicato e oggi valido per vedere sotto la piramide.** Puo, in linea di principio, stimare moto superficiale sufficientemente grande. Non possiede un operatore fisico che renda quel moto una geometria sotterranea unica e metricamente calibrata.
- **IMPRECISO - granito, pilastri reali, falda vibrante e Cairo renderebbero valido il metodo.** Renderebbero piu plausibile che esista una risposta vibratoria misurabile, ma non risolvono sensibilita del radar, sorgenti ignote, risoluzione, ambiguita e scala di profondita.
- **CONFERMATO - la domanda scientifica puo essere resa valida.** Richiede pero un esperimento geofisico nuovo, con array a terra, sorgenti o rumore caratterizzati, un modello elastodinamico e una validazione cieca. Non basta cambiare una costante o una FFT nel software.

## Cosa aggiungono davvero le conferenze

**CONFERMATO.** Le conferenze dicono che da una SLC si ricava una sequenza di immagini, si stima la vibrazione superficiale e si applica una trasformata di Fourier lungo una linea (`01_loro/conferenza_biondi_intervento_separato.txt:30-34`; `01_loro/conferenza_citta_nascosta_atto_finale.txt:134`).

**FALSO.** Queste indicazioni non costituiscono una specifica eseguibile. Mancano numero, forma e sovrapposizione delle sotto-aperture; master/slave pairing; coregistratore; definizione numerica di `Y`; campionamento effettivo di `Kz` e mapping verso `z`; implementazione delle correzioni orbitali e topografiche; regolarizzazione; coordinate delle sezioni; normalizzazione; scala di profondita; soglie; colormap; algoritmo di fusione 3D.

**CONFERMATO.** In conferenza viene detto che il processing fu adattato per Cheope e poi modificato per andare piu in profondita, che si scelgono tagli e angoli differenti e che il modello 3D deriva dall'aggregazione di molte tomografie (`01_loro/joe_rogan_2443_biondi_2026-01-23.txt:6-8,18`; `01_loro/conferenza_spoleto_2026-07-27_GIZA_punta_iceberg.md:200`). Queste liberta, se scelte dopo aver visto l'output, impediscono un test cieco.

**FALSO.** Paper e conferenze non descrivono un unico esperimento fisico. Il paper e passivo: le vibrazioni derivano da rumore sismico, vento, Cairo e Nilo (`01_loro/paper_2022_RemoteSensing_testo.txt:171-180,223-229`). La conferenza propone anche un sistema attivo: fotoni radar convertiti in fononi, propagazione nel sottosuolo e burst radar equivalenti alla dinamite (`01_loro/conferenza_biondi_intervento_separato.txt:35-43`). I due casi richiedono sorgenti, tempi di propagazione e operatori differenti.

**NON VERIFICABILE.** In conferenza si parla di una replica in corso con Howard Zebker a Stanford, ma non viene presentato un risultato. Non ho trovato una pubblicazione o un rapporto tecnico di Stanford che confermi una replica conclusa. Un accesso sotto NDA, anche se reale, non e ancora una replica scientifica pubblica.

## Verifica dei video pubblici e parametri operativi

La ricerca e stata estesa ai principali video pubblici indicizzati al 4 settembre 2026, inclusi `UrC0mrWFVo4` (Spoleto), `wH792ihvbhk` (La citta nascosta - atto finale), `bM8vzUUZdVM` e il solo intervento tecnico `erpkdSGiw2c`, oltre a `kIZw3wasi8M`, `xDpdJFlLpRE`, `dTSj72C1LD8`, `tBXwumUdr9g`, `PYN7gRYrI-w`, `4E0q4deWshY`, `Lz1ySixcj3A` e `bhaz6vd4nSI`. Questo controllo non puo dimostrare l'assenza in ogni video esistente, inclusi video privati, cancellati o non indicizzati.

**CONFERMATO.** I video aggiungono dettagli concettuali e alcuni valori: sotto-aperture Doppler, esempio di uso di meta banda/meta orbita, pixel tracking, compensazioni orbitali/atmosferiche/topografiche, linea tomografica, trasformata monodimensionale, modulo finale, scelta di viste a forte layover, velocita acustiche ipotizzate e modifica dei parametri per "andare piu in profondita". Nel segmento tecnico di *La citta nascosta - atto finale* le slide mostrano la focalizzazione range-Doppler standard, immagini Doppler RGB, esempi del Gran Sasso e del petrolio e le sezioni degli shaft. La slide chiamata "pipeline algoritmica" a circa `03:14` riguarda invece la ricostruzione/riconoscimento di volti (`Pix2Pix/CycleGAN`, `DeepFace/MediaPipe`, landmark, `ArcFace/Eigenface`), non la tomografia SAR.

**FALSO.** "Mostrano tutto il processo" significa che mostrano la successione logica e gli output, non una specifica eseguibile. Ne nel parlato ne nelle slide tecniche verificate compare un manifest che leghi ogni risultato a: product ID e checksum della SLC; numero effettivo delle sotto-aperture; centri, larghezze, finestre e overlap; coppie master/slave; patch, correlatore e interpolatore del pixel tracker; tensore complesso `Y`; `Kz` campione per campione; griglia e zero di profondita; inversore/regolarizzazione; ROI georeferenziata; normalizzazione, clipping e colorbar; regole di fusione e deformazione 3D. Il paper fornisce formule e alcuni metadati, ma `ND` e `Nc` restano simbolici e `PRF=2 kHz` e `PRT=0,23 ms` sono incompatibili se hanno il significato standard.

**FALSO nel senso forte.** Nel video `4E0q4deWshY`, a circa `19:28`, Biondi afferma che le modalita sono negli articoli e che chiunque puo replicare comprando le immagini. Gli articoli permettono di programmare una famiglia di procedure ispirate al metodo, non di riprodurre una figura specifica: mancano sia gli input identificati sia le scelte operative sopra elencate. Nel video tecnico `erpkdSGiw2c`, a `34:33`, "meta banda/meta orbita" e solo un esempio; non specifica finestra, passo, overlap o numero delle sotto-aperture del risultato di Giza.

**IMPRECISO.** Nello stesso video `4E0q4deWshY`, a `20:56-21:20`, Biondi dice che molte elaborazioni senza senso o dominate dal rumore sono state scartate e che sono state tenute quelle "andate bene". Questo non prova da solo una selezione impropria: un controllo qualita puo essere legittimo. Senza criteri di esclusione fissati prima, conteggio completo dei tentativi e risultati negativi, pero, introduce una liberta di selezione che impedisce di stimare il tasso di falsi positivi.

**IMPRECISO.** Nel podcast `kIZw3wasi8M`, a `30:24-32:51`, Biondi fornisce una spiegazione ulteriore della profondita: sarebbe prima un ritardo, con massimo ricavato dal tempo di integrazione spotlight di `12-15 s` diviso quattro, poi convertito in metri tramite la velocita del mezzo. Il video non definisce perche si divida per quattro, quale evento fissi il tempo zero, quale arrivo sia misurato, se il percorso sia singolo o andata-ritorno, ne il valore usato per il modello calcare-terreno.

**FALSO.** La durata osservata non e di per se un ritardo acustico. Un ritardo di propagazione richiede una sorgente con tempo noto o una funzione di Green recuperata con correlazioni e condizioni sufficienti. Con `v=4000 m/s`, un bersaglio a `648 m` darebbe `0,162 s` per un percorso singolo oppure `0,324 s` per andata-ritorno; il fatto che la sequenza duri circa `3 s` stabilisce al massimo una finestra temporale disponibile, non localizza il bersaglio. Con rumore urbano passivo e tempo di emissione ignoto, assegnare direttamente tempo a profondita non e identificato.

**CONFERMATO solo come aritmetica di portata non ambigua.** Se si ipotizzassero un impulso acustico noto, velocita uniforme `4000 m/s`, un'eco chiaramente identificata e percorso andata-ritorno, una finestra di `3 s` corrisponderebbe a una portata massima `v*t/2 = 6000 m`. Questo spiega l'ordine di grandezza "oltre 5 km" detto nel video. Non dimostra che il SAR abbia generato, separato o misurato quell'eco, ne stabilisce la risoluzione o l'unicita dell'immagine.

**NON VERIFICABILE.** Un'altra conferenza o una versione privata del software potrebbe contenere quei valori. Senza un riferimento preciso non posso escluderlo in assoluto. Il verdetto documentabile e piu ristretto: i principali materiali pubblici trovati non contengono una configurazione completa sufficiente a rifare un risultato specifico.

## Che cosa contiene davvero il paper pubblicato in *Remote Sensing*

**CONFERMATO - il paper non e privo di metodo o di dati numerici.** La versione pubblicata [DOI `10.3390/rs14205231`](https://doi.org/10.3390/rs14205231) presenta le equazioni del segnale SLC e delle sotto-aperture, pone `B_DL=B_CD/2`, descrive gli scorrimenti master-slave, introduce `Y`, la steering matrix `A(Kz,z)`, la pseudoinversa `h=A^dagger Y` e la formula di risoluzione `delta_T=lambda R/(2A)`. La Tabella 1 dichiara `9,6 GHz`, chirp `400 MHz`, Doppler `22 kHz`, `PRF=2 kHz`, `PRT=0,23 ms`, Spotlight, `15 s`, `7 km/s` e quota `650 km` (`01_loro/paper_2022_pagina_MDPI.txt:1129-1143`).

**CONFERMATO - le scene sono parzialmente identificabili.** La Tabella 2 elenca dodici acquisizioni CSG per data, direzione/orbita, beam e polarizzazione. Per la tomografia interna indica sei scene fra il 16 novembre 2021 e il 26 aprile 2022, beam 46 o 48, in `HH` o `VV` (`:1145-1160`). Questi dati possono permettere di cercare candidati nel catalogo ASI e correggono l'affermazione troppo forte che il paper non indichi affatto gli input.

**IMPRECISO - la Tabella 2 identifica senza ambiguita il dato di ogni figura.** Non fornisce product ID, satellite/unita CSG, ora, centro/footprint, livello di prodotto o checksum e, soprattutto, non associa ciascuna Figura 24-56 a una delle sei righe interne. Potrebbe essere possibile identificare le SLC interrogando il catalogo e confrontando i quicklook, ma questo passaggio non e eseguibile dal paper soltanto.

**FALSO - il paper fissa la configurazione numerica della pipeline.** `N_D`, `N_c`, `k`, `F`, `z_min` e `z_max` restano simbolici. Non sono dichiarati indici/centri delle sotto-aperture, finestra, gestione dei bordi, coppie master-slave, patch e search radius del pixel tracking, oversampling e interpolatore, criteri di qualita, vettore `Y`, `Kz` effettivi, inversione numerica/regolarizzazione, griglia `z`, coordinate georeferenziate delle linee, preprocessing SARPROZ, normalizzazione o trasformazioni CAD. I riferimenti al pixel tracking e il ringraziamento per SARPROZ restringono le possibili implementazioni, ma non forniscono i parametri dell'esperimento.

**FALSO - il calcolo pubblicato della scala e internamente coerente.** Il testo dichiara `f=12.500 Hz` ma calcola `lambda=6000/25.000=0,24 m`; dichiara mezza apertura `A=42.000 m` ma nella sostituzione usa `2*84.000 m`. Con i valori dichiarati nel testo il ricalcolo e

`lambda=6000/12500=0,48 m`,

`delta_z=0,48*650000/(2*42000)=3,714 m`,

non `0,92 m`. Il valore pubblicato `0,92 m` nasce dal raddoppio simultaneo e non spiegato sia della frequenza sia di `A`, quindi da un fattore quattro. Inoltre `15 s * 7 km/s = 105 km`, la cui meta e `52,5 km`, non `42` o `84 km`; un'apertura efficace differente sarebbe possibile, ma non viene derivata.

**FALSO - la tabella strumentale e coerente senza ulteriori definizioni.** `PRF=2 kHz` corrisponde a `PRT=0,5 ms`, mentre `PRT=0,23 ms` corrisponde a circa `4,35 kHz`. La tabella dichiara Doppler `22 kHz`, ma il calcolo successivo parla di SLC sintetizzata a `24 kHz`. In Spotlight una processed Doppler bandwidth puo richiedere interpretazioni specifiche e non deve essere confusa automaticamente con la PRF; il paper non spiega pero queste discrepanze ne il campionamento temporale attribuito al micro-moto.

**CONFERMATO - il paper consente una replica concettuale. FALSO - consente la replica esatta delle figure.** Un ricercatore puo implementare una pipeline ragionevole con mezza banda, sotto-aperture scorrevoli, pixel tracking e trasformazione finale. Deve pero scegliere autonomamente abbastanza elementi da poter ottenere risultati diversi. La dichiarazione `Data Availability: Not applicable` e l'assenza di codice, configurazioni e array intermedi impediscono il confronto numerico stadio per stadio (`:899-905`).

**CONFERMATO - il paper riguarda Cheope, non i pozzi di Chefren a 648 m.** Le scene interne e le Figure 22-59 ricostruiscono Khnum-Khufu. Le strutture profonde attribuite successivamente a Khafre/Chefren non sono risultati di quel paper: anche una replica perfetta dell'articolo del 2022 non replicherebbe direttamente quelle immagini successive.

### I problemi erano stati notati durante la peer review

**FALSO - nessun revisore si accorse delle lacune.** Nel record pubblico della peer review un revisore della versione poi pubblicata scrisse che mancava la validazione, chiese schema della metodologia, preprocessing, numero e sensore delle immagini e disse esplicitamente che quelle informazioni avrebbero aiutato altri scienziati a replicare (`01_loro/peer_review_report.txt:794-803`).

**CONFERMATO - una revisione della precedente submission formulo quasi tutte le obiezioni decisive.** Il revisore chiese l'ampiezza minima rilevabile, come le vibrazioni mappassero cio che si trova verticalmente sotto la superficie, gli effetti laterali e il multipath; richiese una validazione controllata su bersagli noti; contesto assi privi di metri, possibili artefatti e sovrapposizioni apparentemente stirate e traslate a occhio (`:857-869`). Un altro revisore rilevo la contraddizione Stripmap/staring Spotlight (`:876-889`).

**CONFERMATO - i giudizi dei revisori furono discordanti.** Nella review finale un revisore dichiaro di non saper valutare le equazioni ma giudico positivamente il modello (`:827-833`); un altro considero la matematica ben descritta e rimando la validita a future verifiche geofisiche o scavi (`:834-840`). Il lavoro fu quindi accettato dopo revisione, non dopo una replica computazionale indipendente.

**CONFERMATO - il problema riemerse formalmente.** L'avviso di ritrattazione [DOI `10.3390/rs18162679`](https://doi.org/10.3390/rs18162679) dice che un lettore segnalo problemi metodologici e che l'indagine editoriale confermo gravi difetti metodologici ed errori statistici tali da compromettere le conclusioni; gli autori non concordarono con il ritiro. **NON VERIFICABILE** che i singoli errori confermati dall'editore coincidano esattamente con quelli di questo dossier, perche la notice non li elenca.

### Perche i nostri dati non producono automaticamente i loro risultati

**FALSO - nel dossier abbiamo le stesse acquisizioni usate dagli autori.** Il paper usa CSG/COSMO-SkyMed del 2021-2022. I test del dossier usano principalmente SLC/CPHD Capella del 2024 e Umbra del 2023 (`02_nostri_conti/FILE_USATI_con_checksum.md`). Sono dati complessi validi e coprono Giza, ma differiscono per sensore, orbita, incidenza, PRF, banda, durata, risoluzione e processore di focalizzazione.

**CONFERMATO - possiamo tentare di ottenere gli ingressi originali.** Date, direzione, beam e polarizzazione della Tabella 2 consentono una ricerca mirata nel catalogo ASI. L'accesso ai prodotti richiede pero catalogo registrato e licenza/progetto oppure acquisto; al momento le sei SLC CSG interne non sono nel dossier (`01_loro/dossier_dati_aperti.md`).

**FALSO - stessa SLC implica stesso tomogramma.** Una SLC e l'ingresso. Il risultato dipende dalla funzione completa `output=F(SLC, configurazione, codice, ROI, selezioni)`. Se `F` contiene parametri non pubblicati e selezioni manuali, due gruppi possono partire dallo stesso file e ottenere risultati diversi senza che nessuno dei due abbia commesso un errore software.

**CONFERMATO - con SLC, codice e configurazione identici dovremmo replicare i pixel.** Se non accadesse, il lavoro non sarebbe deterministico o mancherebbe ancora qualche stato. Ottenere gli stessi pixel dimostrerebbe la ripetibilita computazionale, non che le strutture siano reali o collocate alla profondita indicata.

**FALSO - il fatto che gli autori abbiano prodotto immagini dimostra che abbiano risolto il problema inverso.** Qualunque pipeline di trasformazione produce un output. Il punto scientifico e mostrare che quell'output distingue cavita reali da superficie, rumore e scelte del processore su controlli ciechi. Questa validazione non e stata pubblicata.

**IMPRECISO - noi abbiamo provato lo stesso algoritmo e non ci siamo riusciti.** Gli script del dossier hanno testato surrogati e ricostruzioni indipendenti, non il loro estimatore privato completo; quindi non falsificano direttamente quel codice. Mostrano pero che immagini simili possono derivare dalla superficie e che le implementazioni pubblicamente ricostruibili non superano controlli decisivi. La conclusione corretta non e "noi falliamo, loro riescono", ma "loro mostrano un risultato che un gruppo indipendente non puo ancora riprodurre ne validare con il materiale pubblicato".

### Protocollo di accordatura sulle cavita note di Cheope

**CONFERMATO - le strutture note possono calibrare un rilevatore empirico.** Camera del Re, Camera della Regina, Grande Galleria, camera sotterranea e corridoi hanno geometrie rilevate indipendentemente dal SAR. Possono essere trasformate in maschere 3D di riferimento, usando rilievi archeologici indipendenti e non il CAD ricavato dagli autori dai propri tomogrammi.

**IMPRECISO - il Big Void e una geometria nota con la stessa precisione.** La muografia ne conferma l'eccesso di vuoto e una lunghezza minima dell'ordine di `30 m`, ma posizione trasversale, inclinazione, sezione ed estremi non sono determinati come per le camere accessibili; nelle ricostruzioni pubblicate restano almeno ipotesi orizzontale e inclinata. E utilizzabile come positivo grossolano o test separato, non come maschera metrica precisa. Il North Face Corridor e invece caratterizzato indipendentemente intorno a `9,06 x 2,02 x 2,18 m`, con incertezze pubblicate: [Procureur et al., 2023](https://doi.org/10.1038/s41467-023-36351-0).

**FALSO - accordare i parametri su tutte le cavita e poi mostrarle dimostra il metodo.** Sarebbe training error: una pipeline flessibile puo essere ottimizzata per sovrapporsi a strutture gia note anche se sfrutta caratteristiche della superficie. La validazione richiede dati o bersagli non usati per scegliere parametri, scala, ROI o soglie.

**CONFERMATO - protocollo minimo eseguibile:**

1. Costruire una geometria di riferimento indipendente e dividerla prima dell'elaborazione in target di accordatura e target nascosti di test.
2. Accordare su un sottoinsieme, per esempio Camera del Re, Camera della Regina e Grande Galleria, usando una metrica numerica predefinita, non il giudizio visivo.
3. Congelare codice, `N_D`, `N_c`, tracker, `Kz`, griglia `z`, normalizzazione, ROI e soglia prima di aprire le maschere dei target esclusi.
4. Testare localizzazione, profondita, dimensione e intensita su camera sotterranea, corridoi e North Face Corridor, con tolleranze stabilite prima.
5. Valutare lo stesso punteggio su molti volumi di controllo appaiati per quota, distanza dal bordo, layover, intensita radar e geometria superficiale; riportare falsi positivi e falsi negativi.
6. Ripetere lasciando fuori a turno ogni acquisizione e, dove possibile, trasferire senza nuova accordatura fra sensori e angoli di vista differenti.
7. Eseguire null test che conservino radiometria, spettro e autocorrelazione del SAR ma distruggano il legame spaziale con le maschere; l'algoritmo deve perdere la localizzazione corretta.
8. Pubblicare configurazione, predizioni sigillate e ogni tentativo, inclusi quelli negativi.

**CONFERMATO - criterio di falsificazione.** Se dopo l'accordatura il metodo non localizza strutture note escluse dal training meglio dei controlli, o se produce strutture altrettanto forti in volumi solidi appaiati, fallisce il requisito minimo per essere usato su cavita ignote.

**CONFERMATO con limite - un successo cieco sarebbe evidenza importante.** Se rilevasse target esclusi nelle coordinate corrette, con pochi falsi positivi e su acquisizioni indipendenti, dimostrerebbe che il dato contiene informazione predittiva sulle cavita di Cheope. Non basterebbe ancora a stabilire quale meccanismo fisico la trasporti, ma supererebbe una parte sostanziale delle obiezioni attuali.

**FALSO - una calibrazione sulle camere di Cheope valida automaticamente 648 m sotto Chefren.** Cambiano profondita, geometria, mezzo, attenuazione, sorgenti e scala del bersaglio; e un'extrapolazione molto oltre il dominio di calibrazione. Per sostenere la profondita di `648 m` servirebbe almeno un controllo cieco su un tunnel, miniera o altra struttura nota a profondita confrontabile, oltre a un modello fisico della propagazione.

### Validazione progressiva in profondita

**CONFERMATO - una scala di bersagli via via piu profondi e il disegno sperimentale corretto.** Si puo accordare il sistema sulle strutture alte/interne di Cheope, congelarlo e verificare se localizza la camera sotterranea sotto la base. Se supera il test, si passa a strutture note a profondita maggiore e infine si applica senza modifiche a Chefren.

**IMPRECISO - la "camera di scarico" e necessariamente il bersaglio piu basso.** Se il riferimento e alle cinque relieving chambers dello Zed, queste si trovano sopra la Camera del Re e non verificano una maggiore penetrazione. Se il riferimento e alla camera sotterranea/incompiuta scavata sotto la base di Cheope, questa costituisce invece un controllo piu profondo utile. Il bersaglio deve essere nominato e georeferenziato senza ambiguita prima del test.

**FALSO - si puo riaccordare liberamente a ogni livello e considerare il livello appena trovato una validazione.** Ogni struttura usata per scegliere frequenza, scala, filtro o soglia diventa parte del training. Dopo ogni nuova accordatura occorre conservare un ulteriore target nascosto; altrimenti la procedura puo inseguire progressivamente il risultato atteso.

**CONFERMATO - superare il controllo sotterraneo aumenterebbe molto la credibilita.** Il successo deve significare posizione, profondita, orientamento e dimensioni entro tolleranze preregistrate, ripetizione su scene indipendenti e punteggio significativamente superiore a controlli appaiati, non soltanto la comparsa di una macchia.

**FALSO - il salto camera sotterranea di Cheope -> `648 m` e gia interpolazione.** Resta un'extrapolazione di oltre un ordine di grandezza, fra due monumenti e mezzi differenti. Una catena difendibile richiede controlli noti anche nell'intervallo, idealmente intorno a centinaia di metri e poi `500-700 m`, per esempio tunnel o miniere con geometria rilevata e copertura SAR adeguata.

**IMPRECISO - la comparsa di forme verticali sotto Chefren identifica i pilastri.** Sarebbe una predizione candidata. Proprio le colonne sono la morfologia piu vulnerabile allo spreading verticale della superficie e alla point-spread function della trasformata; prima di interpretarle occorre dimostrare che la pipeline non genera colonne analoghe su controlli solidi, dati a fase randomizzata e posizioni traslate.

**CONFERMATO - risultato massimo ottenibile senza scavo.** Se la pipeline congelata supera tutta la scala di controlli e poi produce otto colonne alle coordinate previste sotto Chefren, ripetute da geometrie indipendenti, avremmo evidenza strumentale seria e una predizione geofisica meritevole di verifica. Finche non esiste un riscontro indipendente a Chefren, il verdetto sulla presenza reale resterebbe **NON VERIFICABILE**, non confermato.

### Protocollo eseguito su due SLC Capella

**CONFERMATO - esecuzione registrata.** Il protocollo proposto sopra e stato implementato in `03_codice/validazione_stadi/` ed eseguito sulle SLC Capella del 4 ottobre e 16 settembre 2024. Configurazione, checksum, seed, target, controlli e regole di arresto sono congelati in `config.json`; array intermedi, manifest dei punti, metriche e figure sono in `02_nostri_conti/validazione_stadi/`. Le coordinate relative dei tre bersagli derivano dalla [sezione 64, pagina 95, del rilievo di Petrie](https://petrieproject.com/book/the-pyramids-and-temples-of-gizeh).

**IMPRECISO - replica esatta Biondi-Malanga.** E una famiglia di reverse engineering piu vicina al front-end descritto nel paper: 32 coppie master/slave da finestre scorrevoli larghe meta banda Doppler, correlazione dell'ampiezza, shift complesso e DFT. `B_shift`, patch, correlatore, definizione di `Y`, `Kz`, griglia e normalizzazioni originali restano non pubblicati; il test non e il loro eseguibile privato.

**CONFERMATO - separazione fra accordatura e verifica.** Solo Camera della Regina e Camera del Re sono state usate per scegliere configurazione e trasformazione affine bin-quota sulla scena del 4 ottobre. La previsione per il tetto della camera sotterranea e stata poi calcolata senza cercare un minimo sul relativo profilo. Gli stessi bin e gli stessi controlli sono stati trasferiti senza riaccordatura alla scena del 16 settembre.

**IMPRECISO - la seconda scena e una replica radar nelle stesse condizioni.** E un'acquisizione distinta e quindi un utile test di trasferimento, ma ha lato di vista opposto e incidenza diversa. Puo verificare se la firma ricompare in una geometria indipendente; non forma con la prima una coppia interferometrica phase-coherent e rende il test deliberatamente severo rispetto a una ripetizione same-track.

**CONFERMATO - correzione del vecchio test.** `03_codice/22_test_cieco.py` proiettava le coordinate del bersaglio nel raster alla quota interna della cavita. Questo non e coerente con l'ipotesi dichiarata che il SAR misuri il moto della superficie esterna. Il nuovo protocollo trasforma prima ogni coordinata interna nel punto del guscio esterno sovrastante. Il centro WGS84 e il modello del guscio restano provvisori: Petrie fornisce coordinate interne relative, non una georeferenziazione moderna completa.

**FALSO - l'accordatura riesce gia sui due target di training.** Nella configurazione scelta `r128_c16`, Regina ha `p=0,040` e Re `p=0,060` rispetto a 99 controlli appaiati: il secondo non supera neppure la soglia nominale `0,05`. Entrambi i valori sono comunque descrittivi, non inferenziali, perche configurazione e bin sono stati scelti massimizzando proprio quei punteggi.

**FALSO - la scala appresa predice il bersaglio escluso.** La retta addestrata assegna alla camera sotterranea il bin `15`. Nella scena del 4 ottobre il suo punteggio di vuoto e peggiore dei controlli (`p=0,990`), quindi il holdout fallisce. Nella scena indipendente i p-value congelati sono `0,410` per Regina, `0,090` per Re e `0,020` per la camera sotterranea: una sola coincidenza su tre, diversa da quella della prima scena, non costituisce replica.

**FALSO - il verdetto dipende solo dalla patch selezionata.** L'altra configurazione preregistrata, `r256_c32`, e perfino piu favorevole ai target di training (`p=0,030` e `0,040`), ma assegna al holdout `p=1,000`. Trasferita alla seconda scena, produce `p=0,960`, `0,410` e `0,950`. Nessuna delle due patch supera quindi la sequenza training-holdout-ripetizione.

**CONFERMATO - il front-end numerico non e fallito per saturazione.** La qualita mediana della correlazione e compresa fra `0,929` e `0,945` nelle due scene e nelle due patch; nessuno shift raggiunge il limite di ricerca. Il fallimento predittivo non puo quindi essere attribuito semplicemente a tracker non convergente o finestra satura.

**CONFERMATO - la banda blu centrale e un artefatto algoritmico.** La sottrazione del trend lineare annulla la componente DC di ogni profilo, producendo un minimo continuo al bin `16` in tutte le posizioni. Rimescolando l'ordine delle 32 coppie, la correlazione fra immagini nominale e nulla e `0,951`; esclusi il notch DC e i due bin adiacenti scende a `0,056`. La struttura che domina la somiglianza visiva e dunque imposta dal detrending, non localizzata su una cavita.

**NON VERIFICABILE - confutazione di ogni possibile variante del metodo.** Coordinate moderne, mesh 3D, punti solidi certificati e parametri originali non sono disponibili. Questo esperimento falsifica la configurazione dichiarata e mostra il rischio dell'accordatura; non dimostra che nessun possibile stimatore di vibrazione possa contenere alcuna informazione geofisica.

**FALSO - dopo questo esito si puo scendere verso i pilastri.** La regola preregistrata vieta l'estrapolazione se il target cieco e la ripetizione indipendente falliscono. Cercare adesso altri bin o filtri fino a far comparire la camera sotterranea trasformerebbe anche il holdout in training e richiederebbe un nuovo bersaglio nascosto.

**CONFERMATO - resa visiva confrontabile con le conferenze.** `render_stile_conferenza.py` applica ai medesimi array una colormap `jet`, normalizzazione di potenza `gamma=2,15`, interpolazione bicubica e smoothing gaussiano dichiarato. Le Figure 05-07 mostrano blu per ampiezza relativa bassa e rosso per ampiezza alta, insieme a una vista annotata e al controllo nullo nella stessa grafica.

**IMPRECISO - queste nuove figure sono una misura differente.** Cambia soltanto il rendering. Nella Figura 06 i bin `15-17` del notch DC vengono interpolati per rendere visibili le strutture circostanti; quella figura non puo quindi valutare la camera sotterranea, che cade proprio nella zona rimossa. Le metriche e i verdetti restano quelli calcolati sui dati non interpolati.

### Stress test: cercare finche appare qualcosa

**CONFERMATO - e possibile far apparire le camere note.** E stata eseguita una ricerca deliberatamente post-hoc su 10.752 varianti downstream e 5.913.600 combinazioni variante/scala. Sono stati variati patch, componente dello shift, detrending, taper, filtro della sequenza, FFT a 32/64 punti, smoothing, polarita e tutte le rette bin-quota che mantenevano i tre bersagli nella griglia. Il vincitore scelto conoscendo tutte le camere del 4 ottobre assegna loro p nominali `0,01/0,01/0,01`.

**FALSO - il vincitore favorevole e fisicamente convincente.** Usa una scala negativa di `-1,148 m/bin`, mette Camera del Re al bin di bordo `0` e camera sotterranea al bin `61` di una FFT a 64 punti ricavata da 32 misure. Segno, bordo, zero-padding e target sono stati tutti usati nella selezione.

**FALSO - il risultato favorevole si replica.** Con parametri e scala congelati, il 16 settembre i p diventano `0,16/0,60/0,03`: Camera del Re e Regina non si ripetono. Riaccordando separatamente anche questa data si possono riportare artificialmente i tre valori a `0,01/0,01/0,03`, ma servono altra patch, altro filtro, altra componente e altra scala.

**FALSO - un unico oracle che vede entrambe le date trova una soluzione forte comune.** La migliore variante scelta conoscendo tutti e sei i risultati produce `0,03/0,02/0,07` nella prima scena e `0,14/0,10/0,06` nella seconda. Sono p non corretti per milioni di confronti e non superano nemmeno singolarmente tutti la soglia nominale `0,05`.

**CONFERMATO - il look-elsewhere genera successi intermedi.** Selezionando in ciascuna variante solo sui due train, 3.630 vincitori danno entrambi i p di train non superiori a `0,05`; 112 superano nominalmente anche il holdout gia aperto. Nessun vincitore supera l'intera catena train, holdout e tutti e tre i bersagli della seconda scena.

**IMPRECISO - questo esaurisce ogni accordatura possibile.** Lo stress test parte dagli shift firmati e congelati; non varia il numero o la geometria delle sotto-aperture, `B_shift`, tracker, lag o sottrazione common-mode. Queste scelte richiedono di tornare alle SLC. Il risultato dimostra la flessibilita del post-processing, non falsifica ogni algoritmo upstream immaginabile.

**CONFERMATO - output verificabili.** `02_nostri_conti/validazione_stadi/08-11` mostra rispettivamente vincitore congelato, due date riaccordate separatamente, oracle con entrambe le date e crescita del miglior punteggio col numero di tentativi. Parametri, p, punteggi e cronologia sono in `overfit_metriche.json`; lo script e `03_codice/validazione_stadi/stress_test_overfit.py`.

## Audit del libro *Khnum-Khufu*

**CONFERMATO - fonte controllata.** E stato indicizzato l'intero contenuto del [file EPUB](<Downloads/Khnum-Khufu. Cheope la fine di un mistero. QUando gli dei non volevano morire. (Corrado Malanga, Filippo Biondi) (z-library.sk, 1lib.sk, z-lib.sk).epub>), composto da 100 file HTML e 94 immagini raster; sono state inoltre ispezionate le figure tecniche del capitolo SAR. Lo SHA-256 del file e `b7bf40b12e3ec036d0562659ea61d461cd565fbfa316d41ac2d9aafb85299b2a`. La descrizione del metodo e concentrata in `index_split_007.html`, mentre `index_split_021/024/025/026/030.html` contiene note collegate.

**CONFERMATO - il libro aggiunge parametri operativi che nei video erano solo illustrativi.** Dichiara banda range completa, meta apertura/meta banda Doppler, risoluzione al suolo approssimativa `80 x 80 cm`, degradazione azimutale a `160 cm`, apertura completa di circa `15 s`, velocita orbitale di circa `7 km/s`, tratto sintetico di `105 km` e prima sotto-apertura master di `7,5 s`, pari a `52,5 km`; le altre immagini vengono prodotte facendo scorrere l'apertura (`index_split_007.html:285-287,295`). Dichiara inoltre polarizzazione verticale per la Figura 6 (`:206`), modulo della FFT come energia visualizzata (`:323`) e normalizzazione dichiarata separatamente per tomogramma, in scala lineare con massimo `1` (`:427`).

**CONFERMATO - aritmetica di apertura.** `15 s * 7 km/s = 105 km` e `7,5 s * 7 km/s = 52,5 km`. Dimezzare la banda azimutale raddoppia idealmente la distanza di Rayleigh, quindi il passaggio approssimativo `80 -> 160 cm` e coerente. Questo controlla soltanto la geometria della sotto-apertura, non la misura del sottosuolo.

**FALSO - due calcoli radar elementari del libro.** Per un radar monostatico il ritardo dell'eco percorre andata e ritorno, quindi `R=c*Delta_t/2`, non `R=c*Delta_t` come affermato in `index_split_007.html:60`. Lo stesso capitolo scrive correttamente in forma grafica `delta_R=c*tau/2`, ma poi associa `tau=150 ns` a `delta_R=1 m` (`:109-110`): il ricalcolo da `c=299.792.458 m/s` fornisce `22,48 m`; per `1 m` servono circa `6,67 ns`. Nei radar chirp la risoluzione compressa e invece circa `c/(2B)`: i `400 MHz` della versione pubblicata del paper corrispondono a `0,375 m` in slant range; i `250 MHz` del preprint a `0,600 m`.

**IMPRECISO - identificazione dei dati.** Il libro nomina COSMO-SkyMed di seconda generazione, ripetizione interferometrica di `16 giorni`, baseline dell'ordine di `100 m` e polarizzazione verticale (`index_split_007.html:206,216-221`). Non associa pero le figure interne a product ID, data e ora, orbita, modalita, centro scena, angolo di incidenza, livello di prodotto e checksum. Questi valori generali non permettono di acquistare o selezionare senza ambiguita le stesse SLC.

**IMPRECISO - preprint, paper pubblicato e libro non presentano una specifica stabile.** Il preprint dichiara `HH`, Stripmap, `250 MHz` e durata `5 s`; la versione pubblicata dichiara `HH/VV`, Spotlight, `400 MHz` e `15 s`, in accordo su questi ultimi punti con il libro. Nel calcolo finale pubblicato compaiono pero `A=42 km` nel testo e `84 km` nella sostituzione, mentre `15 s * 7 km/s` fornisce `105 km` totali e il libro usa `52,5 km` come mezza apertura. Revisioni editoriali o aperture efficaci differenti possono spiegare singole variazioni, ma non sono documentate come configurazioni separate per figura.

**FALSO - il libro pubblica la configurazione completa delle sotto-aperture.** La Figura 20 (`images/image-20.png`) mostra simbolicamente `B_cr`, `B_cD` e `B_shift`, ma senza assi numerici. Non specifica numero e centri delle sotto-aperture, passo, overlap, taper/finestra, pairing master-slave o istanti assegnati. I tre riquadri della figura sono fasi illustrative di una sequenza indicata con puntini, non la dichiarazione di tre sole slave.

**FALSO - il libro pubblica l'operatore tomografico eseguibile.** Restano assenti algoritmo e parametri del pixel tracking/coregistrazione, costruzione numerica e dimensioni di `Y`, valori di `Kz`, griglia e zero di `z`, orientamento e segno della profondita, inversore, regolarizzazione, coordinate georeferenziate delle linee, clipping, soglie, funzione di fusione e trasformazioni verso il CAD. Le Figure 19-61 mostrano schemi, array finali in pixel e interpretazioni; non contengono questi valori nascosti.

**NON VERIFICABILE - sensibilita di un micrometro.** Il libro dichiara vibrazioni dell'ordine di un millesimo di millimetro (`index_split_007.html:164`) senza SNR, varianza di fase, numero di look, rumore del coregistratore o confronto sincronizzato. A lunghezza d'onda elettromagnetica `3 cm`, uno spostamento LOS di `1 micrometro` corrisponde a circa `4,19e-4 rad`, cioe `0,024 gradi`, di fase interferometrica: non e impossibile in astratto, ma il libro non dimostra che sia stimabile con quelle scene e con il pixel tracking dichiarato.

**FALSO - una FFT da sola localizza la profondita.** Il libro descrive il "raw sonico" nel tempo, una compressione DFT/FFT e il relativo modulo (`index_split_007.html:178-184,323`). Una FFT nello slow time restituisce frequenza/Doppler; per trasformarla in quota servono sorgente o funzione di Green, tempi o fasi osservabili, percorsi, velocita, condizioni al contorno e operatore elastodinamico. Il libro non aggiunge nessuno di questi legami al modello `Y=A(Kz,z)h` del paper.

**FALSO - modulo FFT ed energia sono la stessa grandezza.** Il libro definisce "energia" il modulo `|X|` della FFT (`index_split_007.html:323`); nella terminologia standard l'energia o densita di potenza spettrale e proporzionale a `|X|^2`, con la relativa normalizzazione. Le figure mostrano quindi al piu ampiezza normalizzata, non energia fisica calibrata.

**FALSO - il modulo del prodotto interferometrico e la coerenza.** Il libro chiama coerenza `|s_1 s_2*|` pixel per pixel (`index_split_007.html:221-226`). Quello e il prodotto delle ampiezze; la coerenza interferometrica richiede correlazione complessa mediata localmente e normalizzata, per esempio `gamma=<s_1 s_2*>/sqrt(<|s_1|^2><|s_2|^2>)`. Senza finestra e normalizzazione il risultato non e limitato fra `0` e `1`.

**IMPRECISO - frequenza di scansione.** Il testo prima dice che la frequenza migliore e una grandezza proporzionale a `432 Hz` (`index_split_007.html:169`), poi che frequenze confrontabili con `4,32 Hz` e relativi multipli producono immagini migliori (`:406`); cita inoltre `3,89 Hz` per lo Zed (`:353,390`). Non dichiara la frequenza esatta usata per ciascun tomogramma, il multiplo scelto, il criterio quantitativo di ottimalita o il rapporto con i `12,5 kHz` del paper. `4,32`, `432` e `12.500 Hz` non sono varianti innocue dello stesso parametro.

**CONFERMATO come ricalcolo della loro formula; FALSO come conferma delle profondita.** Inserendo nella formula pubblicata `delta_z=(v/f)R/(2A)` i valori favorevoli `v=6000 m/s`, `R=650 km` e il nuovo `A=52,5 km` del libro, risultano `delta_z=8,60 km` a `4,32 Hz`, `85,98 m` a `432 Hz` e `2,97 m` a `12,5 kHz`. Il libro non stabilisce quale valore alimenti l'asse di ciascuna figura e non deriva comunque quella formula da un modello elastodinamico. Le frequenze di pochi hertz che attribuisce alla piramide non generano, mediante la stessa formula, dettagli metrici.

**NON VERIFICABILE - campionamento delle vibrazioni.** Per Nyquist, campionare `4,32 Hz` richiederebbe un passo temporale non superiore a `0,1157 s`; campionare `432 Hz` richiederebbe al massimo `1,157 ms`. Il libro non pubblica il passo di scorrimento. Inoltre ciascuna immagine integra `7,5 s`, cioe circa `32,4` cicli a `4,32 Hz` o `3240` cicli a `432 Hz`: senza la risposta temporale della finestra e una demodulazione dichiarata non si puo verificare quale moto sopravviva alla focalizzazione.

**IMPRECISO - normalizzazione e colori.** Il testo dichiara massimo unitario per ogni tomogramma, ma varie figure mostrano colorbar con massimi diversi, per esempio circa `0,7` nella Figura 33 e `0,6` nella Figura 36, mentre altre arrivano a `1`. Questo potrebbe dipendere da clipping della visualizzazione, da un sottoinsieme del volume o da una diversa normalizzazione; il libro non lo dice. Pertanto il massimo unitario e un'indicazione parziale, non una ricetta sufficiente a riprodurre i colori o confrontare ampiezze tra sezioni.

**NON VERIFICABILE - Figura 32A.** Il testo annuncia lo spettro di lavoro dello Zed (`index_split_007.html:395-402`), ma in questo EPUB il riferimento grafico ripete `images/image-32.png` e passa poi a `image-34.png`, etichettata Figura 32B. Lo spettro 32A non e quindi presente nel file esaminato. Potrebbe essere un errore editoriale dell'EPUB; in ogni caso riguarda la simulazione separata dello Zed e non fornisce i parametri mancanti della tomografia SAR.

**IMPRECISO - calibrazioni presentate.** Il libro afferma che dati sismologici INGV del Vesuvio furono usati per sincronizzare stazioni a terra e stime satellitari in tempo e frequenza (`index_split_007.html:173-190`). Non pubblica stazioni, date, tracce, acquisizioni SAR corrispondenti, funzione di calibrazione, errori o trasferimento della calibrazione dal Vesuvio a Giza. Il confronto SAR-LIDAR delle Figure 17-18 riguarda la superficie esterna e mostra curve filtrate/non filtrate, ma non specifica filtro, coregistrazione, conversione pixel-metri, errore o metrica di accordo: non calibra la profondita sotterranea.

**FALSO - riconoscere una forma in almeno due tomografie equivale a replica indipendente.** Il libro chiama "ripetibilita" il criterio manuale di conservare una struttura riconosciuta in due o piu sezioni (`index_split_007.html:409,417,422,461-471`). Le linee sono scelte e disegnate dagli autori, le sezioni derivano dalla stessa famiglia di dati e dallo stesso algoritmo, e non sono forniti protocollo cieco, etichette indipendenti, criteri geometrici numerici o tasso di falsi positivi. E consistenza interpretativa interna, non replica sperimentale.

**FALSO - il libro sostiene una replicabilita scientifica impersonale.** La nota 13 afferma esplicitamente che un altro operatore, anche disponendo degli stessi dati, non avrebbe ottenuto risultati perche la trasformazione richiederebbe la "consapevolezza" umana degli autori (`index_split_025.html:20-21`). Questa posizione rende l'esito dipendente dall'interprete, contraddice la dichiarazione che chiunque possa replicarlo e sottrae il riconoscimento delle forme a un controllo falsificabile.

**CONFERMATO - ambiente di calcolo, FALSO - disponibilita del software.** Una nota dichiara codice compilato in MATLAB, almeno 12 CPU e circa sette giorni per un tomogramma alla massima risoluzione; propone una futura riscrittura Fortran/OpenCL (`index_split_030.html:21`). Non sono forniti sorgenti, binario, versione MATLAB, dipendenze, commit, seed, configurazione o array intermedi. Il costo di calcolo non rende l'elaborazione riproducibile.

**FALSO - conclusione sulla replica dopo il libro.** Paper, video e libro permettono ora di implementare con maggiore fedelta una *famiglia* di pipeline: SLC, mezza banda Doppler scorrevole, stima di shift, FFT, modulo e sezioni normalizzate. Non permettono di riprodurre una specifica Figura 22-61, ne di verificare che il suo asse sia una profondita metrica. La lacuna decisiva non e piu "non sappiamo che usano mezza banda"; e che input, campionamento, stimatore, operatore fisico, scala `z` e scelte interpretative restano indeterminati.

## Fonte ulteriore: brevetto WO2024008365A1

**CONFERMATO - esiste una fonte primaria pubblica integrativa.** Il brevetto di Filippo Biondi [WO2024008365A1](https://patents.google.com/patent/WO2024008365A1/en), depositato come `PCT/EP2023/064345` e pubblicato l'11 gennaio 2024, riorganizza la catena in undici blocchi: SLC, DFT2, generazione delle sotto-aperture master/slave, IDFT2, pixel tracking, vettori complessi `Y`, DFT di focalizzazione, tomogramma e geocodifica 3D. Il sito HarmonicSAR collega lo stesso numero di domanda, ma non pubblica codice o file di configurazione: [pagina ufficiale HarmonicSAR](https://www.harmonicsar.com/index.html).

**CONFERMATO - il brevetto restringe la geometria delle sotto-aperture.** Indica come scelta preferita `B_CL=B_CD/2`, quindi una banda Doppler elaborata pari a circa meta della banda totale; master e slave restano separati da `B_shift`; la banda non elaborata e divisa in `N_D` passi equidistribuiti e il sistema master-slave viene traslato `N_D` volte. Questo conferma e precisa lo schema grafico del libro.

**FALSO - il brevetto rende riproducibile una figura di Giza.** Non fornisce il valore numerico di `N_D` o di `B_shift` usato per una figura; indici e centri dei bin; finestra/taper e gestione dei bordi; implementazione e parametri del coregistratore/pixel tracker; vettori complessi `Y`; `Kz` campione per campione; griglia, zero e segno di `z`; inversione/regolarizzazione; product ID e checksum delle SLC; coordinate esatte delle sezioni; trasformazioni verso il CAD; normalizzazione, soglie e colori. Le rivendicazioni ammettono qualunque metodo noto di pixel tracking e pulse compression: definiscono una famiglia, non un eseguibile deterministico.

**IMPRECISO - il brevetto risolve la scala di profondita.** Introduce un quarto insieme numerico: SLC sintetizzata a `22 kHz`, velocita sismica media circa `6600 m/s`, lunghezza d'onda circa `0,30 m`, mezza apertura orbitale circa `75 km`, `R=650 km` e risoluzione dichiarata circa `1,30 m`. Il ricalcolo della formula `delta_z=(v/f)R/(2A)` conferma l'aritmetica: `(6600/22000)*650000/(2*75000)=1,30 m`. Non spiega pero il legame con `4,32/432 Hz` del libro, `12,5 kHz` e `A=42 km` del paper, ne quale insieme generi ogni immagine. Aggiunge quindi un'ipotesi di scala, non identifica quella usata a Giza.

**FALSO - le figure del brevetto consentono di ricavare i numeri mancanti.** Il testo dichiara espressamente che le figure sperimentali non sono in scala e che gli assi possono rappresentare distanza range e profondita in qualunque riferimento metrico. Anche una digitalizzazione perfetta non determina dunque `N_D`, `B_shift`, `Kz`, campionamento o profondita fisica.

**NON VERIFICABILE - non esiste altro materiale degli autori.** La ricerca pubblica aggiornata al 4 settembre 2026 ha trovato il brevetto, il paper, i libri, i video e il sito HarmonicSAR, ma non un repository ufficiale con sorgenti, manifest delle scene, configurazioni o array intermedi. Questo non dimostra l'assenza di codice privato, materiale sotto NDA, pagine non indicizzate o archivi cancellati; dimostra soltanto che tali elementi non sono recuperabili dalle fonti pubbliche individuate.

### Che cosa si puo ancora recuperare

1. **CONFERMATO - ricavabile se si identifica la SLC esatta.** PRF reale, Doppler e chirp bandwidth, frequenza portante, orbita, geometria, campionamento, footprint e tempi sono nei metadati del prodotto. Le figure di superficie potrebbero aiutare a cercare e confrontare i quicklook dei cataloghi, ma senza un match univoco non identificano il prodotto.
2. **IMPRECISO - stimabile ma non identificabile.** ROI, orientamento, colormap e proporzioni possono essere digitalizzati; `N_D`, passo, tracker e scala possono essere adattati finche un'implementazione assomiglia al render. Il fit non prova che siano i valori originali, perche combinazioni differenti possono produrre lo stesso aspetto.
3. **FALSO - recuperabile dal raster finale.** La fase complessa di `Y`, i campioni `Kz`, le decisioni manuali, i tentativi scartati e i dettagli di fusione 3D sono stati eliminati o mescolati da modulo, normalizzazione, clipping, interpolazione e rendering. Non esiste un'inversione unica che li ricostruisca.
4. **CONFERMATO - necessario per una replica computazionale esatta.** Occorrono dagli autori almeno manifest e checksum delle SLC, sorgente/binario e versione, configurazione completa per figura, array master/slave e `Y`, vettore `Kz`, griglia `z`, coordinate delle sezioni, regole di rendering/fusione e dati della calibrazione INGV.

**Verdetto operativo.** Con tutto il materiale ora disponibile si puo costruire una *best public reconstruction* piu fedele e misurare quanto cambia al variare delle scelte. **FALSO** che si possano recuperare univocamente tutti i parametri originali o certificare di aver replicato i pozzi a `648 m`. Un'immagine somigliante sarebbe una compatibilita grafica; senza i file sopra non sarebbe prova di identita del processo, e nemmeno prova della validita fisica della profondita.

## Perche le immagini non restituiscono i parametri mancanti

**CONFERMATO.** Dalle figure si possono estrarre proprieta del rendering: dimensioni raster, coordinate in pixel, colormap approssimativa, contorni apparenti, orientamento dichiarato della sezione e una scala pixel-metri se esistono tacche leggibili. Si puo anche costruire un filtro che produca un'immagine visivamente simile.

**IMPRECISO.** Questo e reverse engineering del prodotto grafico, non del dato fisico. Crop, interpolazione, modulo, normalizzazione per immagine, clipping, smoothing e rendering 3D eliminano informazione. Senza colorbar numerica e limiti non e recuperabile neppure l'ampiezza assoluta dai colori.

**FALSO.** Dal solo tomogramma in modulo non si possono ricostruire univocamente segnale complesso, fase, sotto-aperture, `Kz`, scala fisica o codice. Nel modello pubblicato

`T(z) = |h(z)| = |A(Kz,z)^dagger Y|`,

per ogni campo di fase arbitrario `phi(z)`, il complesso `h_phi(z)=T(z) exp(i phi(z))` produce esattamente lo stesso `T(z)`. Se `A` fosse perfino noto e invertibile, ogni `h_phi` corrisponderebbe a un diverso input `Y_phi=A h_phi`. Le soluzioni compatibili con gli stessi pixel sono quindi infinite.

**CONFERMATO.** Esistono ambiguita ancora piu semplici. Sostituire `z'=c z` e `Kz'=Kz/c` lascia invariata la fase `Kz z`: l'immagine non separa scala di profondita e numero d'onda. Una rampa di fase trasla lo zero di profondita senza cambiare le forme. Una normalizzazione colore cancella il guadagno assoluto. Una larghezza visibile combina bersaglio, funzione di risposta, smoothing e interpolazione, quindi una "camera da 80 m" non determina da sola ne dimensione reale ne risoluzione.

**FALSO.** Leggere l'etichetta `648 m` e ottimizzare i parametri finche l'output arriva a `648 m` non e una misura indipendente: e calibrazione sull'esito atteso. Piu pipeline possono riprodurre le figure note e divergere completamente su un sito cieco.

### Tre significati diversi di "avere i loro dati"

1. **FALSO - avere fotografie, video e render basta.** Permette di imitare l'aspetto, non di recuperare il segnale complesso o la profondita fisica.
2. **FALSO - avere le stesse SLC e i metadati radar basta per una replica esatta.** Permetterebbe una nuova analisi seria e una pipeline plausibile, ma resterebbero da scegliere i parametri e gli operatori non pubblicati.
3. **CONFERMATO - avere SLC esatte, codice/versione e file completo dei parametri permette la replica computazionale.** Dovrebbero risultare gli stessi array intermedi e gli stessi pixel, entro tolleranze dichiarate. **FALSO** che questa coincidenza dimostri automaticamente che l'asse e una profondita reale: per quello servono forward model, calibrazione e verifica cieca indipendente.

## Il caso piu favorevole: tutto granito

Assumiamo, solo per analisi, granito omogeneo ad alto `Q`, pilastri realmente presenti fino a 648 m e sorgenti vibratorie nella falda/faglia e nella citta.

**FALSO come descrizione del sito reale, accettato qui come ipotesi favorevole.** Il plateau e documentato come successione di calcari e dolomie, marne, sabbie/riempimenti, fratture e livelli saturi, non come volume continuo di granito. Un'indagine locale riporta velocita P superficiali di circa `400-3800 m/s`: [Sharafeldin et al., indagine ERI/SSR/GPR](https://doi.org/10.5194/gi-2017-48).

### Attenuazione

**CONFERMATO con condizioni.** In questo scenario l'attenuazione intrinseca a pochi hertz non e l'obiezione decisiva. Con il modello constant-Q

`loss_dB = 8.6859*pi*f*L/(Q*v)`,

usando `L=1296 m`, `Q=1000` e `v=6000 m/s`, si ottengono circa `0,012 dB` a 2 Hz, `0,029 dB` a 5 Hz e `0,118 dB` a 20 Hz. Sono perdite molto piccole. Il risultato non include scattering, giunti, fratture, acqua, geometria e conversioni P/S.

### Modi dei pilastri

**IMPRECISO.** Un pilastro ideale lungo 648 m potrebbe avere modi longitudinali fondamentali nell'ordine di pochi hertz. La stima limite e

`f1 = v/(4L)` per un'estremita libera e `f1 = v/(2L)` per due estremita vincolate.

Per `v=4000-6000 m/s` si ottiene circa `1,5-4,6 Hz`. Questo mostra che un accoppiamento col rumore urbano a bassa frequenza non e assurdo. Non dimostra la presenza del pilastro: strati, faglie, topografia, piramide, camere e sorgenti possono produrre risonanze nella stessa banda. Un pilastro immerso nella roccia, inoltre, non e una barra libera e la formula non ne predice il modo reale.

### Profondita e risoluzione

**FALSO.** Conoscere frequenza `f` e velocita `v` non determina la profondita; `v/f` e una lunghezza d'onda. Per ottenere profondita servono tempi di volo da sorgenti note, curvatura di fase su un array, dispersione multimodale oppure fitting del campo completo.

**CONFERMATO con condizioni.** Onde di superficie con lunghezze d'onda di centinaia o migliaia di metri possono essere sensibili a 648 m. A velocita Rayleigh dell'ordine di `2500-3500 m/s`, frequenze di pochi hertz danno quelle lunghezze d'onda. La risoluzione conseguente e pero dell'ordine di centinaia di metri, non di metri.

**FALSO.** La stessa banda non puo contemporaneamente fornire sensibilita a 648 m e risolvere dettagli stretti. Per una scala laterale indicativa di 80 m occorre una lunghezza d'onda non molto maggiore di circa 160 m, quindi circa `16-22 Hz` ai valori precedenti. In un semispazio omogeneo una componente superficiale con `lambda=160 m` ha fattore verticale indicativo `exp(-2*pi*648/160) = 8,9e-12`. Il calcolo non sostituisce una funzione di Green completa, ma mostra il conflitto profondita-risoluzione.

**CONFERMATO come ricalcolo della loro formula, FALSO come validazione fisica.** Usando `delta_z=(v/f)R/(2A)`, `v=6000 m/s`, `R=650 km` e `2A=84 km`, si ottengono `9,29 km` a 5 Hz, `4,64 km` a 10 Hz e `3,10 km` a 15 Hz. Per `delta_z=80 m` servirebbero circa `580 Hz`; i `12,5 kHz` scelti nel paper danno `3,71 m`. Quindi, anche accettando provvisoriamente la formula non derivata, i pochi hertz compatibili con una risonanza lunga 648 m non producono la risoluzione mostrata.

**CONFERMATO.** Onde di volume P e S possono raggiungere e interrogare quella profondita. Per usarle servono pero sorgenti localizzate o stimate, tempi di arrivo, molti ricevitori e geometrie di illuminazione; non basta il modulo di una FFT di un singolo campo superficiale.

### Faglia, acqua e Cairo

**CONFERMATO come possibilita, NON VERIFICABILE nel caso reale.** Flusso d'acqua, fratture e attivita urbana possono produrre o modulare vibrazioni. Senza sismometri sincronizzati alle acquisizioni non si possono verificare spettro, ampiezza, direzione e sorgente effettivi a Giza.

**FALSO.** Piu rumore non equivale automaticamente a piu informazione sul sottosuolo. Il dato obbedisce schematicamente a

`d(omega) = P_SAR G(m,omega) s(omega)`.

Se sono ignoti sia il modello `m` sia le sorgenti `s`, molte coppie diverse producono lo stesso dato. Il traffico urbano e tipicamente direzionale e non stazionario, quindi puo introdurre bias invece di comportarsi come una sorgente diffusa ideale.

**FALSO.** Una zona blu o a bassa energia non identifica univocamente acqua o vuoto. Puo dipendere anche da sorgente, polarizzazione, nodo modale, attenuazione, layover, speckle, ombra radar o normalizzazione.

## Che cosa puo misurare davvero il SAR

**CONFERMATO.** La scomposizione in sotto-aperture puo fornire risoluzione temporale e il pixel tracking puo stimare vibrazioni di bersagli radar brillanti. Una validazione controllata pubblicata nel 2026 ha usato un riflettore d'angolo su shaker con verita a terra sincronizzata e ha misurato moti a 1-4 Hz e spostamenti radiali RMS da 10,43 a 0,10 mm. Nei casi piu complessi le correlazioni temporali erano `0,45-0,68` e l'errore relativo arrivava a decine di percento: [Vattulainen et al., IEEE Access 2026](https://doi.org/10.1109/ACCESS.2026.3652346).

**IMPRECISO.** Questo convalida il SAR come vibrometro in condizioni favorevoli, non come tomografo sotterraneo. Un riflettore controllato che si muove di decimi di millimetro non e roccia naturale con sorgente ignota, clutter, layover e moto molto piu debole.

**FALSO.** La banda Doppler azimutale `0-20 kHz` non diventa un canale acustico perche i valori numerici coincidono con la banda udibile. Il Doppler SAR e principalmente dovuto alla geometria piattaforma-bersaglio; una vibrazione puo modularlo, ma frequenza e ampiezza devono essere derivate e calibrate nel modello di formazione dell'immagine.

**FALSO.** I `12,5 kHz` non sono osservabili come vibrazione temporale non aliasata con i parametri dichiarati: `PRF=2 kHz` implica Nyquist a `1 kHz`; il CPHD Capella disponibile, con PRF circa `10,193 kHz`, arriva a circa `5,097 kHz`. Una larga banda Doppler focalizzata non sostituisce la frequenza di campionamento del micro-moto.

**FALSO.** La matrice `Y=A(Kz,z)h` pubblicata non e un operatore elastodinamico. Per un mezzo elastico servirebbe almeno

`rho*u_ddot - div(C:epsilon(u)) + D_Q(u) = s`,

con topografia, densita, `Vp`, `Vs`, `Q`, fratture, cavita, acqua, condizioni al contorno e proiezione LOS del radar. Il numero d'onda verticale elastico dipende da frequenza e componenti orizzontali, non dalla baseline orbitale nello stesso modo della TomoSAR elettromagnetica.

## Si puo renderlo valido?

**FALSO - non con una correzione locale al software.** Cambiare velocita del suono, frequenza, segno dell'asse o numero di bin puo spostare le immagini in profondita, ma non aggiunge l'informazione mancante.

**CONFERMATO - si puo progettare un nuovo esperimento valido:**

1. Definire prima un unico modello, passivo oppure attivo, e un forward model elastico/viscoelastico 3D.
2. Misurare sul sito `Vp`, `Vs`, densita e `Q`, includendo calcare reale, granito ipotizzato, fratture, topografia e accoppiamento fluido-solido.
3. Installare un array 2D denso di geofoni a tre componenti o DAS, con apertura confrontabile con la profondita e registrazioni di ore o giorni.
4. Preferire, se autorizzata, una sorgente controllata broadband, sincronizzata e ripetuta in piu posizioni; altrimenti stimare esplicitamente distribuzione e variabilita delle sorgenti passive.
5. Usare il SAR solo come canale ausiliario di vibrometria, calibrato simultaneamente contro geofoni e possibilmente osservato da piu direzioni LOS.
6. Invertire dispersione, tempi di arrivo e forme d'onda con kernel di sensibilita, risoluzione e incertezza, non con la sola FFT di una linea.
7. Congelare pipeline, ROI, soglie e criteri prima di vedere i risultati; pubblicare dati, codice, manifest delle acquisizioni e ogni output.
8. Validare in cieco prima su siti con cavita e profondita note, con controlli positivi e negativi appaiati; poi confrontare Giza con metodi indipendenti.

La tomografia da rumore ambientale e una tecnica reale, ma usa correlazioni fra coppie di stazioni, array densi, curve di dispersione e inversioni 2D/3D; non una singola trasformata che converte frequenza in profondita: [Nishida, Takagi e Takeo, 2024](https://doi.org/10.1186/s40645-023-00605-8). Le sorgenti urbane localizzate violano inoltre le ipotesi ideali e richiedono modellazione o array processing dedicato: [Zhang et al., 2022](https://doi.org/10.1016/j.jappgeo.2022.104755).

## Conclusione

**FALSO.** Anche concedendo che pilastri, granito e falda esistano esattamente come dichiarato, non segue che le immagini Biondi-Malanga li abbiano misurati. La presenza reale del bersaglio non convalida uno stimatore non identificabile.

**CONFERMATO.** Nel caso favorevole quelle strutture potrebbero alterare un campo sismico e una parte del moto superficiale potrebbe, se abbastanza grande e coerente, essere misurabile dal SAR. Ampiezza e rapporto segnale/rumore effettivi a Giza sono **NON VERIFICABILI** con i dati pubblici.

**FALSO.** Il prodotto attuale non supporta geometrie metriche a 648 m. Il massimo risultato difendibile, prima di una calibrazione geofisica, e una mappa candidata di moto o risposta superficiale, non una fotografia del sottosuolo.

**CONFERMATO.** L'idea generale puo essere trasformata in ricerca seria solo cambiando natura all'esperimento: SAR piu array sismico, modello elastodinamico, calibrazione, controlli ciechi e replica pubblica. Se il vincolo resta "un solo passaggio satellitare, nessun sensore a terra", le strutture 3D metriche dichiarate non diventano scientificamente valide.

La migliore obiezione tecnica a favore di Biondi e questa: un bersaglio sotterraneo enorme e coerentemente accoppiato puo modificare modi propri e campo vibratorio superficiale; granito ad alto `Q` puo trasmettere bene pochi hertz; un SAR ad alta risoluzione puo campionare molti punti della superficie. **Regge come motivazione per fare un esperimento. Non regge come validazione delle immagini gia mostrate**, perche restano non dimostrati sensibilita, funzione di Green, separazione sorgente-struttura, risoluzione e controllo cieco.
