# Audit indipendente della ricerca SAR su Cheope (Claude, 14 settembre 2026)

Cartella separata: `06_audit_claude_20260914/`. Nessun file precedente e' stato
modificato. Nessun dato SAR e' stato aperto: i controlli numerici leggono soltanto
gli array archiviati del 12-13 settembre e i JSON diagnostici di Codex. Gli script,
le uscite e le figure sono in `controlli/`, con impronte in `MANIFEST_SHA256.txt`.
Percorsi relativi a `~/giza_sar_per_codex`; B indica
`02_nostri_conti/cheope_calibrazione`, C indica `03_codice/cheope_calibrazione`.

## 0. La risposta in dieci righe

Con questi dati e questa catena non riconosciamo le camere di Cheope, e il motivo
non e' un parametro sbagliato. Tre fatti, tutti verificati sugli array archiviati:

1. La serie Y prodotta dal tracking (512 spostamenti per patch) e' indistinguibile
   da rumore di stima: spettro bianco, nessun eccesso a bassa frequenza, ampiezza
   0,3-0,8 millesimi di metro cioe' 0,003-0,008 pixel, nessuna riproducibilita'
   fra le due date a nessuna delle 394 quote provate (correlazione massima 0,099
   su 155.236 coppie di quote, contro 0,054 del nullo).
2. Il cubo Fourier e' il modulo della trasformata di quel rumore: per pixel segue
   la statistica di Rayleigh con scarto massimo 0,02 dalla densita' teorica.
   I "contrasti favorevoli" R>1 sono fluttuazioni entro 1,5 deviazioni della
   dispersione di R sulle altre quote.
3. Tutti i risultati ottenuti con la pseudoinversa (screening del 5 settembre,
   scelta di 10.511 Hz e -24 m, deficit "diagnostico ripetibile" del 12 settembre,
   incrocio raw6250, allineamento a 150 gradi del 13 settembre) sono artefatti
   numerici: oltre il 99,98% dell'energia dei cubi viene da 1-5 modi singolari
   con s/s_max sotto 1e-10, amplificati fino a 1,4e10 volte. Il cubo "diagnostico"
   e' un solo vettore singolare: la sua sola forma in quota riproduce il rapporto
   1,35 su entrambe le date. Codex aveva questi numeri nei propri JSON.

Sotto c'e' un problema che nessun tracker migliore risolve: nel modello pubblicato
la quota e' la frequenza temporale della serie Y rietichettata in metri
(0,0535 Hz per metro sul 4 ottobre, 0,0438 sul 16 settembre). Nessuna fonte lega
quella frequenza a una profondita' con una legge fisica. La strada cambia: prima
un unico esperimento di gate sull'osservabile reale (banda divisa, sezione 7),
poi, solo se passa, il resto. La proposta subpixel di Codex va respinta.

## 1. Che cosa ho fatto

Letti per intero: il briefing di passaggio, `00_LEGGIMI_PRIMA.md`,
`BRIEFING_CONTROLLO_POSITIVO.md`, gli inventari `PAPER.md`, `LIBRO.md`,
`CONFERENZE.md`, `RECUPERO_ALLEGATO_LIBRO.md`, `RELAZIONE.md` e
`CONFRONTO_CODICE.md` della rilettura del 13 settembre, `capella_finale/RELAZIONE.md`,
`SPEC_HOLDOUT.md`, `ESITO_VERIFICA_HOLDOUT.md`, le relazioni del controllo positivo
del 12-13 settembre (GG/SC, diagnosi piano-angolo, Fourier, quota, forma reale,
risposta alla nota), le tre relazioni del 14 settembre (A/A1, A2, B1) con la nota
di trasferimento, `AUDIT_FISICO.md`, `NOTA_DAGGER_T_2PI.md`, la ricerca online e
la proposta non eseguita.

Letti direttamente negli originali: il paper finale MDPI (pagine 10-18 del PDF
estratto: sezioni 3.1, 3.2, 4, equazioni 20-24, formula di risoluzione, Tabella 2),
il paper navi 2019 (RS 11,766, pagine 4 e 9), il paper vulcani 2022 (RS 14,3828,
pagine 3-8), i metadati Capella delle due acquisizioni.

Letti nel codice: `C/inversione_pubblica/tomography.py` e `geometry.py`,
`C/capella_integrazione/run_tracking.py`, `correlation.py`, `config.json`,
`C/capella_finale/inversion.py`, `C/fourier_cavita/numerics.py`.

Eseguiti tre controlli numerici (`controlli/controllo_01..03*.py`, uscite
`CONTROLLO_01..03.json`, quattro figure). Due lettori indipendenti hanno
verificato le citazioni documentali di Codex e il codice del forward B1;
le loro conclusioni sono riportate nella sezione 9 solo dove le ho ricontrollate.

