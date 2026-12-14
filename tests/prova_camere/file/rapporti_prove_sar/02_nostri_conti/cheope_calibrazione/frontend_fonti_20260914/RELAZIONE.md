# Esito A: miglioramento sui punti isolati, requisito complessivo non raggiunto

14 settembre 2026. Esperimento approvato, sigillato e completato una volta.

## Risposta breve

**Abbiamo migliorato una parte del misuratore, ma non abbiamo ancora uno
strumento validato per vedere dentro la piramide.** Il nuovo correlatore
supera i due controlli sui punti sintetici isolati, senza rumore e con
rumore a 40 dB. Quello precedente non li supera. Sulle immagini composte
da piu' strutture, invece, nessuno dei due soddisfa tutti i requisiti.

E' una differenza concreta, non un'immagine scelta perche' somiglia a una
camera. Ma e' limitata alla registrazione di immagini artificiali con
traslazione nota: **qui non abbiamo misurato vibrazioni fisiche con il
SAR, interrogato camere o cercato i pozzi a 648 metri.**

## Prova eseguita

Confronto del baseline originale con `zncc_2d_v1`, su 3745 coppie
identiche per i due algoritmi, per un totale di 7490 stime conservate.
I criteri sono quelli della [bozza approvata](BOZZA_PROTOCOLLO.md):
tolleranza vettoriale 0.01 pixel senza rumore e 0.025 pixel a 40 dB,
P95 grezzo entro tolleranza, almeno 29/32 casi accettati e corretti per
ogni spostamento, piu' il controllo sulle immagini ferme. Tutti i quattro
strati principali dovevano passare. Gli stress non potevano promuovere A.

Queste sono specifiche ingegneristiche approvate, non soglie di sensibilita'
radar ricavate dai paper. Il candidato e' motivato dalle fonti, non una
replica numericamente equivalente dimostrata del software degli autori.
Inversa, frequenze e risultati precedenti non sono stati modificati.

## Risultati principali

P95 e' il percentile 95 dell'errore su **tutti** i tentativi, compresi
quelli rifiutati. La colonna corretti indica accettati ed entro tolleranza
sul totale, non accuratezza calcolata soltanto sui superstiti.

| Immagine / rumore | Algoritmo | P95 pixel | Corretti / 480 | Requisito dello strato |
| --- | --- | ---: | ---: | --- |
| Punto isolato, assente | Precedente | 0.213668 | 160 | Non raggiunto |
| Punto isolato, assente | Nuovo | 0.007730 | 480 | Raggiunto |
| Punto isolato, 40 dB | Precedente | 0.213100 | 160 | Non raggiunto |
| Punto isolato, 40 dB | Nuovo | 0.008527 | 478 | Raggiunto |
| Strutture distribuite, assente | Precedente | 0.309839 | 82 | Non raggiunto |
| Strutture distribuite, assente | Nuovo | 0.500000 | 178 | Non raggiunto |
| Strutture distribuite, 40 dB | Precedente | 0.308626 | 112 | Non raggiunto |
| Strutture distribuite, 40 dB | Nuovo | 0.500000 | 433 | Non raggiunto |

**Esito complessivo A: requisito non raggiunto da entrambi.** Il nuovo
passa 2 strati su 4, il precedente 0 su 4. Il vantaggio sui punti isolati
e' netto; sulle strutture distribuite non e' uniforme: errore medio e
mediano diminuiscono, ma RMSE e P95 grezzi peggiorano. Non si puo' scegliere
soltanto la statistica che favorisce il candidato.

Il 433/480 a 40 dB, rispetto al 178/480 senza rumore, non dimostra che
il rumore aiuti: le due tolleranze sono diverse. Per il candidato il
peggiore spostamento a 40 dB ha 23/32 casi corretti, meno dei 29 richiesti.

## Dove il candidato non basta

In ciascuno strato distribuito, 34 stime su 480 sono rifiutate perche'
il vertice della parabola 2D esce dalla cella locale consentita. Il
programma conserva il massimo intero, come prescritto. I suoi errori
grezzi sono 24 volte 0.5 pixel, quattro volte 1.118034 pixel e sei volte
0.664078 pixel: questi ripieghi dominano il P95. **Non sono 34 stime
subpixel errate accettate.** Ma escluderle dal punteggio cambierebbe il
criterio approvato e non risolverebbe tutto: fra le 446 accettate restano
268 errori oltre 0.01 pixel senza rumore e 13 oltre 0.025 pixel a 40 dB.

