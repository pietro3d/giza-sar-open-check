# Addendum C3 | Una fila nuova, a una distanza mai provata, attraverso i filtri in serie

Scritto il 3/12/2026 PRIMA di lanciare qualunque tracking nuovo. Cosa so già (e può avermi orientato):
- Addendum C (sigillato alle 07:45:07 UTC): previsione con criterio «celle accese nella fascia almeno 50% e almeno 2 volte senza fila».
  Fallita. Ma quel criterio fallisce anche alla regolazione larga di A2-bis (71,0% contro 69,9%), dove la fascia c'è: non distingue.
- Analisi C2, fatta DOPO aver visto C (esplorativa, `TABELLE_C2_esplorativa.md`): col criterio di A2-bis (rapporto delle medie del
  punteggio nella fascia attesa ±1,5 m, almeno 2,0 ad ampiezza 30 e 1,3 ad ampiezza 10) la fila x30 a 330 righe supera la soglia in 121
  combinazioni su 270 (136 hanno la fascia vuota con e senza, 13 sotto soglia), quella a 927 righe in 116 (146 vuote, 8 sotto).
  Alla primaria (b/a>0,10, Track 10, P=8, S aperto, settore tutto): 927 righe 5,76; 330 righe 1,89 nella fascia stretta e 4,86 nella
  fascia larga ±5,5 m (il massimo va a 36,75 m, copia del fianco).
Queste letture sono a posteriori. Qui si fissa il criterio e lo si prova su dati che non esistono ancora.

## Prova
Stessa costruzione di A2-bis (`../../42_sette_filtri_20261201/traccia_riflettore.py`, non modificato): 1 punto per colonna di range, fase
casuale per colonna con seme 7, banda limitata come la scena, accanto alla linea piana (61 posizioni), tracking K=3360.
**Distanza nuova: 627 righe di azimut (41,2 m).** Scelta col peso |sin(pi x 1772,85 x d / PRF)|: a 627 righe vale 1,00 (a 330 vale 0,997,
a 927 0,998, a 300 0,07). Ampiezze 30 e 10 volte l'rms. Quota attesa: 627 x 0,10031 = 62,9 m.
Controllo dello strumento: rifaccio anche x30 a 330 righe con lo stesso lanciatore; q deve coincidere con quello salvato il 1/12
(scarto massimo sotto 1e-9 m), altrimenti la prova non vale.
Filtri: `filtri.py` del sigillo dell'addendum A, W=1990, scala lineare, modo aperto. Analisi: `prog/prova_C3.py`, scritto e sigillato
adesso, prima dei tracking.

## Misure
Profilo = media sulle 61 posizioni della mappa filtrata. Fascia stretta: quota attesa ±1,5 m. Fascia larga: ±5,5 m (contiene le 2 copie
dei fianchi a ±4,0 m). Rapporto = media nella fascia con la fila diviso media senza fila (linea piana reale).

## Previsioni
1. **Primaria** (b/a>0,10, Track 10, P=8, S aperto, settore tutto), fila x30: rapporto nella fascia LARGA almeno 2,0.
2. Stessa regolazione, x30: la media nella fascia larga con la fila supera il 95° percentile delle medie della stessa fascia larga
   calcolate sul profilo SENZA fila a tutte le quote (centri da 13,5 a 144,5 m, passo 0,5 m).
3. Sulle 270 combinazioni (b/a, Track, settore, S, P), fila x30: fra quelle in cui la fascia stretta senza fila non è vuota, il
   rapporto nella fascia stretta è almeno 2,0 in almeno l'80% dei casi.
4. Primaria, fila x10: rapporto nella fascia larga almeno 1,3.
Senza previsione (si riporta): rapporto nella fascia stretta alla primaria (a 330 righe era 1,89, a 927 5,76), quota del massimo,
celle accese, conteggi per b/a.

## Come si legge
- 1, 2 e 3 avverate: nella nostra replica la fila di lato passa i filtri in serie a b/a>0,10 e nella gran parte delle regolazioni in cui
  resta qualcosa. Si può scrivere a Seyfzadeh così, dicendo che è la nostra replica e una fila ideale.
- 1 o 2 non avverata: alla regolazione che lui dichiara l'effetto non regge in generale. Glielo si scrive così.
- 3 non avverata con 1 e 2 avverate: l'effetto regge alla sua regolazione ma non nella maggioranza delle altre. Si dice.

## Limiti dichiarati prima
Fila ideale (30 volte l'rms, fase casuale per colonna: con fase uguale il tono scende da 31,6 a 8,7 micron nella prova piccola del 3/12);
terreno aperto, 62 m a nord della linea GCF5-GCF6; nostra traduzione dei suoi filtri; 1 ripresa; il «senza fila» è 1 sola linea.