## 2. Gli errori sostanziali, con i numeri

### 2.1 La pseudoinversa ha prodotto cubi di rumore amplificato

Il ramo primario usa `pinv` con `rcond=1e-12` (`C/capella_finale/inversion.py:107-118`).
Il dizionario A e' 512 righe per 881 quote, con colonne quasi identiche fra quote
vicine (coerenza 0,922 fra colonne adiacenti nel primario). I valori singolari
scendono da 48,6 a sotto 5e-11; il rango a `rcond` e' 225 (4 ottobre) e 184
(16 settembre). Codex ha registrato in `B/controllo_positivo_20260912/1004/measurement/OPERATORI_PRIMA_DI_Y.json`:
`inverse_noise_gain_operator_norm = 1.38e10`, `compound_relative_recovery_error = 0.875`
(un sintetico a tre sorgenti senza rumore viene recuperato con errore 87,5%),
e per il diagnostico `numerical_rank = 7`, guadagno 1,54e9, errore 99,7%.

Ho ricostruito A dai `kz_rad_m` archiviati, rifatto la SVD (scarto massimo dai
valori singolari archiviati 1,5e-15), proiettato la Y reale sui modi e pesato con
i pesi della pseudoinversa (`CONTROLLO_01.json`, chiave `pinv_energy_fraction_by_singular_band`):

| Ramo, data | Modi ben condizionati (s/s_max > 1e-2) | Loro quota dell'energia del cubo pinv | Modi con 1e-12 < s/s_max <= 1e-10 | Loro quota dell'energia |
| --- | ---: | ---: | ---: | ---: |
| Primario, 4 ottobre | 200 | 6e-21 | 5 | 99,997% |
| Primario, 16 settembre | 160 | 2e-20 | 4 | 99,979% |
| Diagnostico demean/slant, 4 ottobre | 2 | 4e-21 | 1 | 99,991% |
| Diagnostico demean/slant, 16 settembre | 2 | 4e-21 | 1 | 99,995% |

Il modulo medio dei cubi pinv vale 145.000-220.000 unita' contro una Y di
7-9 decimillesimi di metro: un fattore 1,6e8-3,1e8 (`pinv_cube_mean_modulus_over_Y_rms`).
Il cubo Fourier dello stesso ramo e della stessa Y vale 2,2e-5-2,6e-5, cioe'
0,03 volte la Y, come atteso per la somma coerente di 512 campioni scorrelati
(1/sqrt(512) per il valore medio di Rayleigh da' 0,039). I profili verticali
pinv e Fourier dello stesso pixel hanno correlazione mediana 0,019 (4 ottobre)
e 0,013 (16 settembre): la pseudoinversa non ha nulla a che vedere con la
somma di Fourier sugli stessi dati (`FIG_pinv_vs_fourier.png`).

Il paper descrive l'inversione come "the best approximation of a matrix operator
performing the digital Fourier transform of Y ... obtained by doing pulse
compression" (PDF finale, p. 15, dopo l'eq. 24). Non descrive una pseudoinversa
di Moore-Penrose. La scelta del 5 settembre di fissare `raw_pinv` come primario
(`AUDIT_FISICO.md`, sezione 3) era gia' contraria al testo; qui si vede che era
anche numericamente fatale.

Conseguenze da trarre, che Codex non ha tratto:

- Il rapporto GG del primario cambia da 1,15 a 0,96 a 0,93 a seconda di quali
  modi sotto 1e-2 si includono (`GG_SC_ratios_by_mode_truncation`): non e' una misura.
- Il "risultato favorevole e ripetibile nel diagnostico" (`RELAZIONE_GG_SC.md`,
  1,352/1,181 GG e 1,319/1,392 SC) viene da un cubo che e' un solo vettore
  singolare v7(z) moltiplicato per un coefficiente per pixel. La sola forma
  |v7(z)|, campionata alle quote del nucleo e dell'anello GG senza alcun dato,
  da' R = 1,348 (4 ottobre) e 1,349 (16 settembre) (`CONTROLLO_02.json`,
  `FIG_modi_singolari.png`). Il "deficit" della Galleria e' scritto nell'operatore.
- L'incrocio raw6250/slant del 12 settembre (1,183/1,192) e l'allineamento a
  150 gradi su entrambe le date del 13 settembre (`forma_reale_20260913`) stanno
  nello stesso ramo geometrico a rango 7-8: l'angolo e' quello di una funzione
  liscia dell'operatore, non della Galleria. Anche il massimo "al bordo superiore"
  della scansione in quota e' la forma a U dei modi amplificati (figura).
- La selezione della frequenza 10.511,2 Hz, dell'offset -24 m, del segno e della
  geometria del 5 settembre e' avvenuta massimizzando rapporti calcolati su
  questi cubi. Il "parametro appreso e bloccato" e' stato appreso sul rumore
  numerico. Tutto cio' che lo eredita (12 e 13 settembre) eredita quella scelta.

