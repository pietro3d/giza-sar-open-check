# Controllo dell'orientamento tenendo conto del campionamento

13 settembre 2026. Esperimento concluso, con ricalcolo indipendente.

## Risultato in breve

Abbiamo corretto un difetto del nostro precedente test angolare. Il nuovo
confronto recupera la direzione entro 2.5 gradi in tutti i 444 casi
artificiali prefissati, sulle griglie di entrambe le acquisizioni.
Il criterio, congelato prima dei risultati, ammetteva al massimo 5 gradi.

Non abbiamo rilevato nuove camere. Questo esperimento verifica il solo
campionamento di firme artificiali: non usa il segnale SAR reale e non
attraversa l'inversa radar. Non dimostra che una cavita produca tali firme.
Un campo curvo regolare, costruito senza pareti o modello fisico di vuoto,
restituisce anch'esso una direzione convincente. Riconoscere una direzione
e identificare aria dentro la pietra rimangono due problemi diversi.

## Perche abbiamo fatto questa prova

La [diagnosi precedente](../risposta_nota_20260913/RELAZIONE.md) mostrava
che il vecchio scan angolare scartava persino una firma ideale orientata
come la Grande Galleria: dopo il solo campionamento il massimo passava
a 170 gradi sulla griglia 1004 e a 145 gradi sulla 0916, contro l'asse
atteso di 153.722249 gradi. Quell'esito negativo non era quindi un test
affidabile dell'assenza della forma.

Non abbiamo spostato i vecchi massimi o allargato la tolleranza. Ora
confrontiamo il campo osservato nel benchmark con una banca di firme
candidate, ognuna fatta passare per la stessa griglia e interpolazione.
E un nuovo stimatore, non una rettifica retroattiva dei punteggi precedenti.
L'angolo e l'inclinazione nel piano verticale gia fissato, modulo 180 gradi:
non e una ricerca libera di orientamenti nello spazio tridimensionale.

## Protocollo ed esecuzione

Il [protocollo leggibile](PROTOCOLLO.md), il codice, le formule, le
dipendenze e le versioni sono stati congelati prima della nuova esecuzione.
Impronta SHA-256 del [protocollo macchina](PROTOCOLLO.json):

```text
247e3f96a303d5a92d73114ecb51767297f354594cd496abad0be53f0244c99b
```

Il sigillo locale registra le 09:02:48 UTC; il primo evento del calcolo
le 09:03:23 UTC e il completamento le 09:03:36 UTC. Gli eventi e gli hash
consentono di controllare la sequenza registrata; non sono una marcatura
temporale certificata da un soggetto esterno.

Sono rimaste ferme le geometrie ereditate, le 39,960 occorrenze di sonde
GG e le due griglie native. Copertura completa su entrambe. Le sonde
duplicate mantengono i propri pesi: non sono osservazioni indipendenti.
Non abbiamo cambiato frequenze, offset, varianti o inversa. Nessun download.

La firma candidata e un avvallamento gaussiano, infinito lungo il proprio
asse, con scale trasversali 1.1 e 4.4 m. Non e una galleria finita, un
volume d'aria o un modello della propagazione delle vibrazioni. Centro e
direzione orizzontale sono condizionati alla geometria nota di Petrie.

Si confrontano 36 assi a passo 5 gradi. Dal campo e dalle firme viene
rimosso lo stesso sottospazio di dieci monomi fino al secondo grado,
anch'esso sottoposto al campionamento. La regressione stima un'ampiezza
non negativa della firma scura. Questa operazione riguarda il punteggio,
non la sottrazione della media o la pseudoinversa del segnale radar.

Indicando con r e t i residui del campo e del candidato, il punteggio e:

```text
Delta(theta) = max(0, r dot t(theta))^2 / (t(theta) dot t(theta))
curva(theta) = Delta(theta) / (r dot r)
```

Il valore della curva non e una probabilita di cavita. Si conservano
tutti i massimi a pari merito secondo la tolleranza numerica sigillata.
Per superare il criterio tutti devono essere entro 5 gradi dal vero.

## Tutti gli esiti

Le 37 direzioni sorgente comprendono 36 angoli a meta fra i candidati
e l'asse Petrie esatto. Tre larghezze, due fondi e due griglie producono
444 casi. La banca candidata rimane sempre alla larghezza nominale.

