# Esito: un contrasto che resta, non una forma ripetibile

12 settembre 2026. Le tre diagnosi richieste sono terminate, con criteri
sigillati prima dei nuovi punteggi e controlli numerici indipendenti.
Riguardano la nostra implementazione: non dimostrano equivalenza con il
software degli autori, causa fisica delle firme, camere ricostruite o pozzi
a 648 metri. Big Void non e stato interrogato e rimane senza nuovo sigillo.

## Il piano nullo non spiega tutto

Il piano lo crea il demean, non la piramide. Alcune sonde della forma GG
arrivano a 0.0714 m e alcuni segmenti lo attraversano: distanze e conteggi
sono stati pubblicati prima delle nuove misure.

Non risulta pero che gli interni siano sistematicamente piu vicini degli
anelli. Nella Galleria le distribuzioni delle distanze si incrociano;
l'anello arriva molto piu vicino al piano, ma ha anche una coda piu lontana.
Nella Sotterranea tutti i punti interni e dell'anello sono a 51.8224 m:
la sola distanza dal piano non puo produrre qui il rapporto osservato.
Restano possibili effetti laterali e non locali della proiezione e dell'inversa.

## Cosa succede togliendo il demean

Il ramo aggiunto usa raw_pinv a 6250 Hz con la stessa geometria slant del
diagnostico, sulle due date e senza altre modifiche. R>1 indica interno
mediamente piu scuro dell'anello, non una cavita identificata.

| Bersaglio | R senza demean, 4 ottobre | R senza demean, 16 settembre |
|---|---:|---:|
| Grande Galleria | 1.183 | 1.192 |
| Sotterranea | 1.368 | 0.899 |

**La Galleria conserva il deficit sulle due date anche senza il piano
nullo del demean. Questo risultato favorevole rimane, non lo cancelliamo.**
La Sotterranea invece perde la ripetibilita: nella seconda data l'interno
diventa mediamente piu chiaro dell'anello. Il suo contrasto ripetibile
dipende quindi dalla configurazione con demean, ma non e dimostrato che
la causa specifica sia il solo piano nullo.

Il confronto non prova che sia la frequenza a produrre la firma GG:
rispetto al primario cambiano ancora frequenza e geometria del kernel.
Non ne ricaviamo una nuova frequenza da assegnare al Big Void.

## Forma e allineamento

La Sotterranea usa i tre tratti orientali approvati: sette centri, su
35 posizioni distinte e correlate. Sono sufficienti per il confronto
numerico locale, non per una significativita autonoma o una ricostruzione
dell'intera camera; lo abbiamo dichiarato prima di eseguire.

Nel diagnostico la Galleria supera forma e allineamento il 4 ottobre:
T=+0.0286 e massimo a 1.28 gradi dall'asse noto. Il 16 settembre il massimo
e ancora vicino, ma a 6.28 gradi, fuori dai 5 prefissati; inoltre la firma
sull'asse esatto cambia segno, T=-0.0751. Non allargare il margine dopo il
risultato e parte della prova. Il primario non supera il criterio congiunto,
e la Sotterranea non supera la forma parziale in nessuno dei due rami.

Lo scan aggiunge informazione ma non fornisce da solo una probabilita di
errore: un fondo curvo con un orientamento preferenziale puo avere il
massimo proprio lungo l'asse atteso. Il controesempio e stato ricalcolato
e pubblicato prima delle curve reali, senza usarlo per riaccordarle.

**Conclusione:** resta un deficit GG ripetibile che non richiede il demean,
e un riscontro di forma/allineamento favorevole su una sola data. Non
abbiamo ottenuto il riconoscimento di forma ripetibile richiesto sulle due
date. Questo non valida il metodo per identificare cavita e non confuta
ogni versione del software degli autori. Il piano nullo non liquida tutto,
ma neppure i contrasti favorevoli bastano a trasformare le immagini in
camere misurate.

Tutti i 50 test eseguiti sono passati. Gli audit indipendenti hanno
ricalcolato 6516 interpolazioni dell'incrocio e 160008 della forma, oltre
a rapporti, curve, massimi e condizioni sulle due date: nessuna discrepanza
rilevata nei controlli. [Dettagli e sigilli](DETTAGLI_DIAGNOSI.md),
[curve complete](CURVE_ANGOLARI.png), [distanze dal piano](PIANO_NULLO_PRIMA_DEI_PUNTEGGI.md).