L'obiezione "Codex lo sapeva" regge solo in parte: `capella_finale/RELAZIONE.md`
dichiara che nessuna inversa supera il criterio di precisione e che rcond non
e' accuratezza; ma le stesse relazioni presentano come "elemento positivo reale"
rapporti che non possono essere altro che rumore amplificato, e il briefing di
passaggio li ripete come risultati "da considerare".

### 2.2 L'ipotesi geometrica "slant" non ha apertura tomografica

`C/inversione_pubblica/geometry.py:78-123` calcola due fattori: `graphic_factor`
= 4 pi |B_perp| / (r sin theta), che copia la formula stampata (norma della baseline
perpendicolare alla LOS), e `geometric_factor` = 4 pi (LOS_i - LOS_ref) . asse di
quota, che e' la vera derivata della fase radar rispetto alla quota. Il secondo e'
fisicamente corretto per una TomoSAR e proprio per questo e' quasi nullo su una
sola orbita: lo scarto di kz lungo i 512 look e' 0,0044 rad/m (4 ottobre) e
0,0032 (16 settembre), cioe' una risoluzione di Fourier di 1.441 e 1.985 metri
(`CONTROLLO_01.json`, `fourier_height_resolution_2pi_over_span_m`). Codex lo aveva
misurato in altra forma ("sopra meta' potenza sull'intero dominio di 220 m",
`fourier_cavita_20260913/RELAZIONE.md`) e ha continuato a usare questo ramo per
contrasti fra un nucleo e un anello distanti 10-20 metri. Non e' un errore
di lettura del paper: il paper non contiene questa ipotesi. E' una scelta nostra
che non poteva produrre nulla e ha prodotto artefatti tramite la pinv.

### 2.3 Il ramo primario e' una trasformata di Fourier nel tempo: la quota e' una frequenza

Nel ramo "norma baseline" kz e' lineare nel tempo delle coppie con R^2 = 0,999997
e residuo massimo 0,0089 rad/m su 5,5 (`kz_linear_fit_*`). Quindi
exp(i kz_i z) = exp(i 2 pi f(z) t_i) con f(z) = 0,0535 Hz per metro di quota
(4 ottobre) e 0,0438 (16 settembre). Il tomogramma h(z) e' lo spettro temporale
della serie Y del pixel, con l'asse delle frequenze rietichettato in metri:

| Quota nel dominio inverso | Frequenza temporale, 4 ottobre | 16 settembre |
| --- | ---: | ---: |
| Nucleo GG, 3,15-21,85 m | 0,17-1,17 Hz | 0,14-0,96 Hz |
| Sotterranea, -51,8 m | -2,77 Hz | -2,27 Hz |
| Massimo scansione, +81,25 m | 4,35 Hz | 3,56 Hz |
| Bordo, +140 m | 7,49 Hz | 6,13 Hz |
| Nyquist delle 512 coppie | 15,6 Hz | 16,1 Hz |

Il segno della frequenza e' il verso di rotazione del vettore (range, azimuth)
impacchettato come numero complesso: quote positive e negative sono i due versi.

Da qui seguono due identita' esatte che Codex ha lasciato come dubbio:

- La frequenza d'indagine f entra solo come kz = g_i f / v
  (`geometry.py:133`): quindi h_f(z) = h_f'(z f / f'). Cambiare f stira l'asse
  delle quote, non cambia nulla nell'immagine. L'offset di quota trasla l'asse.
  La "famiglia di 11 frequenze e 31 offset" del 5 settembre era una registrazione
  affine (scala e traslazione) dell'asse delle frequenze di una serie di rumore
  sulle quote di due camere: due parametri per due vincoli.
- Il libro lega la frequenza a B_shift fra master e slave (kobo.436-443):
  nella nostra catena quel legame non esiste, perche' la Y e' una sola e fissa.
  La differenza e' reale e Codex l'ha notata; qui aggiungo che nella nostra
  versione f non e' affatto un parametro fisico.

### 2.4 La Y tracciata e' rumore di stima

`CONTROLLO_01.json`, chiavi `Y_rms_modulus_m`, `lag1_autocorrelation_median`,
`energy_fraction_*`, `FIG_spettro_Y.png`:

