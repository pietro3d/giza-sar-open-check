# Grande Galleria: allineamento ripetuto, ma debole, nei dati reali

13 settembre 2026. Sei rianalisi completate sui cubi reali archiviati.
Nessun parametro radar cambiato, nessuna nuova inversa, nessun download.

## Il risultato favorevole e il suo limite

Il diagnostico **raw_pinv a 6250 Hz**, con slant_plane_elevation,
restituisce **150 gradi su entrambe le date**. L'asse Petrie atteso in
questa convenzione e 153.722249 gradi: errore 3.722249 gradi, entro i
5 gradi fissati prima dei nuovi punteggi. Il criterio angolare passa
su entrambe le date nello stesso ramo, senza mescolare le scelte.

Questo risultato favorevole resta dichiarato. Non e corretto dire che
nei nostri cubi non esiste nessuna concordanza con l'orientamento noto.
La sottrazione della media non puo essere la spiegazione necessaria di
questo specifico risultato: il ramo che lo produce non la applica.
Questo non esclude altre cause numeriche, geometriche o fisiche.

Il primario raw a 10511.205190671428 Hz e il diagnostico demean a
6250 Hz non passano su nessuna delle due date. Il diagnostico favorevole
non sostituisce retroattivamente il primario.

La forza del fit favorevole e piccola: la firma spiega **0.225082% e
0.055612% del residuo dopo il fondo quadratico**. Sono quote del residuo,
non probabilita. Rispetto alla norma al quadrato dell'intero vettore di
sonde, il miglioramento e **0.025413% e 0.007302%**.

Non esisteva una soglia prefissata sulla forza: NON la aggiungiamo adesso
per cancellare un allineamento favorevole. Ma questi numeri non possono
diventare una prova di rilevamento o una probabilita di cavita.

**Non abbiamo ancora riconosciuto fisicamente la Grande Galleria.
Questo successo angolare non valida il metodo Biondi-Malanga, non
dimostra equivalenza con il loro software e non riguarda i pozzi a
648 metri.** Non autorizza una nuvola 3D di vuoti rilevati.

## Tutti i sei casi

Angoli modulo 180 nel piano verticale prefissato, non azimut geografici.
Tutti i massimi sono unici sulla banca a passo 5 gradi; non e una stima
dell'incertezza continua dell'angolo.

| Ramo | Scena | Massimo | Errore da Petrie | Entro 5 gradi | Residuo spiegato (%) | Miglioramento su norma totale al quadrato (%) |
|---|---|---:|---:|---|---:|---:|
| Primario raw 10511.205 Hz | 1004 | 5 | 31.277751 | No | 0.980119 | 0.157679 |
| Primario raw 10511.205 Hz | 0916 | 145 | 8.722249 | No | 0.408338 | 0.069701 |
| Diagnostico demean 6250 Hz | 1004 | 140 | 13.722249 | No | 0.432148 | 0.099481 |
| Diagnostico demean 6250 Hz | 0916 | 90 | 63.722249 | No | 1.004909 | 0.193224 |
| Diagnostico raw 6250 Hz | 1004 | 150 | 3.722249 | Si | 0.225082 | 0.025413 |
| Diagnostico raw 6250 Hz | 0916 | 150 | 3.722249 | Si | 0.055612 | 0.007302 |

Le norme residue ||r||/||y|| sono rispettivamente 0.401095/0.413153
per il primario, 0.479793/0.438498 per il demean e 0.336012/0.362346
per il raw6250. Si tratta di sonde correlate e interpolate, non energia
SAR fisica o osservazioni statisticamente indipendenti.

[Grafico completo](CURVE_SEI_CASI.png), con la stessa scala per tutti i
pannelli e senza normalizzare ogni curva al proprio massimo.
[Tabella completa](RIEPILOGO_SEI_CASI.csv) e [tutti i 216 punteggi](CURVE_SEI_CASI.csv).

## Perche non equivale a vedere una camera

Il riconoscitore conosce gia centro, direzione orizzontale, larghezze e
quota della GG. Cerca soltanto l'inclinazione di una firma scura della
famiglia gaussiana fissata, infinita lungo l'asse: non scopre liberamente
posizione, pareti, lunghezza e natura del materiale.

