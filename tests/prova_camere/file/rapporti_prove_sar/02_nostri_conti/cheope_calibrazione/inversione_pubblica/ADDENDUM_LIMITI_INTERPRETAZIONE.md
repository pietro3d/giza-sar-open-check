# Limiti dell'obiezione geometrica e del test in preparazione

2026-09-05. Riesame critico prima della prova con 513 look. Nessuna modifica
al codice, alla configurazione o ai risultati congelati.

## L'obiezione piu forte a nostro sfavore

Un ingegnere dalla parte degli autori potrebbe dire: "Non stiamo misurando la
fase radar di un riflettore interno con TomoSAR convenzionale. Ricostruiamo un
campo acustico dalla superficie; il suo numero d'onda non e la derivata della
distanza satellite-bersaglio rispetto alla quota PFA. Avete verificato un altro
operatore". Questa obiezione regge contro un NO-GO universale fondato soltanto
sui nostri baseline elevazionali. Non dimostra, da sola, che il loro A descriva
correttamente le misure o che il ramo grafico localizzi cavita.

Il confronto circa 149 m contro 115 km, e il corrispondente rango, riguarda la
specifica geometria e convenzione calcolate. La nostra derivata e controllata
per fase geometrica e quota a indici PFA fissi. Sostituire la lunghezza d'onda
radar con v/f NON trasforma quella verifica in una derivazione acustica.

## Quando la nostra obiezione sarebbe inapplicabile

Un'inversione acustica potrebbe usare una funzione di Green del mezzo, sorgenti
note o ricostruite, campioni spaziali del campo superficiale e la loro fase
temporale. In tal caso l'apertura rilevante puo essere quella dei punti di
misura sulla superficie, non il baseline fuori dal piano slant del satellite.
Il satellite puo fungere da sensore remoto del campo senza essere un ricevitore
acustico nello spazio. Occorre pero derivare il legame fra quei campioni e Y.

In un modello omogeneo a onde piane, per esempio,
`kz_ac^2=(omega/v)^2-kx^2-ky^2`; la dipendenza da profondita puo essere
`exp(i*kz_ac*z)`, oppure includere un doppio percorso in una riflessione.
Sono ipotesi diverse da `kz=(4*pi/lambda)*DeltaLOS dot q`. Anche una ricostruzione
in ritardo/slant-depth, con sorgente temporizzata o una funzione di risposta
ricavata, non sarebbe esclusa dal piccolo baseline elevazionale.

Per applicare queste alternative servono frequenze/tempi di propagazione,
posizioni, condizioni al contorno, proiezione radar e una risposta del tracker
coerenti con l'operatore. Una mappa dimostrata fra sotto-banda Doppler e numero
d'onda acustico potrebbe rendere B orbitale un parametro di campionamento,
anziche un baseline tomografico convenzionale: il nostro confronto non la
confuterebbe. Quel collegamento non e stato ricavato dalle fonti riesaminate.
Cambiare solamente il nome dell'asse da quota a profondita slant non basta;
anche geocodifica e fase prevista devono cambiare in modo coerente.

## Una correzione necessaria al linguaggio sulle dimensioni

Le equazioni 20-24 forniscono A e la pseudoinversa. Correggere orientamento delle
matrici e dimensioni di h e una convenzione di notazione, non una confutazione.
Con B e R in metri e lambda in metri, il Kz stampato e in rad/m: moltiplicarlo
anche per t in secondi nell'esponente richiede una definizione ulteriore.
Se t fosse un indice adimensionale o un tempo normalizzato, tale normalizzazione
andrebbe specificata e potrebbe cambiare il nostro operatore.

**Il fattore 2*pi aggiuntivo, invece, non e un errore dimensionale:** e
adimensionale. La nostra eliminazione adotta la convenzione standard
`exp(i*Kz*z)`, ma non identifica necessariamente quella originale. Mantenerlo
equivale, nella nostra parametrizzazione, a moltiplicare f effettiva per 2*pi:
12500 Hz diventano 78539.816 Hz. Questo valore esce dalla ricerca 6250-25000 Hz e
cambia anche il requisito di campionamento Kz. Non cambiamo il protocollo
congelato; un risultato negativo dovra limitarsi alla convenzione testata.

## Segno e costruzione del fasore

`Y=range_shift+i*azimuth_shift` e una scelta nostra. L'eq20 descrive un'ellisse
armonica, ma non specifica interamente come ottenere le quadrature, la fase
di riferimento e gli eventuali filtri dal correlatore. Metri di spostamento
apparente dell'immagine non sono automaticamente due componenti omogenee dello
spostamento fisico: quella azimutale puo dipendere dalla velocita LOS.

Lo scambio degli assi produce `Y'=i*conj(Y)`. Per il nostro A, su un supporto
di quota simmetrico e con la stessa ridge, questo riflette la soluzione in z
oltre a una fase globale: verificato numericamente con errore massimo 1.2e-13.
Su un supporto asimmetrico intervengono anche i bordi. Dunque un mancato picco
alla quota attesa puo dipendere da una convenzione non corrispondente a quella
originale. Assi, segni e fasore vanno fissati con geometria e controlli radar,
non provati ripetutamente sul target escluso.

## Che cosa cambia con 513 look

512 coppie possono eliminare gli alias del modello grafico che comparivano
con 32 coppie: questi ultimi non erano un limite universale del metodo. Per
finestre ideali larghe meta apertura, equispaziate sull'altra meta, l'overlap
adiacente e 99.8046875%. Non significa 512 misure indipendenti, ma nemmeno che
le nuove finestre siano del tutto prive d'informazione: cambia il contributo
degli estremi e la covarianza va trattata correttamente.

La verifica anti-alias gia fatta vale per i Kz e la convenzione congelati, non
per qualsiasi interpretazione del 2*pi o di t. Inoltre Aeff=(Wslave-Wmaster)A
e corretto per medie lineari, non automaticamente per la correlazione di
ampiezza. Il trasferimento reale del tracker con le lunghe aperture resta un
controllo necessario. Il parametro f nell'inversore non va identificato senza
dimostrazione con una frequenza temporale osservata: la sola cadenza dei look
non risolve questa ambiguita, ne dimostra che una portante arbitraria sia misurata.

## Conclusione operativa

Procedere con il test prefissato e informativo. Se fallisce, avremo messo in
difficolta questa implementazione pubblicamente specificata e le sue ipotesi,
non ogni possibile inverso acustico o il software privato non consegnato.
Se ritrova camere escluse, controlli e acquisizioni indipendenti dovranno
distinguere informazione interna da adattamento o impronta della superficie.
In nessuno dei due casi una buona calibrazione di due camere autorizza da sola
l'estrapolazione agli otto pozzi da 648 m.

Fonti riesaminate: `01_loro/paper_2022_pagina_MDPI.txt`, eq20-24 e testo della
risoluzione, righe 422-520; Figura 8 pubblicata gia acquisita e sotto hash;
`01_loro/conferenza_biondi_intervento_separato.txt`, segmenti 00:29-00:43;
Spoleto, tabella temporale 02:20-02:25. Le interpretazioni alternative qui sopra
sono condizioni tecniche formulate da noi, non parametri recuperati dagli autori.