| Grandezza | 4 ottobre (3.139 patch) | 16 settembre (2.709 patch) | Riferimento bianco |
| --- | ---: | ---: | ---: |
| RMS spostamento azimuth | 0,30 mm = 0,0071 pixel | 0,35 mm = 0,0075 pixel | |
| RMS spostamento range | 0,65 mm = 0,0026 pixel PFA (0,25 m) | 0,81 mm = 0,0027 pixel PFA (0,30 m) | |
| Autocorrelazione a passo 1 | -0,092 | -0,082 | 0 |
| Energia in \|f\| <= 0,2 Hz | 1,16% | 0,87% | 1,28% / 1,24% |
| Energia in \|f\| <= 0,5 Hz | 2,83% | 1,84% | 3,2% / 3,1% |
| Energia della media / totale | 1,37% | 1,31% | ~0,2% |
| Energia per modo singolare (primi 10) | 0,11-0,16% ciascuno | 0,09-0,14% | 0,195% = 1/512 |

La serie e' bianca, con una leggera attenuazione sotto 5 Hz coerente con una
differenza fra posizioni stimate in look adiacenti; non ha tendenze, non ha
righe. Il tracking usa immagini con correlazione mediana 0,9945 (`METRICHE.json`):
le coppie adiacenti condividono il 99,8% della banda, quindi le due immagini sono
quasi identiche e lo spostamento misurato e' la differenza fra due stime di
posizione dello stesso speckle. E' esattamente cio' che la correlazione a passo 1
negativa indica.

Non e' una prova che il terreno non vibri. E' la prova che questo osservabile,
su queste patch di 4 metri prese su tutto il rettangolo senza selezione di punti,
non contiene un segnale distinguibile dal rumore. Gli autori selezionano punti
brillanti e stabili con soglie (navi 2019, p. 4, Tabella 1); la nostra
configurazione non lo fa (`C/capella_integrazione/config.json`,
`quality_rejection = null`). Questa e' la differenza implementativa che conta,
gia' elencata da Codex in `CONFRONTO_CODICE.md`; qui si vede il suo effetto.

### 2.5 Nessuna riproducibilita' fra le due acquisizioni

Le uscite sigillate della scansione in quota del 13 settembre contengono i
valori Fourier del ramo primario in 3.132 punti fisici della Galleria per 394
quote e in 126 punti della Sotterranea per 635 quote, su entrambe le date.
Correlando punto per punto i valori del 4 ottobre con quelli del 16 settembre
(`CONTROLLO_01.json`, `cross_date_reproducibility_quota_fourier_samples`;
`CONTROLLO_02.json`; `FIG_riproducibilita_date.png`):

| Confronto | Valore |
| --- | ---: |
| GG, stessa quota nominale | 0,046 |
| GG, mediana sulle 394 quote | 0,019 |
| GG, massimo su tutte le 394 x 394 coppie di quote | 0,099 |
| GG, nullo con punti permutati, 95-esimo percentile e massimo su 200 estrazioni | 0,032 e 0,054 |
| GG, entro la stessa data, quote a 0,25 m di distanza | 0,87 e 0,90 |
| GG, entro la stessa data, quote a 1,5 m di distanza | 0,11 e 0,05 |
| SC, stessa quota nominale (126 punti) | -0,016; nullo fino a 0,40 |

Il campo Fourier si decorrela in quota su 1,1-1,4 metri, cioe' sulla cella di
risoluzione di Fourier del rumore, e non ha alcuna struttura in comune fra due
passaggi del satellite, a nessuna quota e a nessuna combinazione di quote.
La matrice completa esclude anche un errore di registrazione verticale fra le
date. Un segnale di cavita', qualunque sia il suo meccanismo, dovrebbe essere
lo stesso nelle due date. Non c'e'.

### 2.6 I "contrasti favorevoli" del ramo Fourier sono fluttuazioni

`CONTROLLO_03.json`: la dispersione di R sulle quote alternative della stessa
scansione e' 0,060/0,081 (GG) e 0,254/0,269 (SC). R alla quota nominale e' a
+1,5 e -0,1 deviazioni (GG, 94-esimo e 53-esimo percentile) e +0,5 e +1,0 (SC).
Il modulo Fourier per pixel segue la densita' di Rayleigh con coefficiente di
variazione 0,528 contro il teorico 0,523 e scarto massimo dell'istogramma
0,021 e 0,012. Sono medie di modulo di rumore su 60 e 6 punti correlati.
Codex aveva ragione a scrivere che il massimo non cade alla quota nominale;
qui si aggiunge che i valori alla quota nominale non hanno nulla di speciale.

### 2.7 B1 e' stato disegnato nel regime sbagliato e non riguarda le camere

