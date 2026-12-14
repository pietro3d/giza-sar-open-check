# Verifica Finale Capella: Esito E Limiti

5 settembre 2026. La prova full-range sulle due date e terminata: non ha
ottenuto un riconoscimento discriminante e ripetibile di Re e Regina.
Il metodo non e validato da questa indagine per vedere camere interne o
pozzi profondi. Non e una prova dell'assenza di cavita, ne una replica
numericamente identica del software privato degli autori.

Grande Galleria e Camera Sotterranea restano quantitativamente inconcludenti
per un limite spaziale della nostra estrazione; il Big Void e stato
considerato soltanto come confronto regionale condizionale. Non trasformiamo
questi limiti in esiti negativi di rilevazione. Il riepilogo machine-readable
e in `SOMMARIO_DATI.json`; i documenti storici rimangono conservati.

## Che Cosa Stiamo Verificando

La domanda non e se si possa disegnare una sezione colorata somigliante a
una camera. E se un'elaborazione definita in anticipo distingua le camere
note da posizioni spostate, e conservi questa capacita su un'altra acquisizione
senza cercare di nuovo i parametri. Solo dopo avrebbe senso studiare una
localizzazione piu profonda; un risultato interno a Cheope non certificherebbe
comunque gli otto pozzi dichiarati sotto Chefren.

Gli autori pubblicano una catena e un operatore, non soltanto immagini:
sottoaperture SAR, coregistrazione, osservabile complesso Y, steering A,
inversione e modulo finale. Non e corretto dire che il paper non spiega
nulla. Restano pero ambiguita operative e soprattutto il legame fisico
fra la Y misurata sulla superficie e le cavita interne. La ricostruzione
per stadio, con riferimenti al paper pubblicato, libro e conferenze, e in
[`AUDIT_FISICO.md`](../audit_finale_fisica/AUDIT_FISICO.md).

Questa prova usa due SLC Capella pubbliche del 2024. Non sono le sei
acquisizioni CSG usate per le immagini interne del paper 2022. Non abbiamo
dimostrato l'equivalenza con il loro programma privato. Le nostre convenzioni
per Y, baseline, pseudoinversa, quote e frequenza sono dichiarate: chiamarle
"replica esatta di Biondi e Malanga" sarebbe scorretto.

In particolare il simbolo dagger non e definito univocamente nel testo
controllato; una pseudoinversa e un filtro adattato/Fourier non sono in
generale equivalenti. L'esponente stampato contiene anche `2*pi*t`, mentre
noi usiamo `exp(i*Kz*z)` con Kz in rad/m. Non abbiamo colmato queste lacune
attribuendo agli autori le nostre scelte. Riferimenti puntuali e controesempio
algebrico: [`NOTA_DAGGER_T_2PI.md`](../audit_finale_fisica/NOTA_DAGGER_T_2PI.md).

## Protocollo E Prima Acquisizione

Il protocollo finale e stato congelato alle 12:18:48 UTC prima delle nuove
intensita inverse, ma il progetto aveva gia visto dati e varianti precedenti:
non e una scoperta integralmente cieca. File `PROTOCOLLO_CONGELATO.json`,
SHA256 `443fbfc118e935b07aebad777b83d3b3e388720f4ec5ebb8bb7fc81c284f5520`.

La prova comprende due date, due convenzioni di segno, 513 sottoaperture
per ramo e 512 coppie consecutive su 2501 patch. Sono finestre fortemente
sovrapposte, non 512 misure temporalmente indipendenti. Gli shift firmati
restano complessi fino all'inversione; il modulo viene preso alla fine.

Il confronto primario e `raw_pinv`. Tre diagnostici espliciti controllano
regolarizzazione e sottrazione della media. Si considerano due geometrie
di baseline e undici frequenze, incluse 4.32, 432, 12500 e 25000 Hz.
Attribuire tutti i valori del libro al medesimo parametro del kernel e
un'ipotesi dichiarata, non una corrispondenza figura-parametro pubblicata.

