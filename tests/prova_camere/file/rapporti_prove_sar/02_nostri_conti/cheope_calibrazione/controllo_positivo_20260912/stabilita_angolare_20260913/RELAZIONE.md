# L'orientamento della firma artificiale regge alle somme provate

13 settembre 2026. Calcolo e audit conclusi. Solo simulazioni, nessuna
nuova immagine SAR e nessuna camera reale rilevata.

**Il risultato favorevole dei due rami raw non scompare cambiando
l'ordine delle somme o aumentandone la precisione: la firma artificiale
della Galleria resta a 155 gradi su entrambe le griglie.** Il margine
rispetto alla variazione numerica osservata e superato in tutti e quattro
i casi raw. Questo riduce un dubbio concreto sul nostro calcolo, non
dimostra che una cavita produca quella firma nel satellite.

## Prova eseguita

Sono stati confrontati i 12 risultati sintetici archiviati con 36 nuove
ricostruzioni: somme complex128 ordinarie, ordine di contrazione inverso,
somme esplicite clongdouble. La precisione estesa e effettivamente maggiore
su questa macchina: 64 bit significativi contro 53, non precisione quadrupla.
Esponenziale, sorgente e coefficienti dell'inversa partono dagli stessi
valori: nessuna nuova SVD, frequenza, quota, variante o geometria.

Si conserva anche il percorso di memorizzazione complex64, seguito da
modulo e interpolazione. La precisione maggiore non e una sostituzione
dell'inversa e non viene assunta come verita esatta. Le differenze si
misurano sulle stesse 39,960 occorrenze finali, non su pochi pixel scelti.

[Protocollo sigillato](PROTOCOLLO.md), impronta SHA-256:

```text
39475e55bc4acba4ccc604a573064ad9443343364faf0e59d7a19bdb140a1fd8
```

Sigillo locale alle 10:11:32 UTC, avvio dei calcoli alle 10:12:22 UTC,
completamento alle 10:12:40 UTC. Le impronte e gli eventi sono conservati;
non sono una marcatura temporale certificata da un soggetto esterno.

## Risultati GG sulle due date

L'asse Petrie atteso e 153.722249 gradi, modulo 180, nel piano verticale
gia fissato. Tutti i massimi devono restare entro 5 gradi, senza scegliere
fra pareggi. Ogni numero nella tabella resta identico nei quattro calcoli,
archivio incluso.

| Ramo | Massimo 1004 | Massimo 0916 | Allineamento su tutti gli ordini e due date |
| --- | ---: | ---: | --- |
| Primario raw 10511.205 Hz | 155 | 155 | Ottenuto |
| Demean 6250 Hz | 165 | 160 | Non ottenuto |
| Raw 6250 Hz | 155 | 155 | Ottenuto |

Nei raw l'errore angolare rimane 1.277751 gradi. Nel demean il risultato
e stabile, ma fuori dal margine: la stabilita da sola non significa
riconoscimento corretto.

Il criterio della palla empirica confronta la separazione fra candidati
angolari ammessi e non ammessi con tutte le differenze numeriche finali
misurate. Nei raw il raggio relativo al residuo della firma vale:

| Ramo/data | Raggio osservato / norma residua estesa | Margine angolare della palla empirica |
| --- | ---: | --- |
| Primario 1004 | 8.71832e-5 | Superato |
| Primario 0916 | 6.40116e-5 | Superato |
| Raw6250 1004 | 7.41084e-5 | Superato |
| Raw6250 0916 | 4.05156e-4 | Superato |

Il calcolo mantiene anche la tolleranza sui pareggi e il requisito di
non degenerazione. Questo e un margine condizionale rispetto alla palla
osservata, non un limite universale dell'errore o un intervallo statistico.
Non comprende errori nei coefficienti iniziali, nel modello o nei dati reali.

## Il controllo uniforme non va nascosto

Nei costanti raw i massimi cambiano con il modo di sommare. Nel primario
1004 sono 170 gradi nell'archivio e nel ricalcolo ordinario, 125 con
l'ordine inverso e 150 con le somme estese. **Quest'ultimo entra nel
margine della Galleria, ma e un allineamento isolato e non stabile.**
Sulla seconda data non si ripete; il margine della palla empirica fallisce.

Quel caso ha norma residua relativa 2.94368e-6 e valore della curva
0.000781942: non e una camera vista e non ha l'entita della firma GG.
Anche gli altri massimi dei costanti raw sono sensibili alle somme;
nessun costante supera il margine della palla empirica su entrambe le date.
Il demean mantiene invece 175 gradi per il costante, sempre fuori da Petrie.

La precedente relazione riportava correttamente nessun allineamento del
costante nei suoi sei risultati archiviati. Questa prova aggiunge nuove
somme e il nuovo caso isolato viene pubblicato, senza riscrivere il passato.
Dimostra un limite del solo massimo angolare, non un tasso di falsi
allarmi fisici e non la causa di ogni figura degli autori.

## Verifiche e limiti

Prima del sigillo sono passati 45 test del codice. Il ricalcolo
indipendente ha completato 1,563 controlli senza discrepanze alle
tolleranze dichiarate: 36 interpolazioni complete, 48 fit con QR,
12 margini e 96 vertici ricalcolati con contrazioni estese separate.
Scarto massimo delle curve 1.63517e-11; errore relativo massimo dei
96 vertici complessi 9.0422e-10, contro il limite fissato di 2e-6.

Un controllo matematico aggiuntivo dell'audit verifica che, nei quattro
casi GG con margine positivo, la limitazione della curva a 1 usata dal
fitter non intervenga in tutta la palla dichiarata. Questo evita di
attribuire al confronto algebrico un comportamento diverso dal codice;
non cambia il punteggio congelato o il criterio geometrico.

L'audit riusa i generatori geometrici e dei campi gia congelati e non
ricalcola indipendentemente per intero tutti i prodotti BLAS. Questi
limiti sono dichiarati nel [report completo](AUDIT_INDIPENDENTE.json),
insieme agli scarti, alle impronte e ai controlli eseguiti.

I controlli originari dei prodotti a 2e-6 rimangono invariati e non
risultano improvvisamente superati. La nuova prova risponde a una domanda
piu circoscritta: se le variazioni osservate cambino l'angolo GG. Per i
due raw, nei casi provati, la risposta e no. Non e una garanzia sulla
precisione di tutte le ampiezze o di ogni possibile ordine di calcolo.

Rimane inoltre il limite principale: generazione con lo stesso dizionario
dell'inversa, firma infinita lungo l'asse, fase iniziale fissata e niente
rumore. Non si e simulata la propagazione nella piramide ne la formazione
fisica del dato SAR a partire da una cavita. Questi successi non sono
una probabilita di riuscire a vedere dentro la pietra.

**Non abbiamo validato il software di Biondi-Malanga o i pozzi a 648 m.**
Abbiamo consolidato un controllo nostro su una firma artificiale. Prima
di assegnare significato a un nuovo allineamento sui dati reali serve
un criterio di rilevamento distinto dalla sola direzione, dichiarato
prima del risultato. Non lo ricaviamo a posteriori dal caso piu favorevole.
Big Void, corridoio nord e modello 3D rimangono fermi.

[Figura](STABILITA_E_CONTROLLO.png) e [tabella dei 48 calcoli](RIEPILOGO_48_CALCOLI.csv)
mostrano anche i casi sfavorevoli e il nuovo allineamento isolato.