B1 inietta 1 e 5 mm a 2,317 e 5,173 Hz in look di durata T/2 = 16 s. Il paper
stesso (p. 12, eq. 12) descrive l'effetto di una velocita' in range come
spostamento in azimuth, valido quando il moto e' lento rispetto all'apertura;
sopra 1/16 s = 0,06 Hz il moto produce repliche di fase, come la nota di
trasferimento di Codex calcola (repliche a 3,8-4,1 m per 2,3 Hz, fuori dalla ROI).
B1 misura dunque un effetto di bordo quantizzato a 1/256 pixel, non uno
spostamento; il recupero della frequenza a 5 mm e' reale nel modello ma non
dimostra che il tracker misuri il moto, e l'unico regime in cui lo potrebbe
(sotto 0,06 Hz, cioe' sotto 1-1,4 m di "quota") non e' stato provato. Nessuna
parte di B1, A, A2 tocca la Y reale o la profondita'. La proposta di raffinare
il subpixel (`ricerca_online_20260914/PROSSIMO_PASSO.md`) misurerebbe la
convergenza di un misuratore su sintetici; non risponde alla domanda posta.

## 3. Che cosa descrivono davvero gli autori (domanda 1)

La catena pubblicata, letta negli originali, e':

1. Una SLC spotlight (CSG, Tabella 2 p. 16: sei immagini singole 2021-2022).
2. DFT2, due finestre master/slave larghe meta' banda Doppler (BDL = BCD/2),
   spostate a passi (BCD - BDL)/ND, con "Nc rigid shifts of the master-slave
   system" (p. 10-11). ND, Nc, la separazione master-slave e il numero k di
   look non sono dati.
3. Pixel tracking fra master e slave: "the instantaneous displacement is
   estimated between the master image with respect to the slave" (p. 13);
   "{a, b} are the instantaneous shifts estimated by the coregistrator" (p. 15,
   eq. 20). Nel riferimento navi 2019 (p. 9) shift range e azimuth sono parte
   reale e immaginaria; selezione di punti brillanti e stabili, soglie e
   sottrazione degli offset iniziali (p. 4, Tabella 1).
4. Y = [y(1) ... y(k)] complesso (eq. 21); A con voci exp(j 2 pi kz_i t z_j) e
   Kz = 4 pi B_perp / (lambda r sin theta) con lambda "sound wavelength"
   (eq. 22); Y = A h; h = A dagger Y "performing the DFT of Y ... by doing pulse
   compression" (eq. 23-24, p. 15).
5. Risoluzione lambda R / (2A) con 6.000 m/s, "12,500 Hz" nel testo ma 25.000 nella
   frazione, 42.000 m nel testo ma 84.000 nella frazione, risultato 0,92 m (p. 16).
6. Modulo del risultato, normalizzato per tomogramma (libro, kobo.465 e 563);
   dimensioni misurate sull'immagine con la base della piramide come scala
   (paper 5.19); distinzione solido/vuoto rinviata a lavoro futuro.

Ho verificato direttamente le citazioni al centro della rilettura di Codex
(navi p. 9, vulcani p. 7-8, paper finale p. 10-16) e sono fedeli. Codex non
ha trascurato testi; ha trascurato conseguenze:

- Kz = 4 pi B_perp / (lambda r sin theta) e' la formula del numero d'onda di
  quota della TomoSAR interferometrica con la lunghezza d'onda radar sostituita
  da quella sonora. Su una sola orbita B_perp e' lungo la traccia e cresce
  linearmente col tempo: la matrice A e' una DFT temporale. Questo non e' un
  dettaglio di convenzione (2 pi, t, dagger): e' la natura dell'operatore. Il
  paper vulcani lo dice quasi esplicitamente: la focalizzazione avviene
  "in elevation or depth but in the orthogonal dimension of the slant range"
  (p. 8, blocco 9), cioe' con la geometria della TomoSAR, non con una fisica
  acustica.
- Le fonti contengono tre immagini fisiche fra loro incompatibili e nessuna
  derivata: la DFT interferometrica con lambda sonora (paper), la molla con onda
  stazionaria fra superficie e "constraint end" (paper p. 14, che implicherebbe
  una risonanza con z proporzionale a 1/f, non a f), e il "tempo uguale spazio
  diviso velocita', 4.000 m/s nel granito" di Malanga a Spoleto (02:21-02:22,
  che implicherebbe un ritardo di andata e ritorno da una sorgente nota). Il
  codice ne implementa la prima; le altre due non sono implementabili senza
  una sorgente di riferimento o una legge di risonanza, che nessuno fornisce.
- Nel paper non esiste alcun passaggio che leghi la frequenza temporale delle
  vibrazioni a una profondita' in metri, oltre alla formula di risoluzione.
  Ho cercato "depth", "penetrat", "propagat", "delay", "travel" nelle sezioni
  3-4 e nella 5: la profondita' compare solo come etichetta dell'asse.

Cosa manca nelle fonti, in ordine di gravita': la legge profondita'-osservabile;
ND, Nc, B_shift, k e i tempi dei look per ciascuna figura; i criteri di selezione
dei punti usati a Giza; il significato di t e del 2 pi in eq. 22; la trasformazione
dagli indici della DFT alle coordinate metriche del CAD; un esempio numerico
tracciabile.

## 4. Dove il nostro codice differisce (domanda 2)