L'accordatura usa insieme Re e Regina. Il punteggio e il minore dei due
rapporti fra modulo medio circostante e modulo medio interno: maggiore di
uno significa che la zona della camera e piu scura. Anche le 24 posizioni
spostate possono scegliere frequenza, quota e variante con la stessa
liberta. Ogni scelta viene poi bloccata sulla seconda data.

Risultati da `1004/FAMIGLIA.json` e `0916/FAMIGLIA.json`:

| Data e famiglia | Rapporto Re | Rapporto Regina | Controlli piu forti | Screening |
|---|---:|---:|---:|---|
| 4 ottobre, primario senza sottrazione media | 1.5862 | 1.9537 | 11/24 | Non superato |
| 16 settembre, stessi parametri primari | 0.8134 | 0.7176 | 22/24 | Non superato |
| 4 ottobre, tutti i casi dichiarati | 2.2631 | 3.4808 | 23/24 | Non superato |
| 16 settembre, stesso diagnostico selezionato | 2.2653 | 3.8859 | 20/24 | Non superato |

Quindi una variante rende davvero piu scure le zone delle camere, ma non
le distingue dalle posizioni spostate. Nella variante diagnostica scelta,
la Regina interseca inoltre il piano nullo introdotto dalla sottrazione
della media: il buio su quel piano non e una misura di aria.

Questi controlli si sovrappongono e non sono certificati privi di cavita.
Il conteggio non e un p-value, ne la prova che ogni macchia sia un artefatto.
La quota di pavimento risultante dal fit e condizionale, non un rilievo
geodetico. Anche lo screening superato, da solo, non sarebbe validazione.

Sulla seconda data il contrasto primario cambia persino verso: entrambe le
zone sono piu luminose, non piu scure, del loro riferimento circostante.
Il diagnostico conserva un deficit, ma non discrimina le posizioni note
dai controlli; mantiene anche il limite del piano nullo sulla Regina.
Non abbiamo dunque ottenuto il riconoscimento ripetibile richiesto.

Tutti i quattro rami full-range sono completi. Ciascuno ha superato i sei
confronti complessi con l'inversa diretta: massimo errore L2 relativo
2.83e-7, sotto la soglia prefissata 2e-6. Il confronto completo con gli
shift della vecchia striscia, su tutte le coppie e patch, misura differenze
RMS relative circa 11.2-17.0%. Cambiano insieme ritaglio e taper: questa
e sensibilita dell'elaborazione, non errore fisico certificato del moto.
Fonte: `CONFRONTO_TRACKING.json` e `../capella_fullrange_dense/COMPLETAMENTO.json`.

Il confronto delle altre cavita usa le geometrie e incertezze congelate in
`SPEC_HOLDOUT.md`. Il primo runner e stato fermato da un controllo corretto
di integrita: la cache confrontava erroneamente anche i tempi tra segni
radar diversi. La correzione operativa separa la cache per scena e segno,
preservando i controlli all'interno del ramo e la versione congelata.
Il rapporto holdout corretto e in `holdout_layout_fix/HOLDOUT.json`, con
errata congelata e sidecar di provenienza. Le verifiche indipendenti sono
terminate; nessun criterio o risultato sulle camere e stato cambiato.

## Altre Cavita E Figure

Per la Grande Galleria e stato interrogato soltanto un nucleo centrale,
per la Sotterranea soltanto la porzione orientale superiore. Il supporto
del tracking e circa 4 m nelle coordinate radar: il passo grafico di 0.25 m
non lo trasforma in una risoluzione acustica o nel disegno delle pareti.

| Bersaglio | Copertura interno/circostante 1004 | Copertura interno/circostante 0916 | Esito quantitativo |
|---|---:|---:|---|
| Grande Galleria | 100% / 92.1875% | 100% / 96.6146% | Inconcludente per copertura |
| Sotterranea | 0% / 0% | 100% / 79.1667% | Inconcludente per copertura |