Un caso e' particolarmente chiaro: `A00973`, scena distribuita 13,
immagini identiche e senza rumore. La traslazione vera e' zero, la
correlazione massima e' 1, ma il raffinamento restituisce
`(0.01750610457, -0.00019728457)` pixel, errore vettoriale
`0.01750721618` pixel. La stima e' accettata e supera la tolleranza 0.01.
Qui il piccolo spostamento apparente e' introdotto dall'estimatore,
non da un oggetto in movimento. Una correlazione alta non basta.

Questo e' un limite osservato della configurazione approvata, non un
incidente software che autorizzi a cambiarla dopo i risultati. Non
abbiamo corretto fit, supporto, soglie o casi dopo l'esecuzione.

## Stress pubblicati, senza cambiare l'esito

- A 20 dB, il P95 del candidato e' 0.034108 pixel sul punto isolato e
  0.057522 sul distribuito, contro 0.210382 e 0.310233 del precedente.
  Sono controlli descrittivi, non un motivo per sostituire gli strati
  principali o promuovere il metodo scegliendo un altro livello di rumore.
- Vicino al limite di ricerca, il candidato rifiuta tutte le 768 coppie
  per massimo sul bordo. Conserva gli spostamenti interi grezzi, ma non
  spaccia quei risultati per stime subpixel accettate.
- Sul campo costante entrambi rifiutano tutte le 33 coppie, con e senza
  rumore. Un candidato senza stima e' registrato, non eliminato dal CSV.
- Sul campo che varia soltanto lungo un asse, il candidato rifiuta
  32/32 coppie senza rumore come ambigue. Con rumore a 40 dB ne accetta
  pero' 15/32, pur mancando informazione sulla traslazione lungo l'altro
  asse. La maschera non certifica quindi l'identificabilita' del moto 2D.
  La maschera diagnostica del precedente ne accetta 32/32 a entrambi
  i livelli; i punteggi e le maschere non sono statisticamente equivalenti.

## Conseguenze per la ricerca

Il confronto mostra una debolezza del nostro precedente misuratore su
traslazioni sintetiche e un miglioramento possibile. Non dimostra quanto
quella debolezza abbia influito sui vecchi risultati Capella, ne' che
correggerla faccia apparire le camere. Cambiano piu' componenti del
correlatore insieme: non abbiamo isolato la causa del miglioramento.

**Non e' un test dell'informazione contenuta nelle scene SAR reali.**
Da questo esito non segue che i dati contengano le cavita', ne' che sia
impossibile estrarle. Non valida o confuta l'intero metodo Biondi-Malanga
e non autorizza una probabilita' di successo per vedere nel sottosuolo.

Non promuoviamo questo candidato al rilevamento delle camere. Un seguito
richiederebbe un nuovo esperimento esplicito, conservando questo esito,
e poi la verifica B della risposta SAR a movimenti fisici. Il passaggio
da vibrazione di superficie a posizione interna resta comunque da
dimostrare. Big Void e corridoio nord non sono stati interrogati; nessuna
nuvola di punti scientifica e' stata costruita.

## Provenienza e file

I 43 test software, su fixture separate, sono passati prima del sigillo.
Una revisione indipendente ha controllato implementazione e criteri.

La [verifica indipendente successiva](VERIFICA_INDIPENDENTE.json) ha
ricalcolato dal CSV gli errori, quantili, gate, stress e confronti
appaiati senza importare il valutatore originale: 85.996 confronti,
zero discrepanze. Corrispondono tutte le 25 impronte degli input
sigillati e le tre impronte delle uscite registrate in FINE; la
cronologia e' coerente. Questo controlla i conti sulle stime salvate,
non costituisce una seconda esecuzione del tracking.

- Sigillo: 2026-09-14 06:55:43 UTC, su 25 file.
- Inizio della valutazione: 06:55:52 UTC; fine: 06:56:02 UTC.
- SHA-256 di [SIGILLO_A.json](SIGILLO_A.json):
  `f21d4b1b87d753c3e378ee4711c823f8291c4e178bb7ea4b86ae5aa318639b23`.
- Il sigillo e' stato ricontrollato alla fine; il registro
  [FINE.json](RISULTATI_A/FINE.json) contiene le impronte delle uscite.

Il registro locale documenta la sequenza; non e' una marca temporale
indipendente. La relazione e' un documento successivo all'esecuzione,
non un nuovo criterio congelato.

File principali: [tutte le stime](RISULTATI_A/STIME.csv),
[riepilogo completo e singoli spostamenti](RISULTATI_A/ESITO.json),
[casi prefissati](CASI_A.json), [test software](CONTROLLI_SOFTWARE_A.json),
[approvazione](APPROVAZIONE_A.json), [note di esecuzione](NOTE_ESECUZIONE_A.md).
L'intera nuova prova occupa pochi MB, senza nuovi archivi radar.