| Stadio | Fonte | Nostra implementazione | Giudizio |
| --- | --- | --- | --- |
| Dato | CSG spotlight 15 s, 2021-22, destra e sinistra, HH/VV | Capella spotlight 32 s, 2024, una destra e una sinistra | Diverso per costruzione; non replicabile |
| Sottoaperture | Meta' banda, passo (BCD-BDL)/ND, Nc traslazioni rigide | 513 finestre di T/2, passo T/1024, coppie adiacenti (`C/capella_fullrange/inverse.py`, `run_tracking.py:76-84`) | Plausibile; separazione master-slave e k non specificati |
| Tracking | SARPROZ, punti brillanti e stabili, soglie 0,3 e 7, offset iniziali sottratti | NCC su \|SLC\|, patch 96x16 pixel = 4x4 m, Hann, parabola, griglia regolare, nessuna soglia (`correlation.py:21-49`, `config.json`) | Diverso; e' la differenza che determina il livello di rumore |
| Osservabile | range + i azimuth (navi 2019 p. 9) | Identico (`run_tracking.py:94`, `tomography.py:8`) | Riprodotto |
| Steering | exp(j 2 pi kz t z), Kz con norma della baseline | exp(i kz z), kz dalla norma della baseline per LOS (`tomography.py:22`, `geometry.py:109,133`) | Riprodotto a meno di una scala globale; l'ipotesi "slant" e' nostra e vuota |
| Inversione | "DFT ... pulse compression" | Primario: pinv rcond 1e-12 (`inversion.py:107-118`); dal 13 settembre anche A^H Y / N (`numerics.py:68-94`) | La pinv e' una nostra lettura, sbagliata nel testo e nei numeri; il ramo Fourier e' quello del testo |
| Centratura temporale | Non presente | Rami demean (`inversion.py:51-59`) | Nostra; annulla z = 0 e non e' nel metodo |
| Frequenza e velocita' | 12.500 o 25.000 Hz, 6.000 m/s; libro: legata a B_shift | Solo il rapporto f/v, come scala dell'asse (`geometry.py:133`) | Non riprodotto il ruolo fisico, se esiste |
| Visualizzazione | Modulo, normalizzato per tomogramma | Modulo dopo la somma complessa | Riprodotto |
| Georeferenziazione | Non specificata; geocoding 3D nel paper vulcani | Lungo la normale al piano slant, con offset di quota fittato | Plausibile; l'offset -24 m e' stato scelto sui cubi pinv |

L'obiezione di un ingegnere dalla loro parte, "avete tracciato tutto senza
selezione, con un correlatore vostro, e invertito con una pseudoinversa che
il nostro testo non descrive", regge integralmente come limite alla pretesa di
replica. Non regge come difesa delle immagini: la selezione dei punti puo'
abbassare il rumore, non puo' creare una legge di profondita'; e sui nostri
dati l'osservabile e' rumore, non un segnale mal invertito.

## 5. I nostri test potevano fallire per errori nostri? (domanda 3)

Si', ma nel verso opposto a quello temuto: gli errori nostri hanno prodotto
falsi positivi, non falsi negativi. La pinv ha generato "deficit ripetibili",
"allineamenti a 150 gradi" e "massimi al bordo" dal nulla; i criteri di forma
e di quota del 12-13 settembre sono stati applicati a cubi che erano un vettore
singolare o cinque, e quindi non potevano ne' passare ne' fallire in modo
informativo. Il ramo Fourier e' corretto (scarto 2,5e-8 dalla somma
indipendente, coerente con complex64) e li' i test hanno dato l'esito giusto:
nessuna localizzazione. Gli audit aritmetici di Codex (887.543 controlli in
B1, 2,6 milioni di interpolazioni nella scansione) verificano che il codice
calcoli cio' che dichiara; non verificano che cio' che calcola abbia un
contenuto informativo. Nessuno dei rapporti ha mai misurato la
riproducibilita' dell'osservabile, che e' il primo requisito di una misura.

I risultati favorevoli, riesaminati uno per uno:

| Risultato | Ramo | Verdetto |
| --- | --- | --- |
| Deficit diagnostico GG/SC su due date (12/9) | demean_pinv slant 6250 | Artefatto: un solo modo singolare, R 1,35 senza dati |
| Deficit GG raw6250 slant (12/9) | raw_pinv slant | Artefatto dello stesso tipo |
| Asse a 150 gradi su due date (13/9) | raw_pinv slant 6250 | Forma di un modo liscio; spiega 0,2% e 0,06% del residuo |
| R>1 GG e SC su due date nel Fourier primario (13/9) | Fourier | Fluttuazione entro 1,5 sigma della dispersione sulle quote |
| Massimi a +81 e +130-140 m (13/9) | Fourier | Massimi di rumore Rayleigh, non riproducibili fra date |
| Trasferimento della firma GG artificiale nei rami raw (13/9) | pinv | Un sintetico generato da A e invertito da A^+; irrilevante |
| A2 4/4 gruppi; B1 26/32 frequenze a 5 mm (14/9) | sintetici | Reali nel modello; non riguardano Y reale ne' profondita' |