Le coperture sono uguali per le due famiglie selezionate. Il criterio
congelato richiede almeno 99% per il riferimento circostante: tutti questi
rapporti sono `null`, non zero. I punti esclusi escono dagli assi spaziali
del cubo, non dall'intervallo di quota. Sarebbe possibile una nuova
estensione basata soltanto sulla geometria, senza cambiare i parametri;
non e stata eseguita. Non e necessaria per constatare il mancato superamento
del criterio primario sulle camere coperte, e non potrebbe retroattivamente
salvarlo. Le shell e i controlli non sono certificati interamente pieni.

Per il Big Void, i quattro riferimenti della figura muografica non sono
quattro camere e non definiscono un volume d'aria preciso. Centri e barre
verticali hanno copertura completa; la quarta barra N e coperta al 96.43%
e 97.86% nelle due date. Le sezioni usano una media su venti posizioni E
prefissate, non la posizione E piu favorevole. Non assegniamo un punteggio
di rilevazione o una conferma SAR del Big Void e non smentiamo la muografia.
Raccordo grafico e quota restano condizionali, non misure topografiche.
Dettagli: [`ESITO_VERIFICA_HOLDOUT.md`](ESITO_VERIFICA_HOLDOUT.md).

Sei figure effettivamente calcolate, ciascuna con le due date affiancate:
[`cartella figure`](figure/), con NPZ dei valori e manifest. Le linee
bianche sono riferimenti noti sovrapposti, non rilevamenti. Blu significa
modulo basso, non automaticamente aria; grigio indica copertura mancante.
La scala resta quella fissata dalla prima data. Il rosso saturo in alcune
sezioni della seconda non viene nascosto rinormalizzando ogni immagine.
Root ha ispezionato tutte e sei le figure.

## Cosa Funziona E Cosa Non Abbiamo Dimostrato

Il controllo sintetico separato con un punto isolato e riferimento coerente
noto recupera due oscillazioni fuori griglia a due livelli di rumore:
errore massimo di ampiezza 0.94%, errore di frequenza 0.000241 Hz. Due
casi fermi non superano la soglia prefissata. Root ha ripetuto tre test,
17 controlli di hash e 8886 regressioni QR indipendenti. Risultati e limiti:
[`controllo coerente`](../capella_fase_controllo/RAPPORTO.md).

Questo risultato e positivo per l'estimatore nel suo modello, non e una
misura sulla roccia di Giza. Il riferimento e la risposta del punto sono
noti; non lo sono per una patch composta da molti scatterer. Il test non
dimostra che abbiamo superato il software degli autori. Non converte
una vibrazione superficiale in una camera a una profondita misurata.

Il passaggio fisico mancante non si risolve supponendo tutto granito, acqua
che vibra o traffico urbano. Queste ipotesi possono definire materiale e
possibili sorgenti; non specificano campo d'onda, fasi, accoppiamento,
attenuazione e funzione di propagazione che colleghino ciascuna cavita alla
Y radar. Un'inversa puo funzionare sui segnali generati dalla sua stessa
matrice senza essere il modello della piramide reale.

## Correzioni Ai Nostri Argomenti Precedenti

Prendere il modulo finale non significa invertire il modulo iniziale di Y.
I vecchi null test e la correlazione sintetica intorno al 95% riguardavano
la nostra vecchia catena, non una replica dimostrata del loro software.
Non autorizzano a dire che tutte le loro colonne siano sicuramente la
superficie spalmata in verticale.

La formula `(v/f)*R/B` citata nel confronto riguarda una risoluzione nel
modello, non la profondita massima o direttamente i 648 m. Con v=6000 m/s,
R=650000 m e B=84000 m restituisce 10747.35 m a 4.32 Hz, 107.47 m a 432 Hz
e 3.7143 m a 12500 Hz. Non sono profondita di strutture rilevate. Il paper
ha incongruenze numeriche fra testo e sostituzioni, ma queste non dimostrano
da sole l'impossibilita della profondita dichiarata.

