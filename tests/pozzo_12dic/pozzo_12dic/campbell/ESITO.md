# Pozzo di Campbell su X50, esito (12/12/2026)

Protocollo sigillato alle 08:47:14 UTC (PROTOCOLLO.md), aggiunta sul passo fine alle 09:01:59 UTC (ADDENDUM.md), eseguiti senza modifiche.
Impostazioni: maschera 850 Hz, B = 2 Hz, leap 1, 1.701 coppie, W 1.300, b/a > 0,30, P = 10, fianchi F1 a 5 m, 61 posizioni a 1 m (P0-P60, 60 m) lungo la vista (azimut 100,21 gradi), centro P30 a riga 12.855, colonna 39.866.
Regola: somma su P25-35 positiva e almeno doppia di P3-13 e di P47-57, massimo di tutta la sezione in P25-35.

| Prova | Controlli (6 parallele, 1 rumore, 10 permutazioni) | Linea sul pozzo |
|---|---|---|
| A, passo 0,01 (primaria), esiti_A_20261212T092957Z | nessuno passa su 17, scritti alle 09:45:08 UTC | esito 0, mappa vuota (somma 0 in tutte le posizioni e quote) |
| G, passo 0,0001 (aggiunta), esiti_G_20261212T094510Z | nessuno passa su 17, scritti alle 10:06:19 UTC | esito 0, mappa vuota |

Con la linea sul pozzo vuota, i controlli che non passano dicono poco. A P = 10 il rumore tiene 32 celle (A) e 143 (G), e tengono celle 3 parallele su 6 (A) e 4 su 6 (G).

Dopo l'esito, fuori protocollo (cartella dopo_esito):
- I vettori ci sono (mediana 0,58 mm). A filtri aperti (G) la somma su P25-35 è 0,13 contro 1,45 a ovest e 5,28 a est, massimo a P52 e 3,25 m. Con P = 10 non resta nessuna cella.
- La stessa catena su 61 posizioni sopra il gruppo del pozzo di Osiride (P105-P165, passo fine) accende 480 celle a P = 10, fra 7,25 e 18,25 m, con il massimo a P141 e 12,75 m (somma su P130-140 1,61, contro 0,10 nel tratto ovest e 0,001 in quello est; lettura completa in dopo_esito/sanita_lettura.txt). La regola di posizione di Campbell lì darebbe esito 0, perché il massimo cade 1 m fuori dalla finestra centrale.
- P30 cade sul bordo ovest della bocca. Il centro della bocca, letto sull'ampiezza, è circa 3,6 m più a est.
- Un'eco della parete a profondità z cadrebbe 1,40 z metri più a ovest lungo la linea, quindi il confronto fra centro e tratto ovest non è neutro.

Limiti: il banco è quello che sul pozzo di Osiride ridà la figura di Seyfzadeh del 4 dicembre. La taratura che lui racconta su Campbell usava un'altra immagine (X33) e altri valori (K 50, W 25, P 3, b/a 0,1), su una linea sua. Lo stato di oggi del pozzo non è documentato (pieno di sabbia nel 1984, El-Sadeek, Twenty-Sixth Dynasty Necropolis at Gizeh, p. 126). Con questa vista il fondo a 16,3 m sarebbe in ombra.

I tasselli della fila r24 dell'immagine vengono dall'archivio aperto ICEYE (38 file, 149 MiB) e non sono nel pacchetto.
