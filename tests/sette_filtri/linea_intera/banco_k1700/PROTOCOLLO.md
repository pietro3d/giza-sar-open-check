# Banco centrato con K=1700 e W=1300 sulla linea GCF5-GCF6, la prova di Seyfzadeh rifatta (6 dicembre 2026)

Scritto e sigillato prima di lanciare qualunque calcolo di tracking e di mappe di questa prova. Impronte e ora UTC in `SIGILLO.txt`.
Risponde al commento di Seyfzadeh del 4/12/2026 (13:27 UTC, modificato 13:46, `manu_commento_20261204T132705Z.txt`) e alla figura che indica
(https://flic.kr/p/2sR66ZL, copia in `sua_figura/`, riletta dai colori). Niente di questo si pubblica e niente va sul sito: consegna file e rapporto.

## 1. Cosa ha scritto, e cosa mostra la figura
Testo: «I synthesized a 2 Hz/1 Hz/1700 Hz centroid centered R/O-bank», provato prima sulle superfici di calcare davanti ai templi, poi sulla linea GCF5-GCF6.
«A robust signal complex persists at ~Position140 and survives at least to Pixel-support=10 with a stringent b/a at 0.3, here it is at P=5. This is a smaller
R/O-bank, K=1700, gated at W=1300.» E poi: la mappa è «a different bank [that] can isolate the same signal from the 1 Hz bank with more geometric selectivity
even though it is not the entire geometry». Propone uno sweep dello scarto B e del «leap». Chiede se l'angolo di incidenza (35,5 gradi su X50, 21 su X33) richieda
correzioni alla sintesi delle sotto-aperture.

Figura (pagina flickr, titolo «GCF5 GCF6_X50_2Hz bank_Central 850 Hz»; didascalia dentro l'immagine): «Osiris GCF5-GCF6, X50 2 Hz B-shift, W=1300, P=10, b/a>0.3»,
«1,701 pairs, two-layer focus: 1,426 m/s to 2 m, then 3,124 m/s», punteggio R quadro aggiustato fino a circa 0,0254, profondità nominale 0-50 m, posizione 0-148 m.
**La figura del link mostra P=10, il testo dice «here it is at P=5»**: non so quale delle 2 sia giusta, la figura è quella che posso leggere. Il complesso a destra occupa
circa P127-147 a 8-20 m (nella sua profondità a 2 strati); il punto più luminoso è a P29 e 29,75 m, fuori dalla zona del pozzo.

## 2. La mia lettura dei parametri, parola per parola
| Sua parola | Mia lettura | Di chi è la lettura | Alternativa |
|---|---|---|---|
| «2 Hz» (B-shift, cut) | scarto fra la maschera R e la O di ogni coppia = 2 Hz | sua parola «2 Hz B-shift» nella figura; il 4/12 avevo letto «cut» così, lui non l'ha contestato | nessuna |
| «1 Hz» (leap) | passo da una coppia alla successiva = 1 Hz, quindi coppie consecutive sovrapposte al 50% | stessa lettura del 4/12; lui dice che il leap «determines how much overlap» | nessuna |
| «1700 Hz» e «K=1700» | K = 1700 passi da 1 Hz, quindi 1.701 look e 1.699 coppie con scarto 2 Hz, centrati sul centroide: la prima coppia parte a meno 850 Hz, l'ultima a più 850 Hz. La figura dice «Central 850 Hz» e «1,701 pairs» | **mia lettura**, sostenuta dal titolo della figura | (B) maschera larga 1.700 Hz invece di 1.772,85 Hz, 1.699 coppie: lanciata come variante. (C) 1.701 coppie: è la cifra della figura, a me ne escono 1.699 con K=1700; le 2 coppie in più (le coppie 829 e 2.529 del banco del 4/12) sono una variante di sola analisi, il tracking è già lo stesso dato |
| larghezza della maschera | 1.772,85 Hz, rettangolare, come ha dichiarato per K 295 e K 3.360 («1,772.85 Hz, both. Rectangular») | sua, per gli altri banchi. **Per questo banco non l'ha detta** | variante B sopra |
| «centroid centered» | centro del banco = 0 Hz, il centro della banda elaborata dell'SLC, come in tutte le nostre prove. Non ho ricalcolato il centroide Doppler della scena, e il file ICEYE ne dà un'evoluzione nel tempo (coefficienti da meno 18.863 Hz in poi) | mia lettura | nessuna lanciata |
| «W=1300» | finestra di 1.300 coppie consecutive, 400 partenze possibili su 1.699 coppie | sua cifra, dentro la figura | nessuna |
| «b/a at 0.3» | b/a è il rapporto fra i semiassi dell'ellisse dei coefficienti del fit di ogni finestra (definizione del 42, 1/12); si tengono le finestre con b/a maggiore di 0,3 | sua cifra, mia definizione già usata | b/a 0,10 come variante |
| «Pixel-support 5 e 10» | P posizioni contigue accese alla stessa quota, lungo la linea (1 posizione al metro, come l'ho fatto dal 1/12 con il suo P) | mia lettura, dichiarata dal 1/12 | nessuna |
| Track, S, M (non detti per questo banco) | Track 1 (nessun filtro di persistenza), S aperto, M aperto, tutto il banco: per X50 ha detto il 3/12 «M and T gates wide open» | sua dichiarazione per X50 del 3/12 | Track 10 come variante |
| fianchi | F1, 2 parallele a 5 m, 10 riquadri per lato, mediana geometrica; F3 come variante | F1 mia lettura di quello che ha descritto a Dan | F3 |
| profondità | un solo strato, 1 pixel di azimut = 0,1003 m, come tutte le nostre prove. Lui usa 2 strati (1.426 m/s fino a 2 m, poi 3.124 m/s) | **sua**, e diversa dalla mia | per il confronto con la sua figura la sua quota z vale la nostra z più 1,191 x 2 m = 2,38 m (la fase è proporzionale a spessore su lunghezza d'onda: 2 m di strato lento valgono 4,38 m di strato veloce). Arrotondo a 2,5 m (griglia 0,5 m) e scansiono da 0 a 6 m |

## 3. Cosa resta uguale al 4/12
Scena ICEYE X50, 149 posizioni da GCF5 a GCF6 (P0-P148), registrazione 128 x 128 poi 24 x 32, DFT azimutale a 1 Hz, maschere rettangolari, niente deramp, fuoco lineare
nostro, quote da 0,25 a 149,75 m a passo 0,5. Il codice di tracking è quello del 45 (copia in `prog/traccia_gap.py`, cambia solo la larghezza della maschera e il nome del file).
Il banco centrato di K=1700 con maschera da 1.772,85 Hz **contiene le stesse coppie** del banco di K=3360 del 4/12: sono le sue coppie 830-2528. Per questo la
differenza con il 4/12 viene tutta dalla scelta delle coppie, da W=1300 e dai filtri, non dal tracking. Verifica fatta prima del sigillo (punto 4).

## 4. Prove fatte PRIMA del sigillo (non decidono niente)
1. Tracking K=1700 sulle coppie 0-112, linea vera banco centrale, contro le coppie 830-941 del tracking del 4/12: differenza massima 2,6e-14 pixel su tutti i
   vettori (centro, F1, F2, F3), scala 1 pixel. File `tracking/CONTROLLO_*`.
2. `prog/prova_unitaria_prima_del_sigillo.py`: la funzione che costruisce le mappe filtrate, con b/a>0,10, Track 1 e P 1, ridà la mappa «ba10» del 3 dicembre
   (K=3360, W=1990, F1) con differenza massima 0, e la mappa aperta con differenza 0.
3. Prova a vuoto di `analisi_k1700.py` e `letture_k1700.py` su un'altra linea e un altro banco (C2 del 44, K=295, W=175): girano. I numeri non si leggono.
4. **Taratura sulla sua figura** (`prog/taratura_sulla_sua_figura_prima_del_sigillo.py`, `esiti/TARATURA_sua_figura_prima_del_sigillo.json`). Riletta dai colori
   (celle sotto il 2% della scala azzerate, riga 0-0,5 m azzerata perché è il bordo del grafico): sulla SUA mappa a P=10 la striscia P131-143 fra 0 e 35 m è la terza
   finestra da 13 posizioni per massa (2 altre fanno uguale o meglio su 136), la migliore è P132-144, e la regola di posizione del 3/12 (sg.posizione, mappa
   normalizzata) dà 2 su 136, cioè la riconosce. Componenti connesse: la più massiccia è P127-147 a 7,75-20,25 m (331 celle), poi P6-35 a 26-34 m (275),
   P43-64 a 35-47 m, P54-72 a 23-27 m. Lettura approssimata da una JPEG a 1024 pixel, non i suoi dati. Serve a sapere cosa dicono le mie statistiche su una mappa
   in cui lui vede il segnale: non è una previsione sulla nostra.

## 5. Lanci
Python `/home/pietro/venv-sar/bin/python` (rasterio per la scena), con `prlimit --as=20 GB`, 28 processi, K=1700, scarto 2 Hz:
linea vera banco centrale, controllo C1 (138 m a nord) centrale, linea vera fetta a meno 19.750 Hz, fetta a più 19.750 Hz (le fette sono banchi di K=1700 centrati
sui centri a più e meno 19.750 Hz), rumore a moduli conservati (seme 4) sulla linea vera, e con maschera da 1.700 Hz (variante B) linea vera e C1.
Se il costo supera 4 ore lo scrivo nel rapporto. Il costo atteso è di pochi minuti per lancio (24 s per 112 coppie nel controllo).

## 6. Cosa leggo (`prog/letture_k1700.py`, numeri dal JSON, nessuno trascritto a mano)
Mappe: per ogni serie e per F1 e F3, W=1300, mappa aperta e mappe con b/a 0,10 e 0,30, Track 1 e 10, P 1, 5 e 10. **Primaria: linea vera, banco centrale, F1, b/a 0,30,
Track 1, P 5 e P 10.** Le serie: linea vera centrale, C1, le 2 fette, rumore, coppie mescolate (seme 1901, solo analisi), varianti B (maschera 1.700 Hz, linea e C1) e C
(1.701 coppie, linea e C1).
1. **Tracking uguale al 4/12**: differenza massima fra il tracking K=1700 e le coppie 830-2528 del 4/12, per le 4 serie reali.
2. **Mappa aperta nuova contro 4/12 e 3/12**: Spearman su 0-100 m e su 8-100 m e sulle mappe normalizzate per quota, contro la mappa del 4/12 (W 1990) e del 3/12 (W 1990 e W 1300).
3. **Contro la sua figura X50 del 25/11**: Spearman fra 8 e 100 m con scorrimenti lungo la linea, stessa funzione del 3 e 4/12.
4. **Sagome A, B, C**: posizione su 136, quota su 230, quota libera e 2D, livelli 1, 2, 3, sulla mappa aperta e sulle mappe con b/a 0,30 e P 5 e 10 (normalizzate e grezze).
5. **Quello che dice di vedere**: (a) per ogni mappa, la massa (somma dei punteggi) e il numero di celle accese della finestra P131-143 e della P134-146, fra 0 e 35 m e fra 0 e 50 m,
   e quante delle altre 136 finestre da 13 posizioni fanno uguale o meglio; (b) le 5 componenti connesse più massicce (4 vicini, 0-100 m) e la più massiccia che tocca
   P134-146; (c) la stessa massa della striscia P131-143 della linea vera contro tutte le finestre da 13 posizioni di C1, rumore, mescolato, fette, varianti: quante
   fanno uguale o meglio; (d) il confronto con la sua figura a P=10: Spearman e frazione delle sue celle accese che sono accese anche da noi, con la sua quota più
   2,5 m e scansione 0-6 m, contro 133 scorrimenti circolari lungo la linea; (e) la correlazione con la luminosità di lato (W=1300, kappa 1) con scorrimenti.
6. Il confronto con il rumore e con C1 si riporta sempre accanto alla linea vera. Tutto quello che esce si riporta, anche se ci dà torto.

## 7. Previsioni, scritte prima
Si riferiscono alla linea vera, banco centrale, K=1700, W=1300, salvo dove scritto.
1. **Tracking**: la differenza massima con le coppie 830-2528 del 4/12 è sotto 1e-9 pixel per le 4 serie reali.
2. **Mappe aperte**: Spearman 0-100 m con la mappa del 4/12 fra 0,55 e 0,90 con F1 e fra 0,55 e 0,95 con F3 (a W uguale i 2 banchi del 3 e 4/12 concordavano a 0,88 e 0,97;
   qui cambiano W e coppie). Contro la sua figura del 25/11, F1, 8-100 m: fra 0,40 e 0,65 e 0 scorrimenti su 133 uguali o migliori (come 0,59 e 0,60 del 3 e 4/12).
3. **Regola di posizione del 3/12** (sg.posizione, normalizzata, striscia P131-143 fra 0 e 35 m, riconosciuta se al massimo 6 delle altre 136 fanno uguale o meglio),
   F1, b/a 0,30, Track 1: **non riconosciuta né a P=5 né a P=10** (7 o più su 136). Stima mia della probabilità che passi a ciascuno dei 2 P: 30%. Sulla mappa aperta non passa
   (42 su 136 il 4/12, 5 su 136 il 3/12 con W 1990: qui prevedo più di 6). F3: nessuna previsione.
4. **Regola di quota** (sagoma A, traslazione in quota, limite 5 su 230): non riconosciuta con F1 sulla mappa aperta (57 e 63 su 230 il 3 e 4/12) e sulle mappe filtrate. F3: nessuna
   previsione (il 3/12 passava con 4, il 4/12 con 9).
5. **Complesso a P140**: sulla linea vera esiste una componente connessa che tocca P134-146 a P=5 e a P=10 (80%). Le linee di controllo no: C1 a P=10 ha almeno una componente
   di almeno 30 celle da qualche parte, ma **non tocca P134-146** (55%). Il rumore e le coppie mescolate non hanno componenti di almeno 30 celle a P=10 (50%).
6. **Controlli sulla massa**: la massa della striscia P131-143 della linea vera a P=10 e z fino a 35 m è superata o uguagliata da almeno 1 finestra da 13 posizioni di almeno
   una delle serie di controllo (C1, rumore, mescolato, 2 fette, 2 varianti di C1) (75%): cioè la striscia non è il massimo assoluto fra linea e controlli.
7. **Sua figura a P=10**: lo Spearman fra la nostra mappa (F1, b/a 0,30, P 10) e la sua con quota più 2,5 m è fra 0,00 e 0,25, e almeno 7 scorrimenti su 133 fanno uguale o meglio
   (50%). La frazione delle sue celle accese che sono accese anche da noi è sotto 0,5.
8. **Varianti**: B (maschera 1.700 Hz) e C (1.701 coppie) non cambiano l'esito sì o no delle previsioni 3 e 4 per F1; B può cambiarlo, C no (le 2 coppie in più sono sugli estremi).
9. Quello che non so prevedere e dichiaro: la forma delle componenti (posizione e quota esatte), i valori assoluti del punteggio rispetto al suo 0,0254, il comportamento delle 2 fette.

## 8. Cosa NON è questa prova
- Non è la sua prova. Mancano il suo fuoco incrementale (il mio è lineare e cumulativo dal centro), i suoi 2 strati di velocità, la sua disposizione dei fianchi (non pubblica),
  i suoi M, T, S per questo banco, il suo centroide Doppler, la sua versione del codice e la sua lettura di «pairs» (1.701 contro i miei 1.699).
- Non rifà la regola sigillata del 3/12 su P131 (40 varianti di fianchi e finestre con controlli e rumore): è un limite dichiarato, i numeri qui sono su una sola regolazione primaria
  più le varianti elencate, non sulle 40.
- Non prova lo sweep dello scarto B, né il leap, né l'angolo di incidenza (X33 non è pubblico, le 6 riprese pubbliche non le ho riprovate con questo banco). Non dimostra che sotto
  non ci sia niente: dice cosa fa la nostra replica con i suoi parametri.
- Non usa il segnale di nessun pozzo come verità: la posizione P131-143 viene dalla sua sagoma del 25/11, la figura del 4/12 è letta dai colori.

## 9. Ordine dei passi
1. Sigillo di questo file e del codice. 2. Tracking (7 lanci). 3. `analisi_k1700.py mappe`. 4. `letture_k1700.py`. 5. Figure e tabelle (`ESITO.md`, `RESULT_EN.md`).
6. Revisore avversario (`smontatore`), correzioni, salvataggio del rapporto in `smontatore/`. 7. Bozza della risposta in inglese e in italiano.
Qualunque cosa aggiunta dopo il sigillo si scrive come addendum con la sua ora e non cambia le previsioni.
