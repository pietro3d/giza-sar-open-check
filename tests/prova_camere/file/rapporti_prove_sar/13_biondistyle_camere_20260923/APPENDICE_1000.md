# Appendice 1: stimatore a 1/1000 di pixel

23/9/2026, scritta dopo l'esito NEGATIVO registrato e prima di calcolare qualunque dato nuovo. È un'aggiunta nostra,
fuori dalla ricetta di BiondiProtocol, che usa 1/100. L'esito del protocollo principale resta quello registrato.

## Cosa cambia

Un solo cambiamento. Alla registrazione si aggiunge un terzo stadio di raffinamento: ±0,01 px a passo 0,001 px,
21 punti. Tutto il resto è identico al protocollo sigillato: sotto-aperture, finestra di Hamming, patch, archi, fit
W25, scoring, taratura sul Re, regola d'esito.

Solo il banco P1. Il banco P2 non ha segnale ed è escluso in partenza, perché uno scarto più piccolo dà spostamenti
ancora più piccoli.

## Regola di arresto, fissata prima

Dopo il tracking del 4/10 con il segno −1 (quello scelto dalla taratura principale) si controllano due quantità:
- la frazione di spostamenti esattamente zero;
- la correlazione fra lo spostamento medio sulle 50 coppie di ogni nodo e quello del nodo accanto, in azimut e in
  range, cioè la coerenza spaziale.

Ci si ferma e non si procede se gli zeri sono più del 50%, oppure se tutte e due le correlazioni fra vicini sono sotto
0,3. In quel caso il risultato è: anche a 1/1000 px la catena non produce una misura coerente.

## Se si prosegue

Stessa taratura sul Re (solo P1, due segni, 41 valori di λ_eff) e stesse 7 previsioni con la stessa regola:
POSITIVO se ≥ 4, NEGATIVO se ≤ 1, INCONCLUDENTE con 2-3.

## Precisione attesa

Con una qualità di registrazione di circa 0,99 su 1.536 pixel complessi, il limite teorico dello stimatore è
dell'ordine di 0,001-0,003 px. Un passo di 0,001 px è quindi significativo e non è un sovracampionamento vuoto.
