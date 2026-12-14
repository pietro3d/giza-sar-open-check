# Cosa prevede la sola ampiezza dell'immagine per la linea GCF5-GCF6 (3 dicembre 2026)

Scritto dopo il sigillo 1 (18:02:12 UTC) e prima del tracking. Qui dentro non c'è nessuno spostamento misurato.
La luminosità di lato L viene dalla sola ampiezza dell'immagine X50 (`prog/analisi.py L`, file `esiti/L_K3360.npz` e `esiti/L_K295.npz`), i numeri da `prog/previsione_L.py` (`esiti/PREVISIONE_L_K3360.json`, `esiti/PREVISIONE_L_K295.json`, figure `fig/L_K3360.png` e `fig/L_K295.png`).
Tutti i valori sono sulla mappa di L normalizzata per quota, con kappa = 1.

## 1. Banco K = 3.360, finestra 1.990
### Linea vera
- Se la mappa è l'immagine dei riflettori di lato, la zona più accesa dei primi 35 m sta vicino al pozzo. Le finestre da 13 posizioni più luminose partono da P127, P126 e P128 (valori 0,834, 0,821, 0,820). La colonna P131-143 vale 0,758 e ha 9 finestre su 136 uguali o migliori.
- Le 4 macchie più grandi di L fra 0 e 100 m (celle nel 5% più luminoso della propria quota). P34-51 fra 33,2 e 76,2 m. P66-77 fra 72,2 e 97,2 m. P127-138 fra 15,8 e 42,8 m. P138-146 fra 0,2 e 15,2 m.
- La sagoma A sulla sola L non è riconosciuta. Quota 75 su 230, quota a posizione libera 92 su 230. Lo stesso per B (68 e 135) e C (59 e 110).

### Linee di controllo
- C1. Colonna P131-143 con 1 finestra su 136 uguale o migliore. Sagoma A non riconosciuta (59 e 138 su 230), B 39 e 113, C 37 e 107.
- C2. Colonna P131-143 con 5 su 136. Sulla sola L la statistica della quota riconosce la sagoma B (0 su 230) e la C (4 su 230), e la A ci va vicino (14 su 230). Lì sotto il pozzo non c'è. Se la mappa di C2 mostra la sagoma, è la luminosità di lato.

## 2. Banco K = 295, finestra 175
Con questa finestra L è lisciata su 605 pixel di azimut, cioè 60 m di quota apparente.
- Linea vera. La colonna P131-143 è fra le più luminose di tutta la linea nei primi 35 m. 1 sola finestra su 136 fa uguale o meglio, quella che parte da P130. La sola L riconosce la sagoma A nella quota (0 su 230), e la B e la C (5 su 230).
- C1 e C2. Sagome non riconosciute.
- Nota non cieca. Nella sua figura X50 del 25 novembre la colonna P131-143 è la finestra più luminosa fra 0 e 35 m, e la P130-142 la batte di poco (`../35_risposta_seyfzadeh_20261126/ESITO.md`). È la stessa colonna che la sola ampiezza mette in cima con questo banco. Il confronto in numeri fra la sua figura e L è già nel codice sigillato (`analisi.py statistiche`, voce `figura07`).

## 3. Previsioni che metto alla prova (mappa della linea vera, fianchi F1, 2 componenti, filtri aperti)
Si verificano con `prog/verifica_previsione.py`, sigillato con questo file.
1. **Matrice.** La mappa di ogni linea è correlata con la propria L più che con la L delle altre 2 linee. Vale per tutte e 3 le linee a K = 3.360.
2. **Celle indicate dall'ampiezza.** Sul 5% di celle che L indica come più luminose da 8 m in giù, la mappa normalizzata della linea vera ha media almeno 0,60 (a caso 0,50), e meno del 5% degli scorrimenti della maschera lungo la linea fa uguale o meglio.
3. **Macchie.** In almeno 3 delle 4 macchie della linea vera elencate sopra la mappa normalizzata ha media almeno 0,60.
4. **Colonna.** A K = 3.360 la colonna P131-143 ha al massimo 20 finestre su 136 uguali o migliori, e la finestra migliore parte fra P120 e P134. A K = 295 al massimo 14 su 136.
5. **Sagoma.** A K = 3.360 la sagoma A non è riconosciuta sulla linea vera (già scritto nel protocollo). A K = 295 può esserlo nella quota, perché la riconosce già la sola ampiezza. In quel caso vale il punto 3 della regola di lettura.

Le previsioni 2 e 3 sono le più esposte. La correlazione attesa è fra 0,10 e 0,40, quindi una macchia può mancare.