Anche il vecchio argomento universale di Nyquist era troppo forte: una
frequenza del kernel non e necessariamente un tono temporale misurato
dalle nostre coppie di sottoaperture. Analogamente il rumore sismico di
Peterson non e una misura a Giza, e uno shift apparente del tracker non
e automaticamente lo spostamento della roccia. I dieci conti del dossier
sono riesaminati in [`CHECKLIST_CALCOLI.md`](../audit_finale_fisica/CHECKLIST_CALCOLI.md)
e ricalcolati in `../audit_finale_fisica/RICALCOLI.json`.

## La Migliore Obiezione A Nostro Carico

Un ingegnere dalla parte degli autori puo obiettare: state usando altre
acquisizioni, non avete selezionato e certificato le nostre celle a singolo
scatterer e avete scelto voi alcune convenzioni dell'inversa e della
georeferenziazione. Il fallimento di questa implementazione non e il
fallimento dimostrato del nostro software.

Questa obiezione regge come limite della nostra prova. Non e pero una
validazione positiva delle immagini degli autori: servirebbe un esempio
tracciabile da ingresso SAR a risultato numerico, con parametri e controlli
su bersagli non usati per accordare il metodo. Una figura a colori non
contiene in generale abbastanza informazione per ricostruire la Y complessa
e l'operatore, persi attraverso modulo, quantizzazione e normalizzazioni.

Non abbiamo evidenze sulle motivazioni personali degli autori e non ne
deduciamo intenzioni dalle ambiguita tecniche o dal mancato riconoscimento.

## Verifiche E Chiusura

L'audit principale ha controllato 880 impronte di file, 100 shift ricalcolati,
128 controlli d'inversa su tre posizioni ciascuno, 800 selezioni e 192
contrasti con interpolazione indipendente. Nessun errore implementativo
e emerso in questi controlli. Le 64 verifiche ridge con sistema duale
indipendente hanno errore relativo massimo 2.80e-8.

Le 64 pseudoinverse confrontate con una seconda SVD hanno conservato lo
stesso rango, ma nessuna supera il criterio prudenziale che certificherebbe
la precisione in presenza del condizionamento e del cutoff. La differenza
massima fra inverse e 0.124%; non e una garanzia generale di tale precisione
ne una prova che tutte le inverse siano sbagliate. Rcond=1e-12 non significa
accuratezza fisica o numerica 1e-12. Fonte: `VERIFICA_FINALE.json`.

L'audit holdout indipendente ha ricalcolato 100 record da 26 cubi, 430844
valori e 4800 query geometriche scalari. L'audit delle figure ha controllato
162 hash, sei percentili completi, 972 punti prefissati e 7128 campioni E;
errore massimo normalizzato 2.90e-9. La rasterizzazione dei PNG non e stata
ricalcolata pixel per pixel: sono stati verificati integrita, dati e scala,
oltre all'ispezione visiva. Questi audit verificano aritmetica e provenienza,
non la propagazione nella roccia o l'interpretazione come cavita.

La replica precedente e stata letta soltanto dopo i prodotti nuovi.
Condividiamo la richiesta di ripetibilita, ma non i suoi limiti condizionali
trasformati in impossibilita universali. Differenze, ricalcoli e misure
storiche non ricertificate sono in
[`CONFRONTO_REPLICA_PRECEDENTE.md`](CONFRONTO_REPLICA_PRECEDENTE.md).

La conclusione operativa e quindi netta ma circoscritta: non abbiamo un
metodo validato per vedere sotto la piramide a quelle profondita. Accettare
possibili errori nostri non rende valide le immagini degli autori;
analogamente, il nostro insuccesso non prova che abbiamo replicato alla
lettera e confutato il loro software. Sapere tutti i parametri permetterebbe
una riproduzione numerica piu stringente, non sostituirebbe la validazione
fisica e fuori accordatura.

La ricerca finita dichiarata si chiude qui con esito non validato, non con
la pretesa di avere esaurito ogni algoritmo concepibile. Restano lavoro
potenziale l'estensione spaziale GG/SC, un esempio numerico tracciabile
degli autori e una misura fisica indipendente. Nessun test qui certifica
o esclude gli otto pozzi a 648 m sotto Chefren. La compattazione del disco
e rinviata su richiesta dell'utente, senza spegnere WSL.