## 6. Il modello fisico consente di identificare una profondita'? (domanda 4)

No, e non per mancanza di parametri. Nel ramo che copia la formula stampata la
profondita' e' una frequenza temporale della serie degli spostamenti di superficie
moltiplicata per una costante che dipende da f/v (scelta a mano), dalla velocita'
del satellite, dalla distanza e dall'angolo (diversi fra le due date: 18,7 e
22,8 m per Hz). Perche' questa frequenza corrisponda a una profondita' servirebbe
una legge fisica che nessuna fonte enuncia. Le alternative concepibili portano a
scale opposte: una risonanza fra superficie e cavita' da' z proporzionale a 1/f,
un ritardo di eco da' z proporzionale a un tempo di volo che nessuno misura in
assenza di una sorgente a tempo noto. Frequenze ambientali (microsismi a
0,1-0,3 Hz, traffico a 5-20 Hz, vento), risonanze di dimensione delle camere,
effetti d'aspetto del radar e rumore di stima producono tutti "quote" nel
tomogramma senza alcuna cavita' a quella quota. L'ambiguita' e' completa.

Ci sono poi due impedimenti strumentali che valgono anche per gli autori, se i
loro look durano 7,5 s come dice il libro (kobo.412-426): le quote fra 3 e
140 metri corrispondono qui a 0,14-7,5 Hz, tutte sopra 1/(durata del look), dove
uno spostamento non puo' essere registrato come tale (eq. 12 del paper vale per
moti lenti rispetto all'apertura) e il moto compare come repliche di fase; e
le repliche a quelle frequenze cadono a 0,3-13 metri dal bersaglio, dentro o
fuori la patch a seconda della "quota". Nessuna fonte fornisce la funzione di
trasferimento di questo regime.

Le validazioni dichiarate (Vesuvio con stazioni INGV, Mosul con GNSS) riguardano,
nel migliore dei casi, frequenze temporali di vibrazione superficiale e velocita'
PS-InSAR: convaliderebbero il primo stadio, non una profondita'. Non le ho
ricalcolate e non le dichiaro false; dichiaro che non possono, per costruzione,
validare l'asse delle quote.

## 7. L'unico esperimento giustificato (domanda 5)

Con i dati disponibili non esiste un esperimento sulle camere che possa riuscire
per ragioni fisiche: manca la legge di profondita' e l'osservabile e' rumore.
Esiste pero' un esperimento che decide se ha senso continuare: verificare se la
Y reale contiene un segnale riproducibile dentro la stessa acquisizione,
indipendentemente dalla georeferenziazione, dall'operatore e dalla profondita'.

Test a banda divisa (split-spectrum) del primo stadio: da ciascuna SLC si
formano due serie di 513 look usando due meta' disgiunte della banda in range
(stesso tempo lento, speckle indipendente), si tracciano entrambe con lo
stesso tracker sulle stesse patch, e si correla per ogni patch la serie Y della
meta' bassa con quella della meta' alta. Un segnale fisico di superficie e' comune
alle due meta'; il rumore di stima no. Protocollo, criteri di successo e regola
di arresto sono in `PROPOSTA_ESPERIMENTO.md`. Costo stimato dal registro del
12 settembre: circa due ore di calcolo e 20 GB, nessun download. Esito atteso
se la Y e' rumore: correlazione mediana entro +/-0,05 e frazione di patch sopra
soglia uguale al nullo; se c'e' segnale: frazione di patch significative molte
volte il nullo, su entrambe le date. Un esito positivo non validerebbe alcuna
profondita': autorizzerebbe soltanto a caratterizzare lo spettro e la mappa di
quel segnale. Un esito negativo chiude la linea tomografica su questi dati.

La proposta subpixel di Codex va respinta: non tocca la Y reale, non tocca la
profondita', e raffina un misuratore in un regime (2-5 Hz su look di 16 s) in cui
l'osservabile non e' uno spostamento.

## 8. Informazioni esterne che risolverebbero le ambiguita'

1. Un esempio numerico tracciabile degli autori per una sola linea tomografica:
   identificativo del prodotto SLC, ND, Nc, separazione master-slave, elenco dei
   tempi dei look, punti selezionati con criteri, Y complessa, Kz con unita' e
   significato di t, operatore usato, h complessa prima del modulo, trasformazione
   agli assi metrici. Risolverebbe ogni dubbio di replica; non risolverebbe la fisica.
2. La legge fisica che lega l'osservabile alla profondita', con derivazione e
   con un caso di profondita' nota misurata in modo indipendente (una cavita'
   artificiale, un tunnel rilevato).
