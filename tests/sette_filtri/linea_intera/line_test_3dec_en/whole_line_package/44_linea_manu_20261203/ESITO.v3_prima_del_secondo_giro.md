# Esito della prova sulla linea GCF5-GCF6 con i filtri aperti (3 dicembre 2026)

Protocollo sigillato alle 18:02:12 UTC, previsione dalla sola ampiezza sigillata alle 18:05:22 UTC, tracking dalle 18:05:40 alle 18:55:22 UTC.
I 2 sigilli sono stati ricontrollati dopo il calcolo, 27 e 16 file intatti.
Le sezioni da 1 a 6 applicano quello che era scritto prima. La sezione 7 contiene controlli aggiunti dopo aver visto i risultati, e lo dice.
Questa versione include le correzioni chieste da un revisore avversario la sera del 3 dicembre. Dove un numero viene da un conto aggiunto dopo, è scritto accanto.

## 0. In breve
1. **I 3 livelli non si riconoscono.** Sulla mappa che decide (linea vera, fianchi F1, 2 componenti, finestra 1.990, filtri aperti, normalizzata, sagoma A) 57 traslazioni in quota su 230 fanno uguale o meglio della sagoma al suo posto, e 221 su 230 se la posizione è libera. La soglia era 2,5%, cioè al massimo 5 su 230. Esito della regola sigillata, "1 falso".
2. **A K = 3.360 la mappa segue la luminosità di lato dell'immagine.** Spearman 0,264 a kappa 1, nessuno dei 134 scorrimenti lungo la linea fa uguale o meglio (il migliore 0,111), massimo a kappa 1,0, e con l'ampiezza presa 200 e 400 colonne di range più in qua la correlazione è meno 0,080 e meno 0,064. Il criterio sigillato per la mia lettura è soddisfatto. Gli scorrimenti vicini non sono indipendenti, quindi conta la distanza del valore vero dal loro insieme, 5,9 deviazioni (media meno 0,010, deviazione 0,046). A K = 295 con i fianchi F1 il criterio non passa (0,078, 11 scorrimenti su 134).
3. **Le 2 linee di controllo fanno lo stesso.** C1 0,202 e C2 0,199 con la propria luminosità di lato, 0 scorrimenti su 134, massimo a kappa 1,0. Ogni mappa segue l'ampiezza della propria linea e non quella delle altre 2 (fuori diagonale fra meno 0,066 e più 0,034). Coppie mescolate meno 0,006, rumore meno 0,020.
4. **La nostra mappa somiglia alla sua figura X50 del 25 novembre.** Spearman 0,604 sulle celle da 8 a 100 m, nessuno dei 133 scorrimenti fa uguale o meglio (il migliore 0,126). Registrazione, correzione dei fianchi e fuoco lineare danno quindi un disegno simile al suo sugli stessi dati. I fianchi contano poco, senza nessuna correzione la somiglianza è 0,554. Su dati indipendenti la somiglianza non si ripete. Contro le nostre mappe delle 2 fette laterali dello spettro la sua figura dà 0,065 e 0,148 (conto aggiunto dopo, 7.9). Anche la sua figura segue la luminosità di lato, 0,218 a kappa 1 e 0,237 a kappa 1,1, 0 scorrimenti su 133.
5. **La colonna sopra il pozzo è fra le più accese della linea**, 5 finestre da 13 posizioni su 136 fanno uguale o meglio fra 0 e 35 m. A K = 3.360 la sola ampiezza lo aveva previsto prima del tracking (9 su 136, previsione 4). Tolta la parte che segue la luminosità di lato la colonna scende a 41 su 136. La retta toglie circa metà dell'eccesso, da 0,619 a 0,554. A K = 295 la stessa previsione è mancata (sola ampiezza 1 su 136, mappa 97 su 136), e su C1 l'ampiezza mette il tratto quasi in cima e la mappa no.
6. **Sensibilità.** Delle 60 varianti non vuote della linea vera 1 riconosce la sagoma A, quella con i nostri fianchi del 1 dicembre (F3) a finestra 1.990, 4 su 230 nella quota. Dipende da come si contano le celle sul bordo dei livelli. Prendendo le celle che toccano l'intervallo fa 7 su 230 e non passa. La sagoma B è riconosciuta in 2 varianti su 60, tutte e 2 con F3 a finestra 2.500 (5 e 3 su 230). La variante F3 si ripete in 1 sola delle 2 fette laterali dello spettro (0 su 230 a meno 19.750 Hz, con tutti e 3 i livelli alti, e 145 su 230 a più 19.750 Hz). Sulla linea di controllo C2 la stessa statistica riconosce la sagoma A in 9 varianti su 40 e la B in 17 su 40 (conti aggiunti dopo, sezione 7).
7. **Previsioni sigillate.** Tenute la 1 (matrice) e la 5 (sagoma). La 2 (celle indicate dall'ampiezza) e la 4 (colonna) tenute a K = 3.360 e mancate a K = 295. La 3 mancata, 2 macchie su 4 invece di 3.
8. **Quanto spiega.** Una correlazione di 0,26 vuol dire circa il 7% della varianza dei ranghi. La luminosità di lato come la calcolo spiega una parte piccola della mappa, ed è un indicatore grezzo, senza il peso dei lobi e senza fase. Il resto in gran parte cambia con i dati. Le mappe delle 3 fette disgiunte dello spettro si somigliano fra loro per 0,10-0,17, meno di quanto ognuna segua la luminosità di lato (0,20-0,27), e tenendo ferma la luminosità di lato per 0,05-0,11 (conto aggiunto dopo, 7.9).

## 1. Cosa è stato calcolato
- 10 tracking, tutti finiti senza errori (`tracking/LOG.txt`, riga "TUTTO FINITO"). 487 riquadri per linea, qualità mediana della registrazione fra 0,99939 e 0,99962, errore della DFT sotto 1e-11.
- K = 3.360 sulla linea vera (reale, rumore, banco centrato a più 19.750 Hz, banco centrato a meno 19.750 Hz), su C1 e su C2. K = 295 sulla linea vera (reale, rumore), su C1 e su C2.
- 280 mappe a K = 3.360 e 100 a K = 295 (`mappe/`), poi `analisi.py statistiche`, `verifica_previsione.py`, `tabelle.py`, `figure.py`.
- Tabelle complete in `esiti/TABELLE_K3360.md` e `esiti/TABELLE_K295.md`, numeri in `esiti/STATISTICHE_K*.json` e `esiti/VERIFICA_PREVISIONE_K*.json`.

Nota sui nomi. Nel protocollo "le 2 metà dello spettro" sono 2 banchi da 3.360 coppie centrati a più 19.750 Hz ("prima") e a meno 19.750 Hz ("seconda"). Ogni banco usa una fetta di circa 5.133 Hz, quindi le 3 fette (0, più 19.750, meno 19.750) non si sovrappongono.

## 2. Regola di lettura sigillata, applicata
Mappa che decide = linea vera, F1, 2 componenti, W = 1.990, filtri aperti, normalizzata, sagoma A.

| Serie | celle accese | colonna P131-143 | quota | quota a posizione libera | 2 dimensioni | riconosciuta |
|---|---|---|---|---|---|---|
| Linea vera | 75% | 5 su 136 | 57 su 230 | 221 su 230 | 3.648 su 32.885 | no |
| Coppie mescolate | 68% | 46 su 136 | 164 su 230 | 33 su 230 | 19.154 su 32.885 | no |
| Rumore con gli stessi moduli | 85% | 18 su 136 | 136 su 230 | 46 su 230 | 12.751 su 32.885 | no |
| Banco a più 19.750 Hz | 74% | 21 su 136 | 95 su 230 | 99 su 230 | 4.627 su 32.885 | no |
| Banco a meno 19.750 Hz | 64% | 55 su 136 | 28 su 230 | 219 su 230 | 10.042 su 32.885 | no |
| Controllo C1, 138 m a nord | 68% | 33 su 136 | 95 su 230 | 176 su 230 | 8.905 su 32.885 | no |
| Controllo C2, 85 m a nord | 69% | 13 su 136 | 25 su 230 | 126 su 230 | 2.950 su 32.885 | no |
| Sola ampiezza, linea vera | | 9 su 136 | 75 su 230 | 92 su 230 | 3.671 su 32.885 | no |
| Linea vera, tolta la luminosità di lato | | 41 su 136 | 53 su 230 | 230 su 230 | 6.196 su 32.885 | no |
| Sua figura 07, valori letti | | 2 su 135 | 82 su 133 | 128 su 133 | 3.917 su 19.463 | no |
| Sua figura 07, normalizzata come le altre | | 1 su 135 | 86 su 133 | 84 su 133 | 3.011 su 19.463 | no |

- Punto 1 della regola, falso. La sagoma A non è riconosciuta in nessuna delle 2 statistiche primarie.
- Esito scritto in anticipo per questo caso. "Con i filtri aperti i 3 livelli non si riconoscono, né al loro posto né altrove lungo la linea."
- Quella frase era scritta prima e sul posto dice troppo. Il posto si riconosce, la colonna è 5 su 136, e la sagoma alle quote nominali è la migliore posizione della linea (7.3). Non si riconoscono le quote. Le 2 statistiche primarie le avevo scelte sulle sue parole, "either by geometry or spatial position, including depth, or both" (3 dicembre) e "epicenter position is not the strongest criterion for known void verification, but rather void geometry and known depth profile" (25 novembre). Posizione e quota insieme sono la statistica a 2 dimensioni, 3.648 su 32.885, cioè l'11%.
- I punti 2 e 3 valgono solo se il punto 1 è vero. Li riporto lo stesso. Mescolato e rumore non riconosciuti. Nei 2 banchi laterali fanno uguale o meglio il 41% e il 12% dei confronti nella quota, il 43% e il 95% a posizione libera.
- Sagome B e C sulla stessa mappa, non riconosciute (41 e 196 su 230, 49 e 213 su 230).
- Nessuna delle 2 linee di controllo dà un falso riconoscimento con la mappa che decide. Sulla C2 la sagoma A fa 25 su 230, meglio che sulla linea vera, e la B fa 6 su 230.
- Sul tratto P131-143 fra 0 e 35 m la mappa normalizzata vale in media 0,619 sulla linea vera, 0,582 su C1 e 0,614 su C2 (0,50 è la media di una linea). La sola ampiezza vale 0,758, 0,753 e 0,770.
- Su C1 la sola ampiezza mette quel tratto quasi in cima alla linea (1 finestra su 136 uguale o migliore, scritto nella previsione) e la mappa no (33 su 136). Dove l'ampiezza è alta la mappa non si accende sempre.
- La sua figura letta dai colori dà lo stesso esito che avevo misurato il 26 novembre. Colonna fra le più accese (2 su 135 sui valori letti, 1 su 135 normalizzata), quote non distintive (82 e 86 su 133).

## 3. Lettura mia (7.2), criterio sigillato
Confermata = meno del 5% degli scorrimenti fa uguale o meglio e il massimo cade fra kappa 0,9 e 1,1.

| Mappa (F1, 2 componenti, W = 1.990) | rho a kappa 1 | scorrimenti uguali o migliori | massimo degli scorrimenti | kappa del massimo | 200 colonne più in qua | 400 colonne più in qua |
|---|---|---|---|---|---|---|
| Linea vera | +0,264 | 0 su 134 | +0,111 | 1,0 | meno 0,080 | meno 0,064 |
| Coppie mescolate | meno 0,006 | 91 su 134 | +0,087 | 2,0 | meno 0,009 | +0,030 |
| Rumore | meno 0,020 | 115 su 134 | +0,113 | 0,7 | meno 0,002 | +0,005 |
| Controllo C1 | +0,202 | 0 su 134 | +0,162 | 1,0 | +0,020 | meno 0,012 |
| Controllo C2 | +0,199 | 0 su 134 | +0,173 | 1,0 | +0,027 | +0,012 |

Linea vera, rho per kappa da 0,5 a 2,0 a passi di 0,1.
0,049 0,075 0,093 0,137 0,197 **0,264** 0,233 0,185 0,121 0,068 0,063 0,072 0,073 0,064 0,051 0,039.

- Confermata sulla linea vera e sulle 2 linee di controllo. Era l'attesa scritta nel protocollo (rho fra 0,10 e 0,40, meno del 5% degli scorrimenti, massimo fra 0,9 e 1,1).
- Il rumore conserva i moduli dello spettro della striscia e ne rende casuali le fasi, quindi non ha i riflettori al loro posto. La sua mappa non segue la luminosità di lato. La quota di celle accese non misura niente, perché ogni cella è il massimo su 1.371 finestre (il rumore ne ha più del vero, 85% contro 75%).
- Sensibilità sulla linea vera, 16 varianti (F1 e F3, 2 scelte di componenti, 4 finestre). Rho da 0,148 a 0,341, sempre 0 scorrimenti su 134 e massimo a kappa 1,0. Con F1 e 2 componenti 0,328 a W = 1.300, 0,227 a 2.500, 0,177 a 3.360. Con la sola componente in range 0,238. Con i fianchi F3 0,254.
- Sensibilità sui controlli, le stesse 16 varianti. C1 da 0,158 a 0,328, sempre 0 su 134. C2 da 0,079 a 0,244, 0 su 134 nelle 12 varianti con finestra fino a 2.500, e 7 o 9 su 134 nelle 4 a W = 3.360, dove quindi il criterio non passa. Massimo a kappa 1,0 in tutte e 32.
- Gli scorrimenti vicini sono quasi la stessa prova (correlazione 0,98 fra scorrimenti adiacenti), quindi "0 su 134" vale molte meno di 134 prove. La distanza del valore vero dall'insieme degli scorrimenti è 5,9 deviazioni sulla linea vera (media meno 0,010, deviazione 0,046), 3,3 su C1 (media 0,073, deviazione 0,039) e 3,9 su C2 (media 0,061, deviazione 0,035). Sulle linee di controllo la luminosità di lato resta correlata con la mappa anche spostata lungo la linea, in media per 0,06-0,07 (`esiti/ADDENDUM_DOPO5_K3360.json`, A14, conto aggiunto dopo).
- Il controllo a 200 colonne è pulito sulla linea vera, dove la luminosità di lato presa a 200 colonne non somiglia a quella della linea (meno 0,001). Su C1 e C2 le somiglia (0,280 e 0,234), quindi lì vale meno.

## 4. La sua figura X50 del 25 novembre
Confronto non cieco, la figura la conoscevo. È riletta dai colori, 148 posizioni da 0 a 100 m.

| Confronto | rho | scorrimenti uguali o migliori | massimo degli scorrimenti |
|---|---|---|---|
| Nostra mappa (F1, 2 componenti, W = 1.990) contro la sua | +0,604 | 0 su 133 | +0,126 |
| Nostra, solo range | +0,618 | 0 su 133 | +0,127 |
| Nostra, W = 1.300 | +0,555 | 0 su 133 | +0,113 |
| Nostra, W = 2.500 | +0,599 | 0 su 133 | +0,102 |
| Nostra, W = 3.360 | +0,446 | 0 su 133 | +0,083 |
| Nostra con i fianchi F3 | +0,369 | 0 su 133 | +0,154 |
| Nostra a coppie mescolate | +0,081 | | |
| Nostra a K = 295, W = 175 | +0,156 | 0 su 133 | +0,104 |
| Sua figura contro la luminosità di lato, kappa 1 | +0,218 | 0 su 133 | +0,090 |
| Sua figura contro la luminosità di lato, kappa 1,1 (massimo) | +0,237 | 0 su 133 | +0,112 |
| Sua figura contro l'ampiezza 200 colonne più in qua, kappa 1 | meno 0,046 | | |

- Con K = 3.360, W = 1.990 e i fianchi F1 la nostra mappa e la sua figura hanno un disegno simile. Con K = 295 no. Con i fianchi F3 molto meno. Quindi banco e finestra scelti da me stanno vicini a quelli che ha usato lui. La riga delle coppie mescolate è in `esiti/ADDENDUM_DOPO5_K3360.json` (A10), quella a K = 295 in `esiti/STATISTICHE_K295.json`.
- Sui fianchi la somiglianza dice poco. F1 0,604, F1m 0,604, F0 (nessuna correzione) 0,554, F2 0,509, F3 0,369. F1 è la mia lettura di quello che ha scritto a Dan per un'altra linea della stessa ripresa, la "minus 11 line", con 10 riquadri per lato a 5 m, distanti 8 m fra loro. Sulla sua linea li ho distribuiti da P0 a P148, cioè ogni 16,4 m.
- La somiglianza non si ripete su dati indipendenti. La sua figura contro la nostra mappa del banco a più 19.750 Hz dà 0,065, contro quella a meno 19.750 Hz 0,148, contro C1 0,019, contro C2 0,049, contro il rumore meno 0,046 (A10, conto aggiunto dopo). Lo 0,60 dice che rifacciamo il suo calcolo sugli stessi campioni. Non dice che il disegno sia una proprietà del terreno.
- Distanza dello 0,604 dall'insieme degli scorrimenti, 13,1 deviazioni (media meno 0,009, deviazione 0,047).
- Esplorativa, aggiunta dopo (`prog/scala_contro_sua.py`). La somiglianza è massima se le nostre quote si moltiplicano per 0,99 (rho 0,611). A 0,95 scende a 0,481, a 1,05 a 0,429. Spostando la mappa di 1 m in quota scende a 0,590 e 0,561, di 2 posizioni lungo la linea a 0,409 e 0,280. Su questa figura, che il 26 novembre avevo annotato come il suo fuoco nuovo "range only", il suo fuoco e il nostro danno quindi la stessa scala, 1 pixel di azimut per 0,1003 m di quota, per quanto riesco a leggere il suo asse.

## 5. Le 5 previsioni scritte prima del tracking (`PREVISIONE_L.md`)
| | Previsione | Risultato | Esito |
|---|---|---|---|
| 1 | A K = 3.360 ogni mappa segue la propria luminosità di lato più di quella delle altre 2 linee | linea vera 0,264 contro meno 0,037 e 0,020. C1 0,202 contro 0,020 e meno 0,066. C2 0,199 contro 0,034 e meno 0,009 | tenuta |
| 2 | Sul 5% di celle indicate dall'ampiezza la mappa normalizzata ha media almeno 0,60 e meno del 5% degli scorrimenti fa uguale o meglio | K = 3.360, media 0,693, 0 scorrimenti su 134 (il migliore 0,593). K = 295, media 0,573, 23 scorrimenti su 134 | tenuta a K = 3.360, mancata a K = 295 |
| 3 | In almeno 3 delle 4 macchie la media è almeno 0,60 | P34-51 0,581. P66-77 0,819. P127-138 0,507. P138-146 0,764 | mancata, 2 su 4 |
| 4 | A K = 3.360 colonna P131-143 con al massimo 20 finestre su 136 uguali o migliori, la migliore parte fra P120 e P134. A K = 295 al massimo 14 su 136 | K = 3.360, 5 su 136 e la migliore parte da P134. K = 295, 97 su 136 | tenuta a K = 3.360, mancata a K = 295 |
| 5 | A K = 3.360 sagoma A non riconosciuta. A K = 295 può esserlo nella quota | non riconosciuta in tutti e 2 i casi | tenuta |

- Il testo della previsione 2 non diceva il banco, quindi la leggo su tutti e 2.
- Sulle 2 linee di controllo, a K = 3.360, il 5% di celle indicate dall'ampiezza dà 0,618 (C1) e 0,644 (C2), 0 scorrimenti su 134.
- La macchia mancata più importante è P127-138 fra 15,8 e 42,8 m, vicino al pozzo. Lì la mappa è a 0,507, cioè nella media.

## 6. Sensibilità, per intero
Tutte le righe stanno in `esiti/TABELLE_K3360.md` sezione 2 e in `esiti/TABELLE_K295.md` sezione 2.

### K = 3.360, linea vera, sagoma A
- 80 varianti (5 disposizioni dei fianchi, 2 scelte di componenti, 4 finestre, 2 filtri). 20 sono vuote per costruzione, perché con la sola componente in range il rapporto b/a vale zero e la soglia a 0,10 spegne tutto.
- Delle 60 che restano 1 riconosce la sagoma. **F3, 2 componenti, W = 1.990, filtri aperti, 4 su 230 nella quota** (180 su 230 a posizione libera, colonna 35 su 136).
- Le altre varianti con F3. Solo range a W = 1.990, 7 su 230. W = 1.300, 26 su 230. W = 2.500, 62 su 230. W = 3.360, 98 su 230. Con la soglia b/a a W = 1.990, 17 su 230.
- Sagoma B sulle stesse 60 varianti, riconosciuta in 2, F3 a W = 2.500 con i filtri aperti (5 su 230) e con la soglia b/a (3 su 230). Sagoma C in nessuna.
- Convenzione delle celle. Il codice sigillato prende le celle di 0,5 m col centro dentro l'intervallo di quota del livello, e il protocollo non lo diceva. Prendendo le celle che toccano l'intervallo la mappa che decide fa 59 su 230 invece di 57, e la variante F3 fa 7 su 230 invece di 4, cioè non passa (`esiti/ADDENDUM_DOPO5_K3360.json`, A13, conto aggiunto dopo).
- Con F1, F1m, F2 e F0 la quota va da 23 su 230 (F2, W = 1.300, con la soglia b/a) a 187 su 230. Nessuna riconosciuta.
- Mappa primaria senza normalizzazione. A 100 su 230, B 11 su 230, C 96 su 230, a posizione libera 230, 183 e 230 su 230.
- Esplorativa sulla scala. Moltiplicando le quote della sagoma per un fattore fra 0,5 e 1,3 la colonna P131-143 resta la migliore posizione della linea o quasi (da 0 a 4 posizioni su 125 fanno uguale o meglio). Il tratto resta il migliore anche con le quote spostate, quindi lo distingue il posto e non le 3 quote. Il profilo in quota è nella sezione 7.8.

### K = 295, finestra 175
- Linea vera, mappa primaria. Colonna 97 su 136, quota 90 su 230, posizione libera 43 su 230. Non riconosciuta.
- La sola ampiezza riconosce la sagoma A nella quota (0 su 230), come scritto nella previsione. La mappa no.
- Luminosità di lato. Con F1 rho 0,078 e 11 scorrimenti su 134 uguali o migliori, quindi a K = 295 con i fianchi F1 la mia lettura non passa il criterio. Con F3 rho 0,219 e 0 su 134.
- Varianti che riconoscono la sagoma A sulla linea vera, 7 su 30 non vuote, tutte con 5 su 230, cioè appena sotto la soglia. 5 hanno la soglia b/a.
- Con una finestra di 175 coppie la quota è lisciata su circa 60 m, e la mappa è fatta di strisce verticali (`fig/linea_manu_K295_it.png`). Questo banco non può dire niente sulle quote, in nessuno dei 2 sensi.

## 7. Controlli aggiunti dopo aver visto i risultati
Non stanno nel protocollo e non cambiano l'esito della sezione 2. Programmi `prog/addendum_dopo.py`, `prog/addendum_dopo2.py`, `prog/addendum_dopo4.py`, `prog/addendum_dopo5.py`, `prog/forme_fuoco.py`, `prog/L_per_banco.py`, numeri in `esiti/ADDENDUM_DOPO*.json` e `esiti/L_PER_BANCO_K3360.json`.

### 7.1 Dove scatta il criterio della sagoma, su tutte le serie
Statistica della quota e della quota a posizione libera, filtri aperti, 40 varianti per serie (fianchi, componenti, finestra).

| Serie, K = 3.360 | sagoma A | sagoma B | sagoma C |
|---|---|---|---|
| Linea vera | 1 su 40 | 1 su 40 | 0 su 40 |
| Coppie mescolate | 0 su 40 | 0 su 40 | 0 su 40 |
| Rumore | 0 su 40 | 0 su 40 | 0 su 40 |
| Banco a più 19.750 Hz | 0 su 40 | 0 su 40 | 0 su 40 |
| Banco a meno 19.750 Hz | 12 su 40 | 2 su 40 | 8 su 40 |
| Controllo C1 | 0 su 40 | 0 su 40 | 0 su 40 |
| Controllo C2 | 9 su 40 | 17 su 40 | 13 su 40 |
| Totale | 22 su 280 | 20 su 280 | 21 su 280 |

- Il totale è l'8%, 7% e 8%. Le 40 varianti di una serie sono quasi la stessa mappa (F1 contro F1m 0,973, contro F0 0,904, contro F2 0,819, contro F3 0,583), quindi i 22 casi non sono 22 prove. Stanno in 3 serie su 7.
- La taratura fatta prima del sigillo (16 falsi su 200) era su rumore lisciato, che non ha la tessitura delle mappe vere, e il suo programma non era stato salvato. L'ho ripreso dal registro di lavoro (`prog/taratura_prima_del_sigillo.py`, fuori dal sigillo) e rilanciato. I numeri tornano, 16 su 200, 30 su 30 e 28 su 30 (`esiti/log_taratura_rifatta.txt`). La taratura sulla tessitura vera è nella 7.10.
- Il criterio scatta sulla linea di controllo C2 più spesso che sulla linea vera. Per la C2 la previsione sigillata diceva già che la sola ampiezza riconosce la sagoma B (0 su 230) e la C (4 su 230). L'ampiezza però non basta a spiegarli. Nelle 9 varianti che riconoscono la sagoma A il residuo tolta la luminosità di lato resta a 0, 0, 0, 0, 5, 3, 4, 5 e 4 su 230. In quelle 9 il livello 1 vale fra 0,73 e 0,79, il livello 2 fra 0,40 e 0,53 e il livello 3 fra 0,53 e 0,72.
- Sulla linea vera scatta in 1 dei 3 banchi (quello a meno 19.750 Hz) e non negli altri 2. Le 12 varianti sono 6 con i fianchi F3, 4 con F0 e 2 con F2. Con F1 e F1m, la mia lettura dei suoi fianchi, quel banco non passa in nessuna delle 16 varianti (28 e 29 su 230 a W = 1.990).
- In quel banco con F3 a W = 1.990 i 3 livelli sono tutti alti (0,748, 0,698 e 0,671), la quota è 0 su 230 e resta 0 su 230 tolta la luminosità di lato. La luminosità di lato ricalcolata sulla sola fetta di quel banco non riconosce la sagoma (64 su 230). A posizione libera fa 191 su 230. Questo gruppo non so spiegarlo con l'ampiezza, ed è il dato più a favore della sua lettura in tutta la prova. Le 6 mappe (3 banchi, fianchi F1 e F3) sono in `fig/tre_fette_K3360_it.png`.
- A K = 295 la stessa griglia dà 2 su 20 sulla linea vera, 9 su 20 sul rumore, 3 su 20 su C1 e 3 su 20 su C2. Totale 17 su 100.

### 7.2 La variante F3 guardata a fondo
| | F1 (decide) | F3 |
|---|---|---|
| Livello 1, P137-143 fra 5,3 e 8,2 m, valore medio normalizzato | 0,829 | 0,909 |
| Livello 2, P134-143 fra 19,3 e 22,1 m | 0,626 | 0,625 |
| Livello 3, P131-143 fra 28,2 e 33,5 m | 0,504 | 0,395 |
| Quota del solo livello 1 | 20 su 230 | 4 su 230 |
| Quota del solo livello 2 | 104 su 230 | 43 su 230 |
| Quota del solo livello 3 | 157 su 230 | 182 su 230 |
| Sagoma A, coppie mescolate | 164 su 230 | 177 su 230 |
| Sagoma A, rumore | 136 su 230 | 165 su 230 |
| Sagoma A, banco a più 19.750 Hz | 95 su 230 | 145 su 230 |
| Sagoma A, banco a meno 19.750 Hz | 28 su 230 | 0 su 230 |
| Sagoma A, C1 | 95 su 230 | 99 su 230 |
| Sagoma A, C2 | 25 su 230 | 51 su 230 |
| Sagoma A, tolta la luminosità di lato | 53 su 230 | 3 su 230 |

- Con F3 passa il livello 1 da solo. Il livello 3 è sotto la media.
- La sola ampiezza mette il livello 1 a 0,886, il livello 2 a 0,592 e il livello 3 a 0,694 (valori medi della luminosità di lato normalizzata).
- Applicando a F3 la regola sigillata. Punto 1 vero (4 su 230). Punto 2 falso, perché nel banco a più 19.750 Hz fa uguale o meglio il 63% dei confronti. Punto 3 vero (resta a 3 su 230 tolta la luminosità di lato, e la sola ampiezza non la riconosce). Esito "la sagoma non si ripete nelle 2 metà".
- F3 era la disposizione del 1 dicembre, con fianchi a 40 pixel di azimut da ogni posizione. I riquadri sono larghi 128 pixel, quindi fianchi e centro si sovrappongono per circa 2 terzi.

### 7.3 Posizione lungo la linea
Sagoma alle quote nominali, al suo posto contro le altre 125 posizioni lungo la linea (escluse le 6 più vicine per lato).

| | sagoma A | sagoma B | sagoma C |
|---|---|---|---|
| Linea vera, F1 | 0 su 125 | 5 su 125 | 0 su 125 |
| Linea vera, F3 | 2 su 125 | 37 su 125 | 13 su 125 |
| Coppie mescolate | 66 su 125 | 26 su 125 | 48 su 125 |
| Rumore | 50 su 125 | 2 su 125 | 53 su 125 |
| Banco a più 19.750 Hz | 11 su 125 | 0 su 125 | 7 su 125 |
| Banco a meno 19.750 Hz | 33 su 125 | 79 su 125 | 76 su 125 |
| Controllo C1 | 27 su 125 | 51 su 125 | 41 su 125 |
| Controllo C2 | 3 su 125 | 0 su 125 | 0 su 125 |
| Sola ampiezza, linea vera | 8 su 125 | 10 su 125 | 9 su 125 |
| Sola ampiezza, C1 | 0 su 125 | 0 su 125 | 0 su 125 |
| Sola ampiezza, C2 | 0 su 125 | 1 su 125 | 0 su 125 |
| Linea vera, tolta la luminosità di lato | 9 su 125 | | |
| Sua figura 07, valori letti | 13 su 125 | 4 su 125 | 16 su 125 |

- Sulla linea vera il tratto P131-143 è la posizione migliore della linea per la sagoma A. È fra le migliori anche sulla linea di controllo C2, 85 m più a nord, dove non conosco nessun pozzo (3, 0 e 0 su 125).
- Le 3 linee hanno gli stessi pixel di range. Il loro estremo est è la parte più luminosa nell'ampiezza su tutte e 3 (sola ampiezza 8, 0 e 0 su 125).

### 7.4 Solo la struttura in quota
Tolta a ogni posizione la sua mediana lungo la quota, resta la struttura in quota dentro ogni colonna.
- Linea vera contro la luminosità di lato, rho 0,226 a kappa 1 (0 scorrimenti su 134, il migliore 0,059), 0,133 a kappa 0,9, 0,182 a 1,1, 0,013 a 0,5, meno 0,044 a 2,0. Con l'ampiezza 200 colonne più in qua meno 0,011.
- C1 0,186 e C2 0,192, 0 scorrimenti su 134.
- Nostra mappa contro la sua figura 0,502 (0 su 133, il migliore 0,045). Sul solo tratto P125-147 0,672, e 0,525 tolta la mediana.
- La correlazione non viene quindi dalle colonne più o meno accese nel loro insieme.

### 7.5 La luminosità di lato sulla fetta di spettro di ogni banco
La luminosità di lato del protocollo usa l'immagine a banda intera. Qui è ricalcolata sull'immagine formata dalla sola fetta di 5.133 Hz che ogni banco usa.

| Mappa del banco | fetta a 0 Hz | fetta a più 19.750 | fetta a meno 19.750 | banda intera | scorrimenti con la propria fetta | kappa del massimo |
|---|---|---|---|---|---|---|
| Centrato a 0 Hz | +0,297 | +0,263 | +0,246 | +0,264 | 0 su 134 | 1,0 |
| A più 19.750 Hz | +0,199 | +0,207 | +0,184 | +0,195 | 0 su 134 | 1,0 |
| A meno 19.750 Hz | +0,278 | +0,264 | +0,271 | +0,273 | 0 su 134 | 1,0 |

- Le 3 fette danno quasi la stessa luminosità di lato (rho fra 0,93 e 0,94 con la banda intera), quindi la diagonale non si distingue. Questo controllo non dice se i riflettori si vedono in modo diverso da un banco all'altro.
- Dice un'altra cosa. Le mappe dei 2 banchi laterali vengono da dati che il banco centrale non usa, e seguono la luminosità di lato allo stesso modo (0,207 e 0,271, 0 scorrimenti su 134, massimo a kappa 1,0).
- Sulle linee di controllo la fetta a 0 Hz dà 0,214 (C1) e 0,213 (C2), 0 su 134.

### 7.6 Quanta parte della somiglianza con la sua figura passa dalla luminosità di lato
Correlazione fra la nostra mappa e la sua figura 0,604. Tenendo ferma la luminosità di lato resta 0,583. Quello che le 2 mappe hanno in comune è quasi tutto fuori dal mio modello dell'ampiezza. Sono calcolate dalla stessa immagine con lo stesso procedimento, quindi condividono anche il rumore.

### 7.7 Il riflettore vicino al pozzo
`prog/riflettori_vicini.py`, `fig/riflettori_tratto_est.png`. Nel riquadro attorno al tratto est della linea il punto più luminoso sta ad azimut 40.475 e range 13.412, 16,8 dB sopra il fondo. Ha lo stesso range di P141,7 e sta 124 pixel di azimut più a sud, cioè 8,1 m al suolo. Con la scala del fuoco cade a 12,4 m di quota apparente. Non so che oggetto sia.

### 7.8 Profilo in quota del tratto sopra il pozzo
Media della mappa normalizzata (F1, 2 componenti, W = 1.990, filtri aperti) per fasce di 5 m, e lo stesso per la sola ampiezza. `prog/addendum_dopo4.py`, `esiti/ADDENDUM_DOPO4_K3360.json`.

| Fascia (m) | 0-5 | 5-10 | 10-15 | 15-20 | 20-25 | 25-30 | 30-35 | 35-40 | 40-45 | 45-50 |
|---|---|---|---|---|---|---|---|---|---|---|
| Linea vera, mappa, P137-143 | 0,853 | 0,799 | 0,752 | 0,549 | 0,546 | 0,447 | 0,524 | 0,644 | 0,566 | 0,366 |
| Linea vera, sola ampiezza, P137-143 | 0,837 | 0,916 | 0,971 | 0,728 | 0,353 | 0,344 | 0,572 | 0,776 | 0,728 | 0,456 |
| Linea vera, mappa, P131-143 | 0,691 | 0,753 | 0,641 | 0,601 | 0,578 | 0,507 | 0,561 | 0,685 | 0,552 | 0,531 |
| Linea vera, sola ampiezza, P131-143 | 0,799 | 0,842 | 0,888 | 0,811 | 0,616 | 0,616 | 0,734 | 0,761 | 0,801 | 0,589 |
| C1, mappa, P131-143 | 0,571 | 0,505 | 0,632 | 0,698 | 0,652 | 0,500 | 0,517 | 0,511 | 0,417 | 0,610 |
| C1, sola ampiezza, P131-143 | 0,596 | 0,891 | 0,892 | 0,828 | 0,678 | 0,570 | 0,819 | 0,911 | 0,905 | 0,625 |
| C2, mappa, P131-143 | 0,598 | 0,604 | 0,624 | 0,613 | 0,520 | 0,551 | 0,788 | 0,648 | 0,379 | 0,488 |
| C2, sola ampiezza, P131-143 | 0,369 | 0,668 | 0,917 | 0,931 | 0,947 | 0,869 | 0,687 | 0,657 | 0,831 | 0,733 |

- Sulla linea vera, sopra P137-143, la mappa è accesa dalla superficie fino a 15 m (da 0,75 a 0,85) e sotto scende a 0,55. Il livello 1 (fra 5,3 e 8,2 m) sta dentro questa fascia. La sola ampiezza prevede sulle stesse celle una fascia accesa da 0 a 15 m (da 0,84 a 0,97).
- Fra 25 e 30 m il tratto P131-143 è a 0,507, cioè nella media, e risale a 0,685 fra 35 e 40 m.
- Sulla linea vera il profilo in quota della mappa sul tratto segue quello della sola ampiezza. Spearman fra i 2 profili sulle 20 fasce da 0 a 100 m, 0,74 su P131-143 e 0,58 su P137-143. Sulle linee di controllo no, 0,28 e 0,04 su C1, 0,24 e 0,40 su C2. Sono 20 fasce non indipendenti, quindi vale come indicazione.
- Su C1 e su C2 la sola ampiezza è alta sullo stesso tratto fra 5 e 45 m (da 0,57 a 0,95) e la mappa resta fra 0,38 e 0,79.

### 7.9 Quanto si ripete la mappa su dati indipendenti
I 3 banchi usano fette di spettro che non si sovrappongono. Mappe con F1, 2 componenti, W = 1.990, filtri aperti, celle da 8 m in giù. `prog/addendum_dopo5.py`, `esiti/ADDENDUM_DOPO5_K3360.json` (A9, A10).

| Coppia di mappe | rho | tenendo ferma la luminosità di lato | scorrimenti uguali o migliori | massimo degli scorrimenti |
|---|---|---|---|---|
| Banco a 0 Hz e banco a più 19.750 Hz | +0,097 | +0,048 | 0 su 134 | +0,083 |
| Banco a 0 Hz e banco a meno 19.750 Hz | +0,171 | +0,107 | 0 su 134 | +0,122 |
| Banco a più 19.750 e banco a meno 19.750 Hz | +0,121 | +0,072 | 0 su 134 | +0,119 |
| Banco a 0 Hz e rumore | meno 0,053 | meno 0,049 | | |
| Banco a 0 Hz e coppie mescolate | +0,064 | +0,068 | | |
| Sua figura e nostro banco a 0 Hz | +0,604 | +0,583 | 0 su 133 | +0,126 |
| Sua figura e nostro banco a più 19.750 Hz | +0,065 | | | |
| Sua figura e nostro banco a meno 19.750 Hz | +0,148 | | | |

- Ogni mappa segue la luminosità di lato (0,264, 0,195 e 0,273 con quella a banda intera) più di quanto somigli alla mappa di un'altra fetta dello stesso spettro (da 0,10 a 0,17).
- Il disegno di una mappa è quindi in gran parte legato alla fetta di dati usata. La parte che si ripete è piccola, e tenendo ferma la luminosità di lato si dimezza circa.
- La sua figura si comporta come la nostra mappa del banco centrale, 0,60 con quella, 0,07 e 0,15 con le altre 2.

### 7.10 Dove scatta la statistica della quota lungo la linea
La sagoma A spostata in ognuna delle 137 posizioni possibili della linea, e per ognuna la stessa statistica della quota (meno del 2,5% delle traslazioni in quota uguali o migliori). La posizione è quella iniziale del livello 3, che al posto del pozzo è P131. F1 o F3, 2 componenti, W = 1.990, filtri aperti. `esiti/ADDENDUM_DOPO5_K3360.json` (A11).

| Mappa | posizioni in cui scatta | dove | con 0 su 230 |
|---|---|---|---|
| Linea vera, F1 (decide) | 3 su 137 | P87-89 | nessuna |
| Linea vera, F3 | 8 su 137 | P7-12, P127, P131 | P8-11 |
| Banco a più 19.750 Hz, F1 | 14 su 137 | P5-10, P20-27 | P6-9, P22-23 |
| Banco a più 19.750 Hz, F3 | 16 su 137 | fra P6 e P34 | P11, P23-24, P31-33 |
| Banco a meno 19.750 Hz, F1 | 12 su 137 | P110-111, P119-128 | P119-127 |
| Banco a meno 19.750 Hz, F3 | 19 su 137 | P89-92, P118-132 | P89, P91, P123-125, P128-132 |
| Rumore, F1 | 9 su 137 | P33-35, P77-82 | P35, P77-80 |
| Controllo C1, F1 | 5 su 137 | P85-87, P115, P117 | nessuna |
| Controllo C2, F1 | 1 su 137 | P136 | nessuna |
| Controllo C2, F3 | 0 su 137 | | |

- In quasi tutte le mappe, rumore compreso, c'è qualche tratto dove la statistica scatta, dall'1% al 14% delle posizioni contro il 2,5% nominale. Sono tratti di posizioni vicine, perché la sagoma è larga 13 posizioni.
- Sulla mappa che decide scatta a P87-89 e non sul pozzo.
- Nel banco a meno 19.750 Hz scatta subito a ovest del pozzo, a P119-128 con F1 e a P118-132 con F3, che arriva alla posizione nominale. Il 25 novembre Seyfzadeh aveva scritto che nel suo esperimento a K = 295 "the signal breadth of the candidate is about P110-127". È una coincidenza letta dopo, fra molte combinazioni, e va detta.
- Negli altri 2 banchi scatta lontano dal pozzo, a P5-27 in quello a più 19.750 Hz e a P7-12 in quello centrale con F3.

### 7.11 Le forme del numero d'onda
Il fuoco è il nostro, lineare nel numero della coppia. Il codice sigillato del 1 dicembre contiene altre 4 forme variabili nel tempo (tempo d'orbita, per look, per look dal bordo della scena, quella della versione 1.9). Rispetto al lineare hanno una scala fra 0,9984 e 0,9985 e, dentro una finestra da 1.990 coppie, tolta una retta si scostano al massimo di 0,0045 radianti a 30 m di quota e di 0,015 a 100 m (`prog/forme_fuoco.py`, `esiti/FORME_FUOCO_K3360.json`). Queste 4 forme danno quindi le nostre quote entro lo 0,2%. Se la sua ha un'altra forma questa prova non la copre.

## 8. Cosa si può dire e cosa no
Si può dire.
- Con i valori della sua scansione 3, la mia lettura dei fianchi che ha descritto a Dan per un'altra linea e i filtri aperti, la nostra mappa ha un disegno simile a quello della sua figura X50 (0,60) sugli stessi dati. Senza correzione dei fianchi è 0,55.
- Su quella mappa i 3 livelli come li ha disegnati non si distinguono dalle altre quote della stessa colonna (57 traslazioni su 230 uguali o migliori).
- A K = 3.360 il tratto sopra il pozzo è fra i più accesi della linea nei primi 35 m (5 finestre su 136), e la sola ampiezza dell'immagine lo prevedeva (9 su 136). Sulle 2 linee di controllo lo stesso tratto è 13 su 136 a 85 m e 33 su 136 a 138 m.
- A K = 3.360 la mappa segue la luminosità di lato dell'immagine sulla linea vera, sulle 2 linee di controllo e su 3 fette disgiunte dello spettro, con il massimo a kappa 1,0. Lo fa anche la sua figura, con il massimo a kappa 1,1.
- Con i nostri fianchi del 1 dicembre la statistica della quota passa in 1 variante sulla linea vera, per il livello 1 da solo, e con l'altra convenzione delle celle non passa. Nel banco a meno 19.750 Hz con gli stessi fianchi passa con tutti e 3 i livelli alti (0 su 230) e resta tolta la luminosità di lato. Nel banco a più 19.750 Hz non passa (145 su 230). Con F1 e F1m non passa in nessuno dei 3 banchi.
- La stessa statistica scatta in tratti di quasi tutte le mappe, rumore e linee di controllo compresi (7.10).

Non si può dire.
- Che la mappa sia tutta fatta dai riflettori di lato. La parte che so attribuire è circa il 7%, e il resto in gran parte cambia da una fetta di spettro all'altra.
- Che il disegno comune con la sua figura sia una proprietà del terreno. Sulle 2 fette laterali dello spettro la somiglianza scende a 0,07 e 0,15.
- Che dove l'ampiezza è alta la mappa si accenda sempre. Su C1 l'ampiezza mette il tratto P131-143 quasi in cima (1 finestra su 136) e la mappa no (33 su 136), e sulla linea vera mancano 2 macchie previste su 4.
- Che a K = 295 valga lo stesso. Con i fianchi F1 la correlazione con la luminosità di lato è 0,078 (11 scorrimenti su 134), la colonna è 97 su 136 e le previsioni 2 e 4 sono mancate.
- Che sotto non ci sia niente. La prova dice che la nostra replica del procedimento di base non mostra i 3 livelli dove sono disegnati.
- Che i valori usati siano i suoi. K, finestra e fianchi della figura X50 non li ha dati, e 0,60 non è 1.
- Che il fuoco sia il suo. È il nostro, lineare nel numero della coppia. Le altre 4 forme che abbiamo nel codice gli stanno entro lo 0,2%, ma se il suo ha un'altra forma, e non solo un'altra scala, questa prova non lo riproduce (7.11).
- Che C1 e C2 siano la sua linea di controllo, né che sotto C2 non ci sia nessun vuoto.
- Perché nel banco a meno 19.750 Hz la sagoma passa in 12 varianti su 40, con i 3 livelli tutti alti quando i fianchi sono F3, e negli altri 2 banchi in 0 e in 1.

## 9. File
- `PROTOCOLLO.md`, `PREVISIONE_L.md`, `SIGILLO_1.sha256`, `SIGILLO_2.sha256` e le 2 ore UTC.
- `tracking/` spostamenti grezzi e rapporti. `mappe/` le 380 mappe. `esiti/` tabelle e numeri.
- `fig/linea_manu_K3360_it.png` e `_en.png`, `fig/normalizzate_K3360_*.png`, `fig/controlli_K3360_*.png`, le stesse a K = 295, `fig/riflettori_tratto_est.png`, `fig/tre_fette_K3360_*.png` (aggiunta dopo, `prog/figura_fette.py`).
- `prog/addendum_dopo5.py` e `prog/forme_fuoco.py` rifanno con il codice della prova i conti chiesti dal revisore avversario. `prog/taratura_prima_del_sigillo.py` è la taratura fatta prima del sigillo, ripresa dal registro di lavoro.
- `ESITO.v1_prima_dei_revisori.md` e `ESITO.v2_prima_delle_correzioni_del_revisore.md` le versioni precedenti di questo file.
- `vettori/` spostamenti grezzi di 6 posizioni (P0, P74, P131, P137, P142, P148), la correzione C(k) dei fianchi F1 e i pixel di tutti i riquadri, in CSV, per un confronto modulo per modulo.