| Larghezza sorgente rispetto alla nominale | Casi | Entro il criterio | Errore massimo |
| --- | ---: | ---: | ---: |
| 1.00 | 148 | 148 | 2.5 gradi |
| 0.80 | 148 | 148 | 2.5 gradi |
| 1.25 | 148 | 148 | 2.5 gradi |

Nel caso nominale allineato a Petrie il massimo e 155 gradi su entrambe
le griglie, con errore 1.277751 gradi. Il vecchio test dava 170 e 145.

I dieci controlli costanti, affini o quadratici restituiscono un residuo
numericamente degenere, quindi nessuna direzione identificabile. Era
richiesto dal protocollo, ma avviene per costruzione del sottospazio:
non misura il tasso di falsi allarmi sui dati reali.

| Campo curvo fuori dal sottospazio quadratico | Griglia | Massimo | Valore della curva |
| --- | --- | --- | ---: |
| Razionale, 2+q/(1+q) | 1004 | 155 gradi | 0.9654444081 |
| Razionale, 2+q/(1+q) | 0916 | 155 gradi | 0.9640358175 |
| Quartico, 2+0.001*q^2 | 1004 | Tutti i 36 assi a pari merito | 0 |
| Quartico, 2+0.001*q^2 | 0916 | Tutti i 36 assi a pari merito | 0 |

Qui q e la distanza ellittica quadratica dall'asse noto, fissata prima
dei risultati. Il campo razionale ha volutamente quell'orientamento:
non e un allineamento casuale e non dimostra che un particolare artefatto
radar lo produca. Mostra pero che una firma direzionale convincente non
specifica da sola pareti, aria o causa fisica. Il valore 0.965 non significa
96.5% di probabilita di avere trovato una camera.

I 444 casi sono prove deterministiche ideali, senza rumore, nella stessa
famiglia del modello candidato anche quando angolo e larghezza cambiano.
Non sono 444 esperimenti fisici indipendenti. Non abbiamo misurato la
sensibilita a segnali reali deboli, errori di posizione, centro diverso,
profondita incerta o forme non appartenenti a quella famiglia.

## Verifica indipendente

Sono passati 18 test automatici del codice. Un audit separato ha poi
ricalcolato tutti i 458 casi con formule degli otto vertici e regressione
QR, senza usare il risolutore SVD del produttore. Ha verificato geometria,
interpolazione, curve, coefficienti, massimi, pareggi, criteri, impronte e
sequenza registrata: 6,358 confronti, nessuna discrepanza alle tolleranze
dichiarate. Lo scarto massimo delle curve adimensionali e 2.354e-13.

Il [report dell'audit](AUDIT_INDIPENDENTE.json) riporta anche i singoli
scarti. E una verifica numerica indipendente del calcolo, non una seconda
misura della piramide o un nuovo protocollo di rilevamento.

## Cosa cambia e cosa resta aperto

Il miglioramento e reale ma circoscritto: ora questo confronto sa
riconoscere la direzione delle firme ideali nonostante il campionamento.
Il precedente fallimento angolare non puo essere usato da solo contro
la presenza della struttura, perche scartava anche un caso favorevole noto.

Non trasferiamo automaticamente il risultato dopo il modulo dell'inversa
radar: quel passaggio e non lineare e i fondi quadratici non vi restano
necessariamente quadratici. Un eventuale passo successivo richiede un
protocollo distinto attraverso la catena completa, con le inverse
ereditate, prima di applicare un nuovo punteggio ai dati reali. Restano
pubblicati anche i problemi di stabilita numerica della prova precedente.
Un buon recupero sintetico lungo tale catena sarebbe ancora una verifica
dell'algoritmo, non la prova del legame fisico fra cavita e segnale SAR.

Non e stato interrogato il Big Void. Il corridoio nord resta sospeso per
il raccordo metrico mancante. Qui non abbiamo rivalutato la Sotterranea,
ne costruito una nuvola di punti di presunti vuoti.

**Non abbiamo validato la visione dentro o sotto la piramide, dimostrato
l'equivalenza con il software di Biondi e Malanga o verificato i pozzi a
648 m. Questa prova non li confuta: corregge un limite del nostro controllo.**

La [figura riassuntiva](CAMPIONAMENTO_E_LIMITE.png) mostra sia il recupero
angolare sia il controesempio. La [tabella completa](RIEPILOGO_CASI.csv)
contiene tutti i casi, senza selezione dei risultati favorevoli.
