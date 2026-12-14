# PFA Capella: primo frontend reale, 5 settembre 2026

Abbiamo estratto sottoaperture complesse dalle due SLC Capella lunghe, con una
finestra bidimensionale che rispetta la relazione angolo-tempo dei metadati.
Non e' piu' la vecchia divisione FFT azimutale con tempi assegnati a posteriori.
I controlli numerici sono favorevoli al funzionamento di questo primo pezzo.
Non abbiamo ancora misurato vibrazioni reali note ne' trovato camere.

## Cosa e' stato eseguito

Due acquisizioni, 1004 e 0916; 17 look per acquisizione, finestre Hann di
supporto 2 s. Conservate entrambe le convenzioni di segno complesse possibili,
senza sceglierle guardando le camere. Non sono quattro acquisizioni indipendenti.

La ROI iniziale e' nel piazzale a ovest di Cheope, selezionata dal riferimento
geografico approssimato lon=31.1322, lat=29.97918 e dai GCP. Non e' stato assunto
che il sottosuolo di questa zona sia sicuramente pieno o vuoto. Nessuna
geometria di camera e' entrata nel codice o nella scelta delle finestre.

- 1004: strip full-azimut, colonne 7168:7424; output righe 65262:66542,
  colonne 7232:7360.
- 0916: strip full-azimut, colonne 5260:5516; output righe 62154:63434,
  colonne 5324:5452.
- Ogni output `looks.npz` ha shape [17,1280,128], complex64, indici TIFF,
  tempi nominali, momenti dei pesi e guadagno coerente geometrico.
- Confronto indipendente del ritaglio: strip allargata a 512 colonne,
  stesse ROI e tre tempi identici (inizio, centro, fine).

Le cartelle `1004_west_256`, `0916_west_256` e i rispettivi
`*_512_guardcheck` contengono due sottocartelle `sign_plus` / `sign_minus`.
Manifest, checkpoint, array e figure hanno hash espliciti.

## Risultati dei controlli

| Controllo | 1004 | 0916 |
| --- | ---: | ---: |
| Errore relativo FFT/IFFT sulla strip | 2.90e-7 | 3.11e-7 |
| Energia nel supporto angolare, strip 256 | 99.9908-99.9941% | 99.9976-99.9981% |
| Massima differenza complessa 256 vs 512 colonne | 0.02802% | 0.01754% |
| Massima memoria residente, guardcheck 512 | 2.754 GiB | 2.493 GiB |

La differenza 256/512 e' calcolata sugli stessi pixel e stessi tempi,
senza registrazione, senza fit di fase e senza fit di guadagno. Tutta la ROI
rimane nel plateau della finestra Tukey. Questo controllo sostiene che il
ritaglio a 256 colonne e' adeguato per QUESTE ROI e finestre da 2 s; non
certifica automaticamente finestre piu' strette, altri punti o il dato grezzo.

Sul 1004 eseguito anche 128 vs 256 colonne, stessa ROI centrale di 64 colonne:
massima differenza 0.04220%. La verifica con la nuova versione dei checkpoint
ha ripreso correttamente i look gia' salvati in un secondo processo.

Sei test numerici del frontend passano: inversa angolo-tempo per entrambe
le date, spaziature, portante, punto sintetico, somma di partizioni e crop.
Altri due test passano sulla ripresa, compreso il divieto di ricalcolare IFFT
quando il look e' gia' in cache. Il punto sintetico controlla il codice, non
identifica il segno del prodotto Capella e non valida cavita' reali.

I look da 2 s hanno deviazione temporale piatta pesata circa 0.2829 s.
I centri consecutivi distano 1.9293 s nel 1004 e 1.8654 s nel 0916:
non sono una serie alla PRF e non costituiscono una verifica a 5 Hz.
I tre pannelli a colori in `superficie_sottoaperture.png` sono solo immagini
di superficie; l'asse verticale e' azimut TIFF, non profondita'.

## Cosa rimane aperto

Il [produttore descrive espressamente](https://www.capellaspace.com/resources/full-resolution-slc-imagery-revolutionizing-commercial-sar-data)
l'uso delle SLC PFA full-resolution per VideoSAR e CSI. Questi dati lunghi
meritano quindi un tentativo serio, non possono essere liquidati come privi
di informazioni di sottoapertura. Il nostro risultato e' coerente con questa
possibilita', ma i diversi colori non dimostrano movimento: cambiano anche
speckle e risposta angolare della superficie.

Restano da certificare segno complesso, trasferimento completo delle
correzioni di fuoco/terreno e una misura di movimento nota. I metadati radar
non forniscono automaticamente un operatore acustico che localizzi camere.
Il seguito concordato e' un insieme denso di 513 finestre rettangolari sulla
ROI fissata da Re/Regina, non una tomografia o una taratura a 648 m.

Nota di provenienza: dopo i primi quattro dataset e' stato corretto solo il
fingerprint dei checkpoint, escludendo la RAM libera variabile fra invocazioni.
Nessuna operazione numerica e' cambiata. Il vecchio `extract.py` e' conservato
in `provenance/extract_initial.py`, il cui hash coincide con quello riportato
nei loro manifest. Il nuovo `1004_west_128_checkpointcheck` usa la versione
corretta. La CLI rifiuta intenzionalmente cache prodotte da sorgenti diverse:
per una nuova versione usare una nuova cartella, non alterare dataset congelati.

Codice e comandi: `03_codice/cheope_calibrazione/capella_pfa/README.md`.
Audit precedente delle convenzioni: `../CAPELLA_PFA_TEMPI.md`.
