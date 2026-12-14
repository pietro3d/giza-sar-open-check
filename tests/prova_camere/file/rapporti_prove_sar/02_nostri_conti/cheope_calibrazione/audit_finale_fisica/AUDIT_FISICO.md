# Audit fisico, a favore della migliore interpretazione verificabile

5 settembre 2026. Ambito: fonti primarie, significato degli operatori, errori
nostri, requisiti per un confronto conclusivo. Nessuna nuova inversione reale
o ricerca di parametri e stata eseguita in questo ramo. I risultati delle
nuove catene full-range spettano al rapporto del coordinatore, non a questo
documento. Le verifiche aritmetiche sono in `RICALCOLI.json` e nella checklist.

## 1. Fonti lette prima dei nostri risultati

- Paper **pubblicato**, `01_loro/paper_2022_pagina_MDPI.txt`, sezioni 3-4,
  eq. 19-24, paragrafi 5.2, 5.3 e 5.19, tabelle 1-2. Il PDF/testo con nome
  `paper_2022_RemoteSensing` non e stato sostituito alla versione pubblicata:
  nel dossier rappresenta una versione precedente.
- Libro EPUB originale fornito dall'utente, SHA256
  `b7bf40b12e3ec036d0562659ea61d461cd565fbfa316d41ac2d9aafb85299b2a`;
  membro `index_split_007.html`, ancore Kobo indicate sotto.
- Spoleto, trascrizione locale `conferenza_spoleto_2026-07-27_GIZA_punta_iceberg.md`:
  01:23-01:36, 01:41:53-01:42:06, 02:18-02:22, 02:40, 02:46.
  Confronto con `conferenza_citta_nascosta_atto_finale.txt`, intervento tecnico
  separato e Joe Rogan 2443. Le trascrizioni sono la fonte disponibile:
  qui non e stata ricontrollata ogni parola sugli audio originali.

