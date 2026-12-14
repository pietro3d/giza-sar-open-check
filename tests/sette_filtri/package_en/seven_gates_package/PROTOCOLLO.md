# Protocollo | ICEYE X50, banco lungo K=3360 e i 7 filtri di Seyfzadeh

Scritto il 1/12/2026 prima di eseguire qualunque fit sulle 3.360 coppie. Il tracking (misura degli spostamenti) è partito mentre
scrivevo: non contiene scelte oltre al banco descritto qui sotto e nessun suo risultato è stato guardato.

## Perché questa prova
Il 30/11/2026 Seyfzadeh ha elencato in pubblico i 7 filtri («gates») che usa prima della messa a fuoco in profondità e ci ha
invitato a provarli su un intervallo di valori: lunghezza della finestra W, modo M, rapporto b/a, stessa partenza S, Track T,
settore di sotto-apertura, sostegno dei pixel vicini P (testo in `../41_filo_seyfzadeh_20261130/risposta_seyfzadeh_20261130_1717.txt`).
Le sue definizioni pubbliche sono in `seyfzadeh_sui_filtri.txt` (risposte a Dan, @coder-au, sotto il video SjJTRVgr9Mw) e in una mail privata.

La nostra prova del 27/11 usava K=295 coppie a passo 1 Hz: il banco intero copre circa 60 ms, e a quella durata il modello
compie 1 ciclo intero solo sotto i 36 m (10.620/W metri: 61 m a W=175). I 3 livelli del pozzo (7-34 m) stavano tutti sotto 1 ciclo.
Seyfzadeh per Osiris Scan 2 e 3 dichiara K=3360 a 1 Hz (durata circa 0,69 s, 1 ciclo intero ogni 3,2 m sul banco intero). Questa
prova usa quel banco. È la prima volta che lo eseguiamo con maschere rettangolari.

## Dati e banco
- ICEYE X50, prodotto 4806740 del 2/6/2025, stessa geometria, stesse linee e stesse posizioni della prova del 27/11
  (`codex_sar_banco_rett_20261127`): 3 linee sui livelli L1, L2, L3 del pozzo di Osiride (65 posizioni a 1 m), piana e piana sud (61).
- Banco: K=3360 coppie, maschere rettangolari da 1.772,85 Hz, R-O 1 Hz, passo 1 Hz, O riusato come R successivo, niente deramp,
  DFT azimutale esatta a 1 Hz (ZoomFFT), centro a 0 Hz. Con K pari i centri dei look sono interi e ogni maschera contiene 1.773 bin
  (erano 1.772 con K=295). Registrazione complessa 128x128 poi 24x32 con passo 0,0001 pixel, sottrazione dei fianchi e conversione in
  metri: codice del 27/11 invariato (`replica/`). `traccia.py` divide le coppie in blocchi paralleli; su K=295 ridà i vettori q
  dell'archivio del 27/11 in modo identico (verificato prima di scrivere questo protocollo).
- Serie: pozzo reale (L1, L2, L3), stesse linee con le coppie mescolate (seme 1901), rumore a moduli conservati (seme 4), 2 metà
  spettrali reali (banchi centrati a +19.750 e -19.750 Hz), piana e piana sud reali.
- Fuoco principale `lineare` (passo T/B, s al look centrale), λ=0,0807 m, profondità 0,25-149,75 m a passo 0,5 m. Sensibilità con
  `per_look` solo alla regolazione primaria.

## Il fit e i 7 filtri, come li abbiamo tradotti
Fit del 27/11: per ogni posizione, quota z e finestra di W coppie consecutive, regressione dei vettori (azimut, range) su
cos(kz·z) e sin(kz·z) senza intercetta; R² aggiustato con n=2W e p=4; b/a è il rapporto fra i semiassi dell'ellisse dei
coefficienti. `finestre_native.cpp` restituisce punteggio e b/a di ogni finestra; verificato contro `fuoco()` del 27/11
(scarto massimo 4e-9, stesse celle accese: 64,73% a K=295 W=175).

Una finestra «si qualifica» a una quota se R² aggiustato > 0 e passa i filtri seguenti. Dove il testo pubblico non fissa la
definizione lo diciamo.
1. **W**, lunghezza della finestra: 1000, 1300, 1600, 1900, 1990, 2300. (1990 è l'etichetta di Osiris nella v1.9; 1900 quella del
   cimitero ovest.)
2. **b/a** maggiore di: 0,10 (il suo minimo dichiarato), 0,20, 0,30, 0,40, 0,50, 0,60.
3. **Settore**: tutto il banco; solo finestre tutte dentro i 3/5 centrali del banco (la sua «central sector gate»: «force windows to
   match to the central 3/5 of the K-bank»); solo le altre («fianchi»). Scelta nostra: «dentro» vuol dire finestra intera fra K/5 e
   4K/5. Con W=2300 nessuna finestra ci sta e il settore centrale è vuoto.
4. **Track T**: la finestra deve qualificarsi per T partenze consecutive alla stessa quota («must be frame-shifted at least 9
   times and each time still qualify at that mode», T=10). Valori: 1 (spento), 10, 50. Scelta nostra: «stesso modo» = stessa cella
   di quota.