Il controesempio liscio 2+q/(1+q), gia pubblicato nella prova di
[campionamento](../forma_campionata_20260913/RELAZIONE.md), si allinea
anch'esso all'asse. Quindi neppure un punteggio alto identificherebbe
necessariamente aria. Questo controesempio limita la specificita del
riconoscitore; non prova che il segnale reale abbia quella causa.

Le due date condividono geometria del bersaglio e impianto del modello.
Non abbiamo una distribuzione nulla degli orientamenti giustificata
fisicamente, ne indipendenza statistica certificata: non calcoliamo una
probabilita casuale supponendo angoli uniformi o moltiplicando due numeri.
I precedenti campi costanti non costituiscono quella calibrazione.

Il vecchio test angolare del 12 settembre perdeva gia l'asse della GG
artificiale nel campionamento. Questa rianalisi corregge quel limite del
punteggio, conserva i risultati precedenti e non li riscrive. Resta una
rianalisi di immagini e volumi gia esaminati, non un esperimento
completamente cieco. Nessun anello viene assunto come pietra piena.

## Protocollo e controlli

[Protocollo integrale](PROTOCOLLO.md), [specifica eseguibile](PROTOCOLLO.json)
e [sigillo](SIGILLO.json) salvati prima dei nuovi fit.

SHA-256 della specifica:

`06f7630b16f3f416a244c71169b0f8c22c8c41e304b55beb8bc0e5c6241f56e7`

Sigillo: 2026-09-13 10:37:22.703087 UTC. Primo evento del run:
10:37:57.711065 UTC. Completamento: 10:37:59.460778 UTC.
66 test superati prima dell'esecuzione, di cui 21 per il nuovo pacchetto.
Una prima invocazione della suite indicava un nome di modulo di test
inesistente; corretta l'invocazione, senza cambiare i test ereditati.

Ogni caso usa tutte le 39.960 occorrenze GG congelate, mantenendo i
duplicati. Copertura 100% su entrambe le date: 5.973 vertici distinti per
1004 e 5.475 per 0916. Assi, frequenze, tipo complex64, query e pesi
verificati. Modulo dopo promozione a complex128, prima dell'interpolazione.
Confronto SciPy su tutte le interpolazioni: scarto massimo diviso per
massimo del campo <=3.766634e-17, sotto la soglia fissata 2e-12.

L'[audit indipendente](AUDIT_INDIPENDENTE.json) conferma tutti i sei fit:
278 controlli, tutte le 239.760 interpolazioni ricontrollate sui cubi
originali e proiezione QR distinta dalla SVD del produttore. Scarto
massimo delle curve 2.95e-16 assoluto, sotto 2e-10. Massimi e decisioni
concordano, compreso il risultato favorevole sulle due date.

Durante la revisione del codice di audit e emerso un errore nella sola
verifica dei coefficienti: il denominatore relativo usava il massimo
del produttore, non quello indipendente dichiarato. L'audit originale
e conservato. Un [supplemento esplicito](AUDIT_COEFFICIENTI_RIFERIMENTO.json)
ricalcola tutti i 18 confronti dei coefficienti nel verso corretto:
superati, con errore massimo 2.217342e-14 contro la soglia 2e-8.
Il solo cambio di denominatore varia gli errori al massimo di
2.366583e-28. Nessun punteggio, criterio o esito angolare cambia.
Il supplemento comprende 123 controlli complessivi senza discrepanze.

Il ricalcolo del fit non e una nuova verifica dei prodotti dell'inversa
radar. Le sfere di stabilita misurate sui sintetici non sono errori
stimati per questi dati reali. I precedenti test aritmetici a 2e-6
restano con i loro esiti; nessuna qualifica retroattiva.

## Stato e seguito

Questa esecuzione completa il confronto geometrico descrittivo sui sei
cubi. Il passo favorevole e l'allineamento ripetuto del raw6250; il
passaggio mancante resta attribuirlo a una cavita anziche a un'altra
struttura del campo ricostruito. Aggiustare ancora il modello sulla GG
non produrrebbe da solo una validazione indipendente.

Big Void non interrogato e frequenza non assegnata da questo esito.
Corridoio nord ancora senza raccordo metrico verificato. Sotterranea
non riesaminata con questa banca, che riguarda soltanto la GG. Nessuna
conclusione nuova su Re/Regina o profondita ulteriori.
