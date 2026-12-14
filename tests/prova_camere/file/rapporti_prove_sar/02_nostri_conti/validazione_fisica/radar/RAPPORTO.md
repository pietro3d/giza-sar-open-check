# Controllo fisico del front-end radar

Questo e un esperimento numerico controllato, senza piramidi e senza camere. La
perturbazione entra nella fase dei ritorni prima della focalizzazione. Non sono
state traslate immagini per ottenere lo spostamento che il tracker deve trovare.

Il test favorevole (un riflettore isolato, 1 mm a 0.3 Hz, sottoaperture da 0.25 s)
produce correlazione 1.000000,
guadagno 0.968643 ed errore relativo
3.1358% rispetto alla previsione.
La lettura della fase con geometria perfettamente nota recupera
1.000000000 mm. Questo risultato valuta
la misura di moto superficiale in un caso ideale; non contiene informazione sulla
profondita o sulla causa del moto.

## Provenienza dei numeri

I parametri provengono da `meta_1004.json`, con SHA-256
`a878a0c1a23f6a4148d6fe64c365c8e470487c53b24bfe6023685876568f3598`. Portante 9.600 GHz;
lambda 0.031228381 m; range 754207.874 m;
velocita 7263.627439 m/s; R/V 103.833502 s.
La durata del prodotto e 32.868618 s. La PRF reale varia da
10121.457490 a 10235.274851 Hz. Il modello assume
uniformemente la mediana 10201.860819 Hz. Non e la PRF delle CSG.

## Modello e formula verificata

Per un riflettore alla coordinata azimutale x, dopo compressione in range:

`R(t,x) = R0 + (V*t - x)^2/(2*R0) + d(t)`

`s(t,x) = a * exp(-i*4*pi*(R(t,x)-R0)/lambda)`