5. **S**, partenza condivisa: aperto (il sostegno dei vicini si giudica sulla cella, qualunque partenza) oppure stesso (le P
   posizioni vicine devono qualificarsi alla stessa partenza). È la lettura riportata in una mail privata.
6. **P**: almeno P posizioni contigue accese alla stessa quota: 1, 3, 8.
7. **Modo M**: numero di cicli che il modello compie in una finestra di W coppie alla quota z (M = z·W·passo medio di kz / 2π).
   Filtri: aperto; M≥1; 1≤M≤6; 1≤M≤10. Scelta nostra: nel nostro fit la quota è continua, quindi M è una funzione di quota e W e il
   filtro si applica come maschera sulla mappa finale. A W=1990 un ciclo vale circa 5,3 m: L1 sta a 1,3-1,8 cicli, L2 a 3,9-4,4,
   L3 a 5,6-6,4.
Valore della cella: il punteggio più alto fra le finestre rimaste («top score takes all»), 0 se non ne resta nessuna.
Combinazioni: 6 W x 6 b/a x 3 settori x 3 Track x 5 coppie S/P (aperto con P=1, 3, 8; stesso con P=3, 8) x 4 modi = 6.480.

**Regolazione primaria** (la più vicina a ciò che ha dichiarato per Osiris Scan 2 e 3): W=1990, b/a>0,10, Track 10, P=8, S aperto,
modo aperto, settore tutto («in the later experiments I tended to leave it open like the M-gate»).

## Misure
- **Criteri di `valuta.py`** (gli stessi del 27/11), per ogni livello, profondità dal pavimento del passaggio a 44,799 m
  (L1 6,97-9,62 m, L2 20,75-23,55 m, L3 29,77-34,27 m): contrasto D = media nel riquadro meno media nella corona a 2-8 m. Il livello è
  POSITIVO se D>0, batte le coppie mescolate, batte il rumore, batte tutte le 24 traslazioni locali (fino a ±12 m), batte piana e
  piana sud, ed è positivo e batte tutte le traslazioni in ciascuna delle 2 metà spettrali. Un solo fallimento dà NEGATIVO. Tutti
  i controlli passano per la stessa combinazione di filtri del bersaglio. Alla regolazione primaria si riporta anche il datum stradale.
- **Bersagli finti**: gli stessi 3 riquadri spostati in profondità di +50, +70, +90 e +110 m (12 riquadri), dove nessuna fonte mette
  camere. Stessi 7 criteri, stesse combinazioni. Servono a misurare quante volte i criteri danno POSITIVO per caso quando si provano
  6.480 regolazioni.
- **Celle accese** (%) su pozzo L1, piana e rumore, alla regolazione primaria e al variare di b/a.
- **Segnale piantato** (controllo positivo, sul modello stesso del metodo): ai vettori reali della linea L2, nelle posizioni del
  riquadro di L2, si somma un'ellisse q = A·(cos φ·u + 0,5·sin φ·v), φ = kz·z0, z0 = 62,15 m dal pavimento (il centro del bersaglio
  finto L2 +40 m, cioè riquadro 60,75-63,55 m), u a 30° dall'azimut, v perpendicolare. A = 0,25, 0,5, 1 e 2 volte lo scarto quadratico
  medio del modulo dei vettori della linea. Lo stesso segnale entra nelle 2 metà spettrali, non nel rumore né nelle piane. Si valuta
  il riquadro 60,75-63,55 m con i 7 criteri a W=1990 e W=1300, per tutte le altre combinazioni. Dice quanto forte dovrebbe essere
  un'oscillazione vera per passare.

## Previsioni, fissate prima dei calcoli
1. Alla regolazione primaria nessuno dei 3 livelli è POSITIVO (come nelle prove Hamming K=3360 W=1990 e rettangolare K=295).
2. Nelle 6.480 combinazioni compariranno dei POSITIVI isolati, ma i livelli veri non ne avranno più dei bersagli finti.
3. A parità di filtri la percentuale di celle accese su pozzo, piana e rumore differirà di meno di 5 punti.
4. Sul segnale piantato non facciamo previsioni.

## Regola di lettura, fissata prima
«Il pozzo si stacca» se vale almeno una delle 2:
(a) alla regolazione primaria almeno 2 livelli su 3 sono POSITIVI;
(b) esiste almeno una combinazione in cui i 3 livelli sono tutti POSITIVI e al massimo 1 dei 12 bersagli finti lo è, E la frazione
    di esiti POSITIVI sui livelli veri (su tutte le combinazioni) è almeno 3 volte quella sui bersagli finti.
Altrimenti «non si stacca». Un POSITIVO isolato fra 6.480 combinazioni non conta come conferma.
Se il segnale piantato non passa nemmeno ad A=2, la prova non ha potere e l'esito negativo non dice niente: va scritto così.

## Cosa questa prova non può dire
Non è il codice di Seyfzadeh: i filtri sono la nostra traduzione delle sue frasi. Non usa X33 né X13, che non sono pubbliche. La
scala di profondità è la sua (λ=0,0807 m) e non è verificata da noi. Un esito negativo vale per questa ripresa, questo banco e
queste definizioni.