Il contenuto tecnico pubblicato propone effettivamente un operatore A e una
sua inversione. Dire semplicemente "non pubblicano alcun operatore" e troppo
forte. Il problema e se osservabile, convenzioni e legame fisico siano definiti
abbastanza da riprodurlo e da attribuire i suoi massimi/minimi a cavita.
La [pagina primaria del paper](https://www.mdpi.com/2072-4292/14/20/5231)
e conservata localmente con le formule, non dedotta dalle nostre note.

## 2. Mappa degli stadi: noto, ricostruibile, ancora ambiguo

| Stadio | Specifica effettivamente presente | Cosa resta da fissare o dimostrare |
|---|---|---|
| Ingresso SAR | Singola SLC; tabelle con piattaforma, alcune date, fascio, geometria nominale e polarizzazione | Identificativi esatti dei prodotti, metadati per ogni immagine interna, storia del focuser e correzioni; le nostre Capella non sono le sei CSG interne del 2022 |
| Sottoaperture | FFT2, maschere mobili master/slave, meta banda Doppler, range preservato; libro Kobo412-417 | ND, numero/step/pairing e normalizzazioni esatti per ciascuna figura; frequenza PFA e tempo fisico non si identificano senza metadata |
| Tracking | Coregistrazione subpixel delle immagini; velocita/accelerazioni producono shift, range walk e sfocatura (eq.12, sez.3.2) | Patch, pesi, soglie, interpolazione, precisione e trasferimento del tracker; certificazione di scatterer singolo; ampiezza apparente non e automaticamente spostamento della roccia |
| Oscillatore e Y | Eq.20 bidimensionale, eq.21 vettore complesso in C^(k x 1); figure con tracce firmate e inviluppo | Packing e segni, unita, fase di riferimento, significato di a/b come ampiezze o shift istantanei, smorzamento e tempi effettivi; nessuna prescrizione trovata di prendere abs(Y) o togliere la media temporale |
| Steering | Eq.22, Kz=4*pi*Bperp/(lambda*r_i*sin(theta)), lambda sonora, baseline disegnata in fig.8d | Proiezione e segno di Bperp, definizione di t e 2*pi aggiuntivo, datum e asse fisico, scelta f/v per figura; derivazione dal campo elastico alla Y misurata |
| Inversione | Eq.23 Y=A h; eq.24 h=A-dagger Y | Dimensioni stampate incoerenti, rango, discretizzazione, pseudoinversa/adjoint/DFT effettiva, soglia numerica o regolarizzazione e trattamento del rumore |
| Interpretazione | Modulo finale; libro Kobo465.1 specifica modulo FFT, non modulo quadro; Spoleto usa blu/buio per galleria | Relazione calibrata fra modulo, vibrazione, materiale e vuoto; la sez.5.19 lascia distinguere solido/vuoto a ricerca futura; nessuna legge universale "buio=aria" |

Le orbite e i tempi possono essere recuperati dai nostri metadati Capella.
Non determinano per questo il parametro acustico o le scelte del software
degli autori. Il reverse engineering di figure raster puo recuperare assi,
colorbar o alcune scale, non in generale la Y complessa e l'operatore che le
hanno generate: quantizzazione, modulo, ritagli e normalizzazioni sono
operazioni non invertibili senza informazioni ulteriori.

## 3. Correzioni indispensabili dei nostri operatori

### Media temporale P

La sottrazione P=I-11^H/k **non compare nelle eq.21-24**. Non e stata trovata
nei passaggi tecnici del libro e nella ricerca testuale nelle conferenze
locali esaminate. Non e una prova sull'intero software privato o su fonti
non disponibili. Togliere la media spaziale di una patch per correlare
immagini e un'altra operazione, non giustifica togliere la media temporale Y.

Con A_ij=exp(i*k_i*z_j), A(:,0)=1 e P A(:,0)=0 esattamente. Un inversore
regolarizzato assegna zero alla componente totalmente non osservabile, non
misura un vuoto a quella quota. La Regina puo intersecare questo piano per
alcuni offset del fit storico. Il deficit va quindi segnalato come imposto
dall'operatore, non interpretato come camera. Nel test generico qui eseguito
la norma di P A(:,0) e precisamente zero.

Prima di un verdetto sul candidato pubblico, e motivato congelare:
`raw_pinv` come confronto primario allo stadio eq.24; `raw_ridge_0.01` come
controllo di stabilita; `demean_pinv` e `demean_ridge_0.01` come diagnostiche
storiche. Y deve restare firmata e complessa fino all'inversione. Il modulo
finale non autorizza il precedente abs(Y). Non si sceglie dopo quale ramo
sia "quello giusto" guardando le camere.

### Pseudoinversa e regolarizzazione

Qui dagger e interpretato come pseudoinversa Moore-Penrose. Il testo parla
anche di DFT/pulse compression e non specifica l'algoritmo numerico: un
adjoint/matched filter normalizzato coincide con la pseudoinversa solo
per dizionari con opportuna ortogonalita, non in generale. La scelta raw
pinv e dunque la lettura inversa dichiarata, non la prova del codice privato.

Se A=U S V^H, la pseudoinversa numerica usa g(s)=1/s per
s>rcond*s_max e zero altrove. Una rcond=1e-12 fissata prima e una convenzione
numerica verificabile, non una soglia fisica pubblicata. La nostra ridge
0.01 usa g(s)=s/(s^2+(0.01*s_max)^2): non e la stessa operazione. Il caso
senza ridge puo esaltare modi piccoli e rumore; la stabilita di un risultato
va studiata su valori singolari, PSF e perturbazioni definite, non dal
contrasto cromatico. Le due inversioni non vanno messe in competizione per
scegliere una cavita a posteriori.

### Cambio del datum: identita e limite

Per k fissato e lo stesso insieme di punti fisici, z'=z-d implica
D=diag(exp(-i*k_i*d)) e A'=D A. Se Y e davvero il fasore riferito a quel
datum, Y'=D Y. La pseudoinversa e la ridge isotropa rispettano
inv(A',Y')=inv(A,Y), con le etichette di coordinate opportunamente traslate.

Per la variante proiettata serve anche P'=D P D^H. Allora P'A'=D P A e
P'Y'=D P Y. Usare invece lo stesso P dopo il cambio, poiche PD non coincide
in generale con DP, sposta fisicamente il piano nullo. Nel test a 64 righe,
la covarianza raw e quella con P trasportato valgono entro 1.2e-15 relativo;
il P non trasportato cambia il risultato dell'89.8% e cancella un bersaglio
che arriva sul nuovo zero. E un controesempio controllato, non una misura
di quell'errore percentuale nei dati di Giza.

Non proponiamo di moltiplicare arbitrariamente la Y reale per D: il packing
range+i*az non e stato dimostrato come fasore acustico con tale riferimento.
Far scorrere i box lungo z con Y e A fissati e un fit di registrazione, non
un cambio di coordinate fisicamente covariante. Se si cambia anche P0 e si
ricalcola la geometria, l'identita sopra e locale alla linearizzazione a k
fissato, non una formula che assorbe qualunque mutamento geometrico.

### Frequenze e dimensioni

Il libro indica 432 Hz (Kobo257.1) e 4.32 Hz e multipli scelti con l'esperienza
(Kobo545.1-545.3). Il paper dice 12500 ma sostituisce 25000 nella lunghezza
d'onda. E ragionevole includere questi quattro valori in una famiglia finita
dichiarata prima dei dati; identificarli tutti con lo stesso f del kernel e
pero una **ipotesi**, non una tabella parametro-immagine fornita dagli autori.
I nove valori storici 6250-25000 possono restare una famiglia secondaria gia
motivata, con identica opportunita di selezione per bersagli e controlli.
La frase "e i suoi multipli" non autorizza una ricerca senza fine.

Kz stampato ha unita 1/m (convenzione rad/m). Il 2*pi aggiuntivo non crea
da solo un errore dimensionale: e adimensionale. Se t nell'esponente e un
tempo in secondi, invece, Kz*t*z non e adimensionale. Occorre sapere se t e
un indice/tempo normalizzato, se Kz e un tasso diverso da quello definito,
oppure se si tratta di un refuso. Usare exp(i*Kz*z) e una nostra convenzione
dichiarata, non la correzione unica dimostrata del testo. Per t=1, il 2*pi
extra equivale a f moltiplicata per 2*pi: 12500 diventa 78539.816 Hz.
Tale famiglia richiede una propria verifica antialias prima di un eventuale
test; non e coperta soltanto chiamando pinv il ramo raw.

Le matrici stampate trasposte e h indicata come riga sono correggibili per
rendere Y_(k x 1)=A_(k x F) h_(F x 1) ben formato. Questo non risolve la
fisica. Scambiare i due assi del packing Y produce i*conj(Y); per una
griglia z simmetrica puo riflettere il modulo lungo z. Il test numerico lo
verifica. Un segno non va scelto cercando l'immagine piu somigliante.

Eq.20, con a/b costanti, e la soluzione libera smorzata se
omega_0^2=omega_n^2-(gamma/2)^2. Non e la soluzione generale forzata della
eq.19 semplicemente trascurandone la non-linearita: servono forzante,
condizioni iniziali e fasi. Il simbolo lambda e inoltre usato per smorzamento
(1/s) e per lunghezza d'onda (m). Queste ambiguita richiedono specificazione,
non dimostrano da sole che nessuna versione funzionante possa esistere.

## 4. Geometria radar, movimento e acustica non sono intercambiabili

La piccola diversita elevazionale di una singola orbita limita una TomoSAR
di altezza nel modello geometrico corrispondente. Non e un teorema contro
ogni inverso acustico. La norma della baseline perpendicolare alla LOS e la
derivata di fase rispetto all'altezza non sono la stessa quantita: la prima
puo comprendere un grande movimento orbitale che non aggiunge sensibilita
fuori dal piano. Il candidato "norma" conserva una lettura favorevole della
fig.8d, ma piu rango numerico non dimostra riflettivita acustica.

L'obiezione geometrica sarebbe inapplicabile se gli autori derivassero e
validassero un'altra sensibilita: per esempio a modi elastici, slant-depth
o fase di onde guidate, con conversione radar-acustica che giustifichi quel
Kz. Per una Green acustica G(r,x,omega), r e la posizione del ricevitore
acustico sulla struttura, non automaticamente il satellite a centinaia di
chilometri. Il fattore radar R puo comparire in una sensibilita composita
(come R/V nel moto apparente), ma va derivata la composizione che lo porta
nel kernel di profondita. Sostituire la lunghezza d'onda sonora in una
formula interferometrica non e da solo tale derivazione.

La conferenza spiega la sostituzione t=spazio/v nell'argomento Fourier
(Spoleto02:18-02:22). Essa e dimensionalmente lecita se t e il tempo di
propagazione pertinente; lo slow-time del satellite non e automaticamente
quel ritardo. Nel semplice esempio u(t)=a*exp(i*omega*(t-d/v)+i*phi_s),
passare da d a d+Delta e da phi_s a phi_s+omega*Delta/v lascia u identico.
Una sorgente con fase ignota introduce dunque un'ambiguita reale in quel
singolo osservabile. Un array o vincoli sulle sorgenti possono ridurla:
non e un no-go per ogni metodo passivo, ma manca il passaggio che lo faccia
qui. Non basta che un asse FFT possa essere etichettato in metri.

Il modello SAR di una scena statica contiene gia fasi geometriche variabili,
risposte angolari, interferenza fra scatterer e una PSF dipendente dalla
sottoapertura. Un cambiamento dell'immagine non identifica automaticamente
moto della roccia. Alta correlazione di ampiezza non certifica le celle
"pure single scattering" richieste dal paragrafo 5.2 (riga601): due o piu
scatterer statici possono dare correlazione uno. La linearita dell'eco SAR
non rende lineare il picco di un correlatore applicato al suo modulo.

Controesempio algebrico limitato: in un modello discreto unitario d=F sigma,
ogni dato complesso d ammette sigma_eq=F^-1 d. Tutte le sottoaperture H_i d
sono riprodotte dalla stessa riflettivita statica libera. Il nostro esempio
12x16 verifica roundtrip e look a precisione macchina. Non prova che Giza
sia statica o che la vibrometria sia impossibile: un supporto noto, scatterer
isolato, risposta angolare vincolata, piu osservazioni indipendenti o
misure esterne restringono tale classe equivalente. Mostra perche la sola
decomposizione deterministica della SLC non risolve l'ambiguita con una
riflettivita statica arbitraria. Questo non e il vecchio null "95%".

Infine Y del nostro tracker contiene differenze master/slave di aperture
finite sovrapposte, non istantanee di spostamento. Solo una linearizzazione
giustificata consentirebbe A_eff=(W_slave-W_master) A_look. Un modello che
ignora questa risposta puo fallire pur in presenza di moto. Il punto
artificiale 1 mm/5 Hz ha gia recuperato 5 Hz con finestre lunghe: smentisce
il nostro precedente no-go fondato unicamente sulla durata della finestra.
Non calibra ancora l'ampiezza fisica o il passaggio alle camere.

## 5. Migliore scenario pro-autori: granito e sorgenti ambientali

La lettura piu difendibile non richiede che le onde radar attraversino 648 m
di roccia: il radar puo leggere una deformazione della superficie prodotta
da onde elastiche. Granito, fratture, acqua e attivita urbana possono
modificare propagazione, sorgenti, risonanze e modi guidati. L'esistenza di
una falda vibrante non fornisce pero spettro, ampiezza, fase, accoppiamento
alla superficie o identificabilita delle otto strutture ipotizzate. Questi
dati non sono verificati nel dossier e qui non vengono stimati.

L'imaging passivo acustico e un principio fisico reale: ad esempio la
ricostruzione di Green tramite correlazioni fra ricevitori deriva da
reciprocita sotto condizioni definite. Non ogni formulazione richiede un
campo diffuso, e non basta quindi invocare genericamente quel requisito
per escluderlo. Nessuno di questi risultati dimostra che range+i*az del
tracker soddisfi quelle condizioni.
[Wapenaar 2004, fonte primaria](https://doi.org/10.1103/PhysRevLett.93.254301).

Uno schema da giustificare sarebbe u(r,omega)=integrale G(r,x,omega) s(x,omega) dx,
seguito dall'operatore di misura radar e dal tracker. Una cavita modifica
G e le condizioni al contorno; nelle approssimazioni di scattering lineare
occorrerebbe esplicitare cosa rappresenta h. Senza sorgenti o statistiche
vincolate e senza tale forward, modificare la struttura e le sorgenti puo
produrre osservazioni compatibili diverse. Un minimo del modulo non
identifica univocamente aria, come riconosce anche la sezione5.19 del paper.

L'ipotesi attiva fotone-fonone e distinta dalla sismica ambientale passiva.
Assorbimento elettromagnetico e conversione termoelastica non sono vietati;
non segue che ogni impulso satellitare generi un eco elastico di profondita
coerente e misurabile, ne che il segnale ritorni mediante la sequenza
evanescente descritta verbalmente. Mancano un bilancio di conversione,
forzante temporale, Green e rumore strumentale verificabili. La media di
pochi microwatt/m2 dei nostri scenari e il confronto col Sole non sono
una dimostrazione universale di impossibilita.

## 6. Un audit di equivalenza e un miglioramento separato

L'audit aggiuntivo piu discriminante, senza nuove griglie di immagini, e una
**fixture numerica end-to-end** degli autori: una sola linea pubblicata,
una sola acquisizione identificata, coordinate, master/slave e pesi,
Y complessa firmata, tempi, Kz con convenzioni, asse z, parametri e h
complessa prima della colorazione. Il nostro programma deve riprodurre
prima quei vettori e poi quel profilo entro una tolleranza dichiarata.
Il file puo essere piccolo; non richiede la pubblicazione dell'intero
software. Senza questa fixture l'esatto stadio divergente resta aperto,
anche se la nostra implementazione passa tutti i suoi test numerici.

Separatamente dalla replica, il miglioramento fisicamente sensato e
calibrare il moto di un punto noto **sulla fase radar coerente**, con il
forward di range e fase del sensore, e verificare ampiezza, frequenza e fase
fuori dal fit contro il moto introdotto o un vibratore misurato. E piu
informativo del guadagno arbitrario del tracking di ampiezza. Non lo abbiamo
eseguito in questo audit, non trasformerebbe da solo il radar in un
tomografo acustico, e non giustifica introdurre camere sintetiche nel campo
reale. Un nuovo inverso elastodinamico richiederebbe dati aggiuntivi, non
semplicemente un altro filtro della SLC.

## 7. Requisiti finiti per il giudizio finale

1. Provenienza e correttezza strumentale: dati complessi integri, assi/tempi
   corretti, estrazione numericamente controllata e sensibilita a crop e
   precisione quantificata. Il solo roundtrip non e validazione fisica.
2. Equivalenza dichiarata: differenze dalla specifica degli autori elencate,
   P non imposta come necessaria, inverse e frequenze congelate prima dei
   nuovi cubi, identica ricerca per i controlli e nessun cambio di firma
   dopo aver visto quale colore cade sulle camere.
3. Controllo positivo fisico: moto noto recuperato anche in ampiezza/fase
   e, per la profondita, un forward o sito di profondita nota che provi
   sensibilita, PSF, falsi positivi e separazione dalle spiegazioni statiche.
   Recuperare una frequenza artificiale da solo soddisfa soltanto una parte.
4. Validazione geometrica: Re/Regina possono calibrare pochi parametri
   globali; seconda data congelata e bersagli non usati nel fit, incluso
   Big Void con geometria/incertezza e copertura indipendenti, devono fornire
   previsione discriminante secondo criteri prefissati. I controlli traslati
   non sono roccia certificata e il loro rango non e automaticamente p-value.
   Patch di4 m rispetto a larghezze delle camere di circa5.23 m mescolano
   interno e bordo: passo2 m o quota0.25 m non sono campioni indipendenti.
5. Arresto: se non si supera la validazione delle strutture note, non si
   estende lo stesso risultato ai 648 m e non si presentano colonne renderizzate
   come scoperte. Se passa uno screening, si distingue quel passaggio da una
   validazione fisica completa e si verifica la sua ripetibilita indipendente.

La migliore obiezione a noi regge: gli errori abs(Y), P, interpretazione
di Nyquist, frequenza/scala, varianti del kernel e dati diversi impediscono
di chiamare i vecchi insuccessi una confutazione del programma originale.
Non segue l'obiezione inversa: parametri mancanti e possibilita fisica
generale non provano che le immagini degli autori misurino camere o pozzi.
L'esito scientifico lecito, finche questi requisiti non sono soddisfatti,
e **non validato per la localizzazione delle cavita**, non "dimostrato
matematicamente impossibile" e non "valido a patto di indovinare i parametri".
Non attribuiamo motivazioni psicologiche agli autori: le fonti mostrano
convinzione e interpretazioni, non permettono di stabilire perche persistano.
