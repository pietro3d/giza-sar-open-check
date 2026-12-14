# Addendum 3 alla prova sulla linea GCF5-GCF6. Il banco a meno 19.750 Hz sulle linee di controllo (3 dicembre 2026, sera)

Scritto dopo aver visto i risultati della prova e i rapporti dei 2 revisori, e prima di lanciare il calcolo descritto qui.
Questo file, i 2 programmi nuovi e il file di riferimento sono sigillati in `SIGILLO_3.sha256` prima del tracking.

## 1. Perché
Nel banco a meno 19.750 Hz, con i fianchi F3 (i nostri del 1 dicembre), finestra 1.990 e filtri aperti, la sagoma A sulla linea vera passa la statistica della quota. Nessuna traslazione su 230 fa uguale o meglio, i 3 livelli valgono 0,748, 0,698 e 0,671, e il risultato resta tolta la luminosità di lato. In quel banco 12 varianti su 40 riconoscono la sagoma. Nel banco centrale 1, in quello a più 19.750 Hz nessuna.
È il dato più a favore della lettura di Seyfzadeh in tutta la prova, e non so spiegarlo. Tutti e 2 i revisori lo indicano come il punto che la prova lascia aperto.
Sulle linee di controllo e sul rumore quel banco non è mai stato calcolato. Quindi non so se quel risultato appartiene al posto del pozzo o a quel banco.

## 2. Cosa calcolo
3 tracking nuovi a K = 3.360 sul banco centrato a meno 19.750 Hz, con il codice sigillato della prova. `prog/traccia_controlli_fetta.py` chiama `prog/traccia_linea.py` senza modificarlo e aggiunge solo i 3 nomi.
- Linea di controllo C2, 85 m a nord.
- Linea di controllo C1, 138 m a nord.
- Rumore con gli stessi moduli sulla linea vera, seme 4, lo stesso della prova.

Poi le 40 mappe a filtri aperti di ognuno (5 disposizioni dei fianchi, 2 scelte di componenti, 4 finestre), con `analisi.lavoro_mappa` senza modifiche.

## 3. Cosa misuro
Programma `prog/addendum_fetta.py`. Sagoma A alle stesse posizioni e quote della linea vera.
- **J**, la misura che decide. È il numero delle 40 varianti in cui la sagoma A, alla posizione fissata, passa la statistica della quota (meno del 2,5% delle traslazioni, cioè al massimo 5 su 230) con tutti e 3 i livelli ad almeno 0,60. La soglia 0,60 è quella già usata per le macchie nella previsione sigillata.
- **Dove scatta lungo la linea.** In quante posizioni di partenza su 137 la statistica della quota scatta spostando la sagoma lungo la linea, con F1 e con F3.
- Variante F3 con 2 componenti e W = 1.990 in dettaglio. Quota, quota a posizione libera, i 3 livelli, quota sul residuo tolta la luminosità di lato, posizione lungo la linea su 125.
- Quante delle 40 varianti riconoscono la sagoma A con la regola del protocollo, e la correlazione con la luminosità di lato.

## 4. Riferimento, calcolato prima con lo stesso programma sulle 6 serie che ho già
File `esiti/ADDENDUM_3_RIFERIMENTO_K3360.json`, sigillato con questo.

| Serie | J su 40 | Riconoscono A | Scatta lungo la linea, F1 e F3 su 137 |
|---|---|---|---|
| Linea vera, meno 19.750 Hz | 6, tutte con F3 | 12 | 12 e 19 |
| Linea vera, banco centrale | 0 | 1 | 3 e 8 |
| Linea vera, più 19.750 Hz | 0 | 0 | 14 e 16 |
| C1, banco centrale | 0 | 0 | 5 e 11 |
| C2, banco centrale | 0 | 9 | 1 e 0 |
| Rumore, banco centrale | 0 | 0 | 9 e 3 |

Lungo la linea la statistica scatta a tratti in quasi tutte le mappe. Con F3 nelle 6 serie scatta in 57 partenze su 822, il 7%. Alla posizione fissata J è diverso da 0 in 1 serie su 6.

## 5. Regola di lettura, fissata ora
Guardo le 2 linee di controllo. Il rumore lo riporto a parte.
- **Si ripete sui controlli.** J è almeno 1 su C1 o su C2. Allora quel banco dà lo stesso disegno a 3 livelli anche dove non conosco nessun pozzo, e il risultato della linea vera in quel banco non distingue il pozzo.
- **Non si ripete, e il banco non scatta nemmeno lungo la linea.** J è 0 su tutte e 2, e con F3 la statistica scatta al massimo in 5 partenze su 137 su tutte e 2. Allora il risultato della linea vera in quel banco resta senza spiegazione, e lo scrivo come dato a favore della sua lettura.
- **Non si ripete a posizione fissata, ma il banco scatta a tratti.** J è 0 su tutte e 2, e con F3 la statistica scatta in almeno 10 partenze su 137 su almeno 1 delle 2. Allora il risultato della linea vera è compatibile con 1 di quei tratti caduto sul pozzo, e lo scrivo con la frazione delle partenze in cui scatta.
- **In mezzo** negli altri casi. Riporto i numeri e non concludo.

## 6. Cosa mi aspetto
J uguale a 0 su tutte e 2 le linee di controllo, perché a posizione fissata la statistica scatta in circa 1 partenza su 10. E con F3 almeno 10 partenze su 137 su almeno 1 delle 2 linee, perché sulla linea vera i 2 banchi laterali scattano in 16 e 19 partenze e quello centrale in 8. Quindi mi aspetto il terzo esito. Sul rumore J uguale a 0.

## 7. Limiti
- È un controllo deciso dopo aver visto i dati. Dice qualcosa solo su questo banco e su queste 2 linee.
- 2 linee di controllo con 1 posizione fissata ciascuna sono poche. Se il banco scatta in 1 partenza su 10, J resta 0 su tutte e 2 in circa 8 casi su 10 anche quando il risultato della linea vera è un caso. Per questo conta anche dove scatta lungo la linea.
- C1 e C2 sono mie, la sua linea di controllo non la conosco. Sotto C2 non so se c'è un vuoto.
- Le soglie 5 e 10 partenze le ho scelte guardando il riferimento qui sopra.
- Il banco a più 19.750 Hz sui controlli non lo calcolo.