Il chirp quadratico del centro scena viene compensato con la geometria nota.
Una trasformata chirp-Z focalizza i campioni, su coordinate metriche derivate da
`nu = 2*V*x/(lambda*R0)`. Per moto LOS localmente lineare il picco cade a
`x_app = x - (R0/V)*v_LOS`. Il tracker gia usato dal dossier restituisce lo
shift che allinea slave a master: si confronta con `x_master - x_slave`.
Sono provate sia coppie adiacenti sia una sottoapertura centrale fissa, come
nel protocollo SPOT descritto da Vattulainen et al. (IEEE Access, 2026, Eq. 2,
https://strathprints.strath.ac.uk/95237/7/Vattulainen-etal-IEEE-Access-2026-Assessment-of-spaceborne-SAR-micro-motion-measurement.pdf).
Il riferimento fisso stima una differenza di velocita rispetto al riferimento;
le coppie adiacenti aggiungono una differenza temporale. In frequenza essa vale
`1-exp(i*omega*Delta_t)` a segno/convenzione vicino: modulo
`2*abs(sin(omega*Delta_t/2))`. Per risalire a d(t) bisogna tenere conto della
derivata LOS, del filtro di finestra e del riferimento. Una FFT degli shift
adiacenti non e gia una serie di spostamenti ne una coordinata di profondita.

Con una vibrazione che cambia durante la finestra il picco non e obbligatoriamente
la velocita media. A piccola modulazione di fase, la pendenza che massimizza il
picco e la regressione pesata di d(t) su t. Per finestra rettangolare il suo
fattore di risposta e `3*(sin(z)-z*cos(z))/z^3`, con `z=pi*f*T`.
La media uniforme della velocita ha invece fattore `sin(z)/z`. I due coincidono
per f*T piccolo, non in generale. Il rapporto contiene entrambe le previsioni,
calcolate numericamente sui campioni effettivi. Neppure la regressione e una
formula esatta per il pixel tracking di una PSF deformata o con clutter.

## Risultati e limiti

Il punto fermo produce shift massimo
0 m.
Confrontando il caso favorevole anche senza decimazione, il guadagno e
0.968218; con
decimazione e 0.968473
sugli stessi nove centri. Il risultato positivo non e creato dal ricampionamento.

Le 140 combinazioni erano fissate in config prima di eseguirle. 56 su 140
superano il criterio numerico dichiarato (errore relativo <=20%, correlazione
>=0.95, nessuna saturazione). E un criterio di recupero del segnale sintetico,
non un test statistico di camere o una soglia strumentale certificata.
Nella prova 1 mm/0.3 Hz con finestra da 16 s il guadagno rispetto alla pendenza
locale e 0.1820, l'errore relativo
81.85%: finestre lunghe filtrano e
deformano il movimento e la stima non mantiene automaticamente l'ampiezza.
Parte dei fallimenti alle grandi ampiezze viene dal limite configurato di
ricerca del tracker: +/-16 pixel, cioe
+/-0.674181 m.
Il campo visualizzato e circa +/-43.148 m.
Questi sono limiti della configurazione di calcolo, non limiti fisici del radar.

Esiste anche un limite numerico concreto. Per 1 micrometro a 0.1 Hz, finestra
0.25 s, il tracker originale in precisione singola ha errore relativo
100.71%. Promuovendo a float64 le
patch prima di correlazione e interpolazione, sugli stessi segnali l'errore
scende a 3.24%, con
guadagno 0.967603. La diagnosi
usa temporaneamente un wrapper di sola conversione di tipo, salvato nel codice;
non cambia il tracker del dossier e non sceglie filtri o frequenze diversi.
Questo fallimento a bassa ampiezza era quindi numerico, non una prova di
insensibilita fisica del radar. Non ricaviamo una soglia sul terreno da questo
caso ideale privo di disturbi.

I centri richiesti delle 33 sottoaperture sono separati da 0.25 s; vengono
arrotondati alla griglia temporale dopo la decimazione, con tempi effettivi
salvati nel JSON. Il campionamento nominale della serie di shift e 4 Hz,
con limite Nyquist uniforme di 2 Hz. Lo sweep sopra 2 Hz illustra una risposta
possibile, non una frequenza ricostruita senza ambiguita. Conoscere a priori f
nel confronto non risolve l'aliasing. Per PRF uniforme, una sinusoide a 12500 Hz
e campionata come una sinusoide a 2298.139181 Hz;
non scompare. La PRF variabile reale richiederebbe i tempi di impulso esatti.

Per ridurre il costo il segnale compensato viene filtrato antialias e decimato
di 64, a
159.404075 Hz. Questa e una scelta
numerica del benchmark, non il campionamento del satellite. Le righe di immagine
sono coordinate spaziali, non campioni di tempo lento. La risoluzione spaziale
di una sottoapertura deriva dalla sua durata: circa lambda*R/(2*V*T). La griglia
fine della figura e campionamento/interpolazione, non ulteriore risoluzione.

Il rumore viene aggiunto alla storia complessa prima della focalizzazione. Il
clutter e una somma coerente di 20 riflettori immobili nella stessa cella di
range. I dB sono definiti nel JSON; non sono il SNR del satellite su Giza.
Le cinque realizzazioni per livello illustrano variabilita, senza stimare una
probabilita generale di rilevamento. In presenza di clutter la fase appartiene
alla somma dei ritorni, non automaticamente al riflettore che si vorrebbe seguire.

Nel seguente riepilogo il bersaglio vibra di 1 mm a 0.3 Hz con aperture da 0.25 s.
Ogni riga riporta cinque realizzazioni: errore relativo mediano [minimo,massimo]
e guadagno mediano sulla previsione del moto apparente.

| Disturbo | Target/disturbo (dB) | Errore relativo | Guadagno |
| --- | ---: | ---: | ---: |
| Rumore | 20 | 0.125 [0.101, 0.145] | 0.960 |
| Rumore | 0 | 1.196 [0.933, 1.419] | 0.888 |
| Rumore | -10 | 3.803 [2.978, 4.322] | 0.733 |
| Clutter | 20 | 3.325 [2.471, 4.813] | 1.071 |
| Clutter | 0 | 9.522 [9.303, 10.117] | 0.992 |
| Clutter | -10 | 10.191 [9.874, 10.391] | 0.225 |

Il confronto riguarda l'ampiezza azimutale tracciata. La stima dalla fase grezza
nel JSON e separata e usa la frequenza nota: puo soffrire salti di unwrap con
rumore elevato e non deve essere letta come una stima cieca robusta.

Questo modello e favorevole: traiettoria e fase di riferimento esatte, nessun
errore atmosferico, nessuna migrazione di range, nessun terreno esteso, nessuna
decorrelazione temporale della riflettivita. La PSF in range e quella ideale di
una banda rettangolare; il test riguarda il moto azimutale apparente indotto
dal moto LOS. Le vibrazioni simulate non sono stime delle vibrazioni di Giza.

## Che cosa cambia rispetto ai vecchi test

I test 10/11/13/24 assegnavano direttamente un tempo allo spettro azimutale della
SLC o di una ROI, e imponevano la fase li. Nel presente test le unita di tempo,
fase, frequenza spaziale e metri discendono dallo stesso forward model.
Una FFT della SLC PFA Spotlight non e, da sola, la storia degli impulsi originali.
Usare una ROI e sottoaperture spettrali non e sempre scorretto: compare anche
in metodi pubblicati. Occorre pero dimostrarne e calibrare la corrispondenza
con i tempi e le coordinate nel prodotto specifico; non assegnarla a piacere.
Per trasferire questo controllo ai dati reali occorre ricostruire la mappa tra
spettro spaziale, geometria PFA e tempi, compresi ricampionamenti, pesi e autofocus.
Questo benchmark non verifica quella mappa e non convalida le precedenti
calibrazioni di profondita. Dimostra soltanto cio che il front-end ideale misura,
e rende espliciti i casi in cui la nostra stima di ampiezza fallisce.

## Riproduzione

`~/sar/venv/bin/python benchmark.py`

I parametri e gli output completi sono in `config.json` e `risultati.json`;
`hashes.json` registra codice, metadati, figure e risultati. Le verifiche mirate
si eseguono con `python tests.py`. Non serve la SLC da diversi gigabyte.
