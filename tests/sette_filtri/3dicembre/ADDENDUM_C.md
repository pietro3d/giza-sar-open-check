# Addendum C | La fila piantata passa i 7 filtri in serie?

Scritto il 3/12/2026 PRIMA di guardare qualunque mappa filtrata dei tracking con riflettore. Fin qui la fila piantata (A2-bis) è
stata misurata solo alla regolazione più larga: W=1990, b/a>0,10, Track 1, P=1, S aperto, modo aperto, settore tutto.
Seyfzadeh, 3/12/2026: «The gates should be able to kill all signal in most scenes». Domanda: i suoi filtri in serie tolgono la
fascia prodotta da un riflettore fermo di lato?

## Dati (nessun tracking nuovo)
Tracking K=3360 già salvati in `../42_sette_filtri_20261201/tracking/`: piana reale (senza riflettore), riflettore x30 e x10 a
330 righe, x30 a 927 righe. Stesso fit e stessi filtri di `filtri.py` (versione del sigillo dell'addendum A), W=1990, scala lineare.

## Misure
Per ogni combinazione (b/a, Track, settore, S, P) a W=1990, modo aperto, sulla linea piana di 61 posizioni:
- media del punteggio nella fascia attesa ±1,5 m (33,1 m per 330 righe, 93,0 m per 927), con e senza riflettore, e rapporto;
- frazione delle celle accese nella fascia (posizioni x quote), con e senza;
- quota del massimo del profilo medio per z ≥ 8 m.

## Previsioni
1. **Regolazione primaria** (b/a>0,10, Track 10, P=8, S aperto, settore tutto), riflettore x30 a 330 righe: la fascia resta.
   Criterio: celle accese nella fascia almeno 50% e almeno 2 volte la frazione senza riflettore; massimo del profilo entro 33,1 ± 2 m.
2. Stessa regolazione, x30 a 927 righe: stessa cosa a 93,0 m.
3. Stessa regolazione, x10 a 330 righe: frazione accesa nella fascia maggiore che senza riflettore (senza soglia).
4. Con filtri più stretti (b/a>0,30 oppure Track 50) non faccio previsioni: si riporta la tabella intera.
Se alla primaria la fascia non c'è (meno del 50% o meno di 2 volte), i filtri in serie tolgono questo artefatto nella nostra
replica e va scritto a Seyfzadeh così.

## Limiti dichiarati prima
Fila ideale (1 punto per colonna, fase casuale per colonna, 30 volte l'rms); linea su terreno aperto, 62 m a nord della sua
linea; nostra replica dei filtri, non il suo codice.