3. I segnali INGV e i tomogrammi sincroni usati per il Vesuvio, con istanti,
   trasformazioni e residui: direbbero se il primo stadio misura vibrazioni reali.
4. Gli allegati "Author Response" della revisione MDPI (non recuperati) e il
   capitolo SAR di "Giza. La citta' svelata" (2026): potrebbero contenere i
   parametri operativi, non la legge di profondita'.
5. Per la nostra parte: la quota ellissoidica reale del pavimento. Malanga
   mostra un apice di Cheope a 198 m sul mare con altezza attuale 138 m
   (`01_loro/conferenza_citta_nascosta_atto_finale.txt`, 00:33), cioe' base a
   circa 60 m sul mare; con l'ondulazione del geoide a Giza (dell'ordine di 15 m
   nei modelli globali, da verificare) la quota ellissoidica sarebbe circa 75 m,
   come il riferimento del protocollo, e il pavimento "condizionale" a 51 m del
   fit del 5 settembre starebbe 20-25 m sotto quello reale. Non incide sulle
   conclusioni (la matrice fra date copre tutte le coppie di quote), ma
   conferma che il fit ha inseguito rumore.

## 9. Lettori indipendenti

Due agenti hanno lavorato in sola lettura: uno sulle citazioni documentali
(paper finale e preprint, riferimenti navi/vulcani, conferenze, libro, peer
review), uno sul codice di B1 e A2. Le loro conclusioni sono integrate nel
documento `LETTORI_INDIPENDENTI.md` con l'indicazione di che cosa ho
ricontrollato personalmente e di che cosa resta loro.

## 10. Giudizio sulla strada seguita

Codex ha lavorato con disciplina formale esemplare: protocolli sigillati prima
dei risultati, audit aritmetici, limiti dichiarati, nessuna riaccordatura a
posteriori. Ha letto le fonti con cura e ha corretto onestamente i propri
argomenti troppo forti. Ma ha commesso un errore di sostanza che ha condizionato
tutto dal 5 settembre in poi: ha promosso a primario e a "diagnostico" due
pseudoinverse che i suoi stessi controlli davano per numericamente inutilizzabili,
e ha poi costruito nove giorni di test (forma, angolo, quota, trasferimento,
A, A2, B1) sopra cubi che erano rumore numerico, o sopra sintetici, senza mai
porsi la domanda preliminare di ogni misura: l'osservabile e' riproducibile?
La domanda costa dieci minuti sugli array gia' archiviati e la risposta e' no.

La strada cambia cosi': si ritirano i risultati "favorevoli" dei rami pinv; si
tiene il ramo Fourier come unico operatore legittimo; si esegue il gate a banda
divisa; se fallisce, si chiude la linea tomografica su questi dati e si
pubblica il perche' (sezione 2); se passa, si caratterizza il segnale di
superficie senza etichettarne le frequenze come profondita' finche' non esiste
una legge che lo giustifichi. Il 3D e i pozzi a 648 m non sono all'ordine del
giorno.

## 11. Limiti di questo audit

Non ho ascoltato gli audio delle conferenze ne' letto l'intera parte archeologica
del paper; ho verificato negli originali i passaggi metodologici e quelli citati.
Non ho rieseguito il tracking o la formazione dei look: ho verificato che i cubi
archiviati coincidano con inversa per Y (scarto 2,5e-8) e con la somma di Fourier.
La conclusione "Y e' rumore" vale per il tracker e la griglia usati; un tracker con
selezione di punti brillanti potrebbe avere un rumore minore, ed e' esattamente
cio' che il gate proposto puo' misurare anche in una variante secondaria.
Non ho verificato le validazioni INGV degli autori. Il numero sull'ondulazione
del geoide e' indicato come da verificare.

## 12. File prodotti

- `controlli/controllo_01_operatori_scale_spettri.py` e `CONTROLLO_01.json`:
  scala di Y, spettro, linearita' di kz, energia per modo, confronto pinv/Fourier,
  rapporti per troncamento, riproducibilita' fra date.
- `controlli/controllo_02_figure_modi_riproducibilita.py` e `CONTROLLO_02.json`:
  forme dei modi, rapporto dal solo modo 7, matrice completa fra date, nullo.
- `controlli/controllo_03_dispersione_R_rayleigh.py` e `CONTROLLO_03.json`.
- `controlli/FIG_modi_singolari.png`, `FIG_spettro_Y.png`,
  `FIG_riproducibilita_date.png`, `FIG_pinv_vs_fourier.png`.
- `controlli/modi_*.npz`: primi otto vettori singolari per ramo e data.
- `PROPOSTA_ESPERIMENTO.md`, `LETTORI_INDIPENDENTI.md`, `MANIFEST_SHA256.txt`.
