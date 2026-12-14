# Due controlli fisici, e il collegamento che manca

Aggiornamento del 4 settembre 2026. Questa nota corregge le conclusioni troppo
categoriche degli esperimenti precedenti e distingue le simulazioni dai dati
reali. Non abbiamo replicato il software privato di Biondi e Malanga.

## Che cosa abbiamo costruito

Un simulatore radar inserisce una vibrazione nella fase dei ritorni prima
della focalizzazione. Non sposta artificialmente le immagini finali. Nel caso
favorevole di un riflettore isolato che oscilla di 1 mm a 0,3 Hz, con finestre
di 0,25 s, il tracking segue la previsione con errore relativo del 3,14%.
Il controllo fermo restituisce zero. Questo dimostra che il nostro stimatore
puo funzionare nel modello ideale, non che abbia quella sensibilita a Giza.
La frequenza e imposta e nota al confronto: non e una stima cieca.

Le prove prefissate sono 140, delle quali 56 soddisfano i criteri numerici del
benchmark. Finestre lunghe, clutter, ampiezze e frequenze diverse possono
peggiorare il recupero. Alcuni fallimenti dipendono anche dal software:
precisione float32, intervallo limitato del tracker e campo immagine finito.
Non sono una soglia fisica generale del radar. Il confronto misura offset apparenti nell'immagine,
legati alla velocita del bersaglio, non direttamente millimetri di moto o
metri di profondita. Il benchmark non include l'intera catena PFA del prodotto
Capella: il trasferimento alle SLC reali rimane da verificare.

Un secondo programma propaga realmente un'onda in un mezzo acustico 2D con
una cavita. Un inversore separato cerca il massimo senza conoscere le sue
coordinate. Le cavita simulate a 180 e 648 m lasciano un'eco localizzabile;
il controllo senza cavita non produce un massimo comparabile sulla stessa
scala. Non e stata accordata una trasformazione frequenza-profondita sulle
posizioni da trovare.

Il caso profondo ha centro a 648 m e tetto a 624 m. Il massimo ricostruito
passa da 640 a 628 m dimezzando il passo numerico: la localizzazione e di
principio, non un'accuratezza certificata al metro. Allargando il dominio
rimane nello stesso punto. A 12 Hz la risposta laterale e larga 316 m,
contro 64 m a 60 Hz nel modello a passo 4 m: i contorni colorati non sono
automaticamente le pareti della cavita.

## Perche non basta per il satellite

Il modello acustico usa una sorgente attiva conosciuta, 41 ricevitori, tempi
sincronizzati, velocita nota e il segnale del medesimo mezzo senza cavita da
sottrarre. Impone rumore favorevole e non include attenuazione intrinseca,
onde elastiche S, fratture, topografia o acqua. Misura pressione, non moto
della superficie. La velocita assunta e 3000 m/s: non e un modello geologico
di Giza ne una simulazione di granito reale.

Non abbiamo collegato artificialmente la pressione di questo modello ai
millimetri del simulatore radar. Quel collegamento richiede elastodinamica,
ampiezze realistiche, proiezione lungo la vista radar e rumore misurato. Per
la proposta attiva del "fonone che scende e torna" manca inoltre un bilancio
verificabile dell'energia radar assorbita e convertita in onda elastica. La
proposta passiva, invece, richiede caratterizzazione delle sorgenti ambientali
e un inversore appropriato: non e stata simulata da questo test attivo.

La termoacustica esiste, ma una sorgente di riscaldamento impulsiva dichiarata
non equivale a una risposta misurabile da 648 m in roccia. L'esperimento di
[Xu e Wang](https://doi.org/10.1118/1.1493778) specifica energia, sorgente e
rivelazione: non fornisce una conversione universale GHz-kHz o una prova su Giza.

## Correzioni da mantenere

- Gli offset azimutali sono legati alla velocita LOS, `x=-R*v_LOS/V` nel
  modello locale. Fra aperture adiacenti si misura un'ulteriore differenza;
  una FFT di quella serie non e gia una tomografia fisica.
- Un ritaglio ROI prima della FFT non e scorretto in generale: e presente
  anche nel protocollo SPOT validato da [Vattulainen et al.](https://doi.org/10.1109/ACCESS.2026.3652346).
  Occorre calibrare tempi, coordinate e risposta del prodotto specifico.
- Le due scene Capella hanno direzioni di vista opposte e PRF variabile.
  Non devono produrre colori o ampiezze identici per la stessa cavita.
  Il fallimento della nostra calibrazione empirica su un'altra scena non
  dimostra da solo che la cavita non esista.
- Sopra Nyquist un segnale non necessariamente scompare: puo apparire
  aliasato. Il limite uniforme non si applica senza precisazioni a una PRF
  variabile. Neppure la banda Doppler processata e una frequenza acustica.
- Nei metadata il guadagno antenna e presente. Non abbiamo invece un valore
  utilizzabile di potenza trasmessa/energia per impulso per chiudere il
  bilancio termoacustico, ne parametri elastici e sorgenti misurati sul sito.
- I test sul nostro surrogato, compresi rumore e ricerca di parametri, non
  equivalgono all'esecuzione dell'algoritmo privato degli autori. Non provano
  l'assenza di strutture sotto Giza.

## Conclusione operativa

Non era corretto chiudere con "non si puo fare altro". Ora abbiamo due
controlli positivi separati e riproducibili: il radar puo recuperare un moto
nel modello ideale, e un'onda con geometria e tempi noti puo localizzare una
cavita profonda nel modello acustico. Non abbiamo una catena verificata che
ricavi camere o pilastri dalle attuali immagini satellitari.

Il prossimo salto non si ottiene riaccordando colori o frequenze. Occorre
validare il collegamento fisico con dati indipendenti, per esempio misure
sismiche e radar sincronizzate su un bersaglio noto, oltre alla descrizione
riproducibile del procedimento degli autori se si vuole replicare proprio
quello. Nessuna acquisizione reale indipendente e stata aggiunta in questo
aggiornamento.

La migliore obiezione a nostro carico e: "avete provato algoritmi diversi,
non il nostro; le strutture possono influenzare vibrazioni superficiali".
E un'obiezione valida contro una smentita assoluta basata sui nostri fallimenti.
Non basta pero a stabilire che le loro figure misurino profondita e geometrie
reali. Questo resta il passaggio da dimostrare.

Codice e riproduzione: `03_codice/validazione_fisica/README.md`.
Risultati completi: `radar/RAPPORTO.md`, `radar/risultati.json`,
`geofisica/RAPPORTO.md`, `geofisica/metriche.json`.
Metadata ricalcolati: `metadata_ricalcolati.json`.

## Verifiche eseguite

Compilazione Python, controlli radar su bersaglio fermo, velocita costante e
sinusoide nota; controlli acustici sui tempi analitici, passo di griglia e bordi;
verifica degli hash, ricalcolo degli errori per 140 casi radar e dei massimi
di 7 mappe acustiche. I controlli di coerenza sono ripetibili con
`03_codice/validazione_fisica/verify_outputs.py`. Nessuna di queste verifiche
sostituisce una prova fisica su acquisizioni reali con verita indipendente.
