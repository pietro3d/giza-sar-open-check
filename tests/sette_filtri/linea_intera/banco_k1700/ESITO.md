# Banco centrato K=1700, W=1300, sulla linea GCF5-GCF6: la prova di Seyfzadeh rifatta, esito (6 dicembre 2026)

Protocollo e previsioni in `PROTOCOLLO.md`, sigillati alle 2026-12-06T13:39:33Z prima di qualunque tracking e mappa di questa prova (`SIGILLO.txt`). Codice in `prog/`
(`tabelle_k1700.py` e `figure_k1700.py` sono scritti dopo il sigillo e non cambiano le definizioni). Tutti i numeri delle tabelle vengono da `esiti/LETTURE_k1700.json`.
La nostra replica è su X50 con fuoco nostro a 1 strato, fianchi F1 (parallele a 5 m, mia lettura) e F3 (miei del 1 dicembre).

## In breve
1. **Il banco K=1700 centrato con maschera da 1.772,85 Hz contiene le stesse coppie del banco del 4/12** (le coppie 830-2528 del banco del 4/12): differenza massima 1,4e-13 pixel su 4 serie. La differenza
   con il 4/12 viene da W=1300, dalla scelta delle coppie e dai filtri, non dal tracking.
2. **Il complesso a P140 non lo ritroviamo come lo mostra lui.** Con b/a 0,3, Track 1, F1, a P=10 la striscia P131-143 fra 0 e 35 m è l'87ª finestra su 137 per massa (86 altre fanno uguale o meglio),
   a P=5 l'82ª. La regola di posizione del 3/12 non la riconosce (91 e 84 su 136; limite 6). La nostra mappa a P=10 contro la sua figura (quota sua più 2,5 m): Spearman 0,02, 52 scorrimenti su 134 fanno uguale o meglio,
   e delle sue celle accese ne accendiamo il 16% contro il 14% del caso. Il complesso che tocca P134-146 nella nostra mappa a P=10 sta a 1,75-4,25 m nostri (72 celle; con 1.701 coppie a 6,75-8,75 m, 68 celle), a P=5 a P127-148 e 1,25-10,75 m (294 celle). Il suo sta a 7,75-20,25 m nella sua quota a 2 strati, circa 2,5 m in più nella nostra (ipotesi, vedi i limiti). Il suo punto più luminoso (P29) sta dentro la sua seconda componente per massa, non nella prima (P127-147).
3. **Controlli.** Sulla stessa mappa (b/a 0,3, P=10, F1) la massa della striscia P131-143 della linea vera è uguagliata o superata da 31 finestre di C1, 76 del rumore a moduli conservati,
   13 e 25 delle 2 fette. Con F3 a P=10 fra 0 e 35 m non resta nessuna cella accesa. Fra 0 e 100 m la linea vera ha 1 sola componente, 22 celle a P130-140 e 61 m (fuori dalla sua figura, che si ferma a 50 m), C1 ha 2 componenti, la più grande a P63-72 e 91 m. La nostra mappa a P=10 non ha la striscia come massimo (la finestra migliore parte da P61, massa 1,247 contro 0,235).
4. **La regola di quota passa sulla mappa aperta.** Sulla mappa aperta (W=1300, F1) la sagoma A passa: 4 su 230 (limite 5; il 3 e 4/12 erano 57 e 63 a W 1990, il banco del 3/12 a W 1300 dava 50). Con F3 5 su 230. Con la maschera da 1.700 Hz (1.701 bin)
   (variante B) sulla mappa aperta fa 8 su 230 e non passa; passa con i filtri, 1 su 230 a P=5 e 0 su 230 a P=10, e non passa su C1 con la stessa maschera (21 e 45 su 230). Non passa con le mappe filtrate del banco con maschera da 1.772,85 Hz
   (72 e 29 su 230) né su C1 (140 e 142). Sul rumore a moduli conservati manca di 1 sulla mappa aperta (6 su 230) e a P=5 fa 12 (6 sulla mappa grezza); la fetta a più 19.750 Hz a P=10 fa 6 su 230 e la fetta a più 19.750 Hz a P=10 fa 6 su 230.
5. **Dopo il sigillo: il suo punto più luminoso (P29, 29,75 m) lo ritroviamo nel banco centrale**, alla stessa finestra 9 volte C1 e quasi 6 volte il rumore (rango 3 su 136), non nelle fette né con la maschera da 1.700 Hz. Ma il rumore ha altrove un riquadro uguale (1,36 contro 1,50) e su C1 il massimo della banda cade a P28. Sezione 10.
6. **Luminosità di lato.** La mappa aperta segue la luminosità di lato prevista dall'ampiezza (Spearman 0,18, 0 scorrimenti su 134 uguali o migliori, F1), con filtri a P=10 scende a 0,05 (5 su 134). Sul rumore è meno 0,04.

## Le previsioni sigillate
| n | previsione | esito |
|---|---|---|
| 1 | tracking uguale alle coppie 830-2528 del 4/12, sotto 1e-9 pixel | tenuta (massimo 1,4e-13) |
| 2 | Spearman con la mappa del 4/12 fra 0,55 e 0,90 (F1) e 0,55 e 0,95 (F3); con la figura del 25/11 fra 0,40 e 0,65 e 0 scorrimenti su 133 | tenuta per le mappe (0,63 e 0,67); **mancata di 0,01 per la figura del 25/11** (0,39, 0 su 133 tenuto) |
| 3 | regola di posizione non riconosciuta a P=5 e P=10 con F1 | tenuta (84 e 91 su 136; sulla mappa aperta 55) |
| 4 | regola di quota non riconosciuta con F1, sulla mappa aperta e filtrata | **mancata sulla mappa aperta** (4 su 230); tenuta sulle filtrate (72 e 29) |
| 5 | componente che tocca P134-146 sulla linea vera, non su C1 a P=10, nessuna componente di almeno 30 celle su rumore e mescolato a P=10 | **mancata nelle 2 parti sui controlli** (C1 a P=10 tocca P134-146 con 30 celle, proprio sul limite, a 45,8-46,8 m; rumore e mescolato hanno componenti di 282 e 105 celle altrove). Tenuta solo la parte sulla linea vera (294 e 72 celle), che non distingue niente |
| 6 | la striscia non è il massimo fra linea e controlli (almeno una finestra di un controllo la uguaglia o supera) | tenuta (C1 31 finestre, rumore 76) |
| 7 | Spearman con la sua figura a P=10 fra 0,00 e 0,25 con almeno 7 scorrimenti su 133 uguali o migliori, copertura sotto 0,5 | tenuta (0,02; 52 su 134; 0,16) |
| 8 | le varianti B e C non cambiano l'esito delle previsioni 3 e 4 per F1 (il testo sigillato aggiunge «B può cambiarlo»: si contraddice, non si giudica per B) | C tenuta su 3 e 4 (83 e 74 su 136; 5, 72 e 29 su 230). B tiene la 3 (31 e 50 su 136) e **cambia la regola di quota** (8, 1 e 0 su 230 contro 4, 72 e 29) |

Nota: gli scorrimenti per la sua figura sono 134 e non 133 come nel protocollo (il codice sigillato usa `range(8, 142)`, il 133 era un errore di scrittura nel protocollo).

## Cosa non è
Come nel protocollo, punto 8. Non rifà la regola su P131 con 40 varianti. Non riproduce il suo fuoco a 2 strati (mappato a mano con una traslazione di 2,5 m in quota), né i suoi fianchi, M, T, S. La figura del link è a P=10, il testo dice P=5.
**Limiti emersi dallo smontatore.** (a) Nel suo uso K è il numero di coppie (K=50, 50 coppie) e la figura dice 1.701: la variante C è la più vicina alla sua lettura; fra le 2 letture cambia solo la quota della componente a P134-146. (b) La conversione di quota 2 strati verso 1 strato (più 2,38 m con il confine a 2 m della figura, 2,86 m con il 2,4 m che lui ha dato il 1/12) vale solo se il nostro strato unico equivale al suo da 3.124 m/s, cosa non verificata; con dz da meno 3 a più 6 m lo Spearman con la sua figura resta fra meno 0,02 e 0,06. (c) L'esito dipende dalla larghezza della maschera, che lui non ha detto per questo banco: con 1.700 Hz la regola di quota passa con i filtri. Quindi «non lo ritroviamo» vale per la nostra replica con la maschera da 1.772,85 Hz.
Non prova l'angolo di incidenza: non ho dati nostri su X33.


## 1. Il tracking è lo stesso del 4 dicembre

Differenza massima in pixel fra il tracking K=1700 e le coppie 830-2528 del tracking del 4/12 (K=3360), tutti i vettori (centro, fianchi). Scala: 1 pixel.

| serie | coppie | differenza massima |
|---|---|---|
| linea vera, banco centrale | 1699 | 5.5e-14 |
| controllo C1, 138 m a nord | 1699 | 5.2e-14 |
| linea vera, fetta a meno 19.750 Hz | 1699 | 6.5e-14 |
| linea vera, fetta a più 19.750 Hz | 1699 | 1.4e-13 |

## 2. Mappa aperta (K=1700, W=1300) contro le mappe del 4 e 3 dicembre

Spearman su tutte le celle fra 0 e 100 m, fra 8 e 100 m, e sulle mappe normalizzate per quota. Mappe di confronto: 4/12 (banco K=3360 a 2 Hz, W 1990), 3/12 (banco a 1 Hz, K=3360, W 1990 e W 1300).

| serie | fianchi | contro | 0-100 m | 8-100 m | normalizzate | rapporto dei punteggi |
|---|---|---|---|---|---|---|
| linea vera, banco centrale | parallele a 5 m | 4/12 W1990 | 0,63 | 0,64 | 0,62 | 0,83 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | 4/12 W1990 | 0,67 | 0,67 | 0,65 | 0,71 |
| controllo C1, 138 m a nord | parallele a 5 m | 4/12 W1990 | 0,70 | 0,71 | 0,68 | 0,84 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | 4/12 W1990 | 0,66 | 0,67 | 0,64 | 0,73 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | 4/12 W1990 | 0,70 | 0,71 | 0,69 | 0,81 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | 4/12 W1990 | 0,68 | 0,70 | 0,67 | 0,79 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | 4/12 W1990 | 0,69 | 0,70 | 0,68 | 0,92 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | 4/12 W1990 | 0,63 | 0,64 | 0,63 | 0,91 |
| linea vera, banco centrale | parallele a 5 m | 3/12 W1990 | 0,58 | 0,59 | 0,56 | 1,38 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | 3/12 W1990 | 0,65 | 0,66 | 0,64 | 1,28 |
| controllo C1, 138 m a nord | parallele a 5 m | 3/12 W1990 | 0,63 | 0,64 | 0,60 | 1,36 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | 3/12 W1990 | 0,64 | 0,64 | 0,62 | 1,38 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | 3/12 W1990 | 0,63 | 0,65 | 0,62 | 1,37 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | 3/12 W1990 | 0,67 | 0,68 | 0,65 | 1,40 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | 3/12 W1990 | 0,66 | 0,67 | 0,65 | 1,46 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | 3/12 W1990 | 0,61 | 0,62 | 0,60 | 1,48 |
| linea vera, banco centrale | parallele a 5 m | 3/12 W1300 | 0,56 | 0,57 | 0,54 | 0,62 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | 3/12 W1300 | 0,57 | 0,58 | 0,55 | 0,52 |
| controllo C1, 138 m a nord | parallele a 5 m | 3/12 W1300 | 0,63 | 0,63 | 0,61 | 0,59 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | 3/12 W1300 | 0,61 | 0,61 | 0,59 | 0,50 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | 3/12 W1300 | 0,60 | 0,60 | 0,59 | 0,51 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | 3/12 W1300 | 0,62 | 0,63 | 0,61 | 0,54 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | 3/12 W1300 | 0,61 | 0,62 | 0,60 | 0,61 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | 3/12 W1300 | 0,60 | 0,60 | 0,59 | 0,63 |

## 3. Contro la figura X50 di Seyfzadeh del 25 novembre

Spearman fra 8 e 100 m, banco centrale, e quanti scorrimenti lungo la linea fanno uguale o meglio.

| mappa | fianchi | Spearman | scorrimenti uguali o migliori | massimo degli scorrimenti |
|---|---|---|---|---|
| K=1700, W=1300 | parallele a 5 m | 0,39 | 0 su 133 | 0,10 |
| 4/12, W1990 | parallele a 5 m | 0,59 | 0 su 133 | 0,12 |
| 3/12, W1300 | parallele a 5 m | 0,55 | 0 su 133 | 0,11 |
| K=1700, W=1300 | miei fianchi del 1 dicembre | 0,21 | 0 su 133 | 0,14 |
| 4/12, W1990 | miei fianchi del 1 dicembre | 0,36 | 0 su 133 | 0,15 |
| 3/12, W1300 | miei fianchi del 1 dicembre | 0,38 | 0 su 133 | 0,13 |

## 4. La striscia P131-143 (e P134-146) lungo la linea

Massa = somma dei punteggi nella finestra di 13 posizioni, fra 0 e 35 m. Rango = quante delle altre 136 finestre fanno uguale o meglio (0 = la migliore). Celle = celle accese nella finestra. Mappe non normalizzate. Regola di posizione del 3/12 nella tabella 5.

| serie | fianchi | mappa | massa P131-143 | rango P131-143 | celle | rango P134-146 | massa della migliore | partenza della migliore |
|---|---|---|---|---|---|---|---|---|
| linea vera, banco centrale | parallele a 5 m | aperta | 2,075 | 52 | 614 | 24 | 3,255 | 57 |
| linea vera, banco centrale | parallele a 5 m | b/a 0,3 P5 | 0,631 | 81 | 220 | 78 | 2,366 | 62 |
| linea vera, banco centrale | parallele a 5 m | b/a 0,3 P10 | 0,235 | 86 | 86 | 94 | 1,247 | 61 |
| linea vera, banco centrale | parallele a 5 m | b/a 0,3 Track10 P10 | 0,057 | 103 | 27 | 117 | 0,935 | 60 |
| linea vera, banco centrale | parallele a 5 m | b/a 0,1 P10 | 1,016 | 94 | 278 | 76 | 2,471 | 57 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | aperta | 2,980 | 26 | 517 | 23 | 3,769 | 58 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,064 | 56 | 23 | 31 | 0,337 | 71 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,1 P10 | 0,151 | 96 | 29 | 86 | 1,137 | 27 |
| controllo C1, 138 m a nord | parallele a 5 m | aperta | 0,884 | 98 | 615 | 113 | 2,228 | 64 |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,3 P5 | 0,275 | 89 | 166 | 108 | 1,087 | 42 |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,898 | 41 |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,843 | 41 |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,1 P10 | 0,070 | 116 | 37 | 127 | 1,643 | 39 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | aperta | 1,113 | 74 | 546 | 96 | 2,703 | 45 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,036 | 41 | 29 | 80 | 0,240 | 37 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,1 P10 | 0,415 | 43 | 143 | 76 | 0,803 | 44 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | aperta | 1,612 | 71 | 482 | 118 | 2,844 | 29 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,3 P5 | 0,125 | 62 | 33 | 100 | 1,052 | 35 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,414 | 26 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,170 | 22 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,1 P10 | 0,569 | 47 | 150 | 86 | 1,847 | 35 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | aperta | 2,160 | 24 | 617 | 48 | 3,437 | 0 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,034 | 45 | 31 | 45 | 0,200 | 54 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,1 P10 | 0,365 | 25 | 86 | 39 | 0,635 | 34 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | aperta | 2,663 | 18 | 820 | 25 | 3,706 | 1 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,3 P5 | 0,950 | 11 | 324 | 12 | 1,355 | 37 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,3 P10 | 0,348 | 13 | 95 | 15 | 0,588 | 37 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,3 Track10 P10 | 0,238 | 1 | 59 | 4 | 0,239 | 132 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,1 P10 | 1,660 | 18 | 524 | 17 | 2,374 | 36 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | aperta | 1,525 | 97 | 667 | 127 | 4,070 | 1 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,116 | 57 | 66 | 71 | 0,948 | 33 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,697 | 32 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,553 | 32 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,1 P10 | 0,252 | 86 | 107 | 110 | 2,135 | 37 |
| linea vera, rumore a moduli conservati | parallele a 5 m | aperta | 3,259 | 16 | 795 | 14 | 3,664 | 112 |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,3 P5 | 0,580 | 95 | 176 | 100 | 2,186 | 35 |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 1,684 | 35 |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 1,440 | 35 |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,1 P10 | 1,714 | 71 | 447 | 61 | 3,101 | 35 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | aperta | 2,426 | 73 | 770 | 75 | 3,903 | 55 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,009 | 108 | 8 | 136 | 0,278 | 49 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,1 P10 | 0,010 | 131 | 8 | 134 | 1,942 | 52 |
| linea vera, coppie mescolate | parallele a 5 m | aperta | 0,749 | 33 | 455 | 20 | 1,022 | 77 |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,3 P5 | 0,529 | 3 | 247 | 2 | 0,585 | 133 |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,1 P10 | 0,004 | 111 | 5 | 136 | 0,229 | 82 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | aperta | 0,421 | 109 | 320 | 117 | 1,240 | 92 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,000 | 136 | 0 | 136 | 0,115 | 26 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,1 P10 | 0,004 | 101 | 2 | 136 | 0,141 | 76 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | aperta | 2,804 | 13 | 776 | 6 | 3,130 | 46 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P5 | 1,354 | 17 | 415 | 18 | 1,937 | 58 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P10 | 0,454 | 39 | 103 | 26 | 1,418 | 62 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 Track10 P10 | 0,324 | 31 | 58 | 25 | 0,755 | 62 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,1 P10 | 2,036 | 25 | 552 | 20 | 2,489 | 47 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | aperta | 2,695 | 13 | 483 | 11 | 3,397 | 63 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,151 | 48 | 21 | 42 | 0,425 | 63 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,012 | 63 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,1 P10 | 0,787 | 13 | 80 | 5 | 0,919 | 136 |
| C1, maschera da 1.700 Hz | parallele a 5 m | aperta | 0,952 | 89 | 644 | 103 | 2,663 | 41 |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P5 | 0,271 | 69 | 197 | 70 | 1,491 | 39 |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P10 | 0,032 | 63 | 20 | 64 | 1,090 | 39 |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,829 | 39 |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,1 P10 | 0,461 | 85 | 265 | 105 | 2,191 | 39 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | aperta | 1,228 | 70 | 597 | 106 | 4,157 | 44 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,132 | 39 | 68 | 43 | 0,736 | 43 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,023 | 32 | 13 | 35 | 0,170 | 39 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,038 | 39 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,1 P10 | 0,536 | 41 | 218 | 54 | 2,000 | 44 |
| linea vera, 1.701 coppie | parallele a 5 m | aperta | 2,088 | 51 | 614 | 24 | 3,255 | 57 |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,3 P5 | 0,643 | 80 | 224 | 78 | 2,367 | 62 |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,3 P10 | 0,319 | 78 | 112 | 86 | 1,247 | 61 |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,3 Track10 P10 | 0,057 | 108 | 27 | 118 | 0,935 | 60 |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,1 P10 | 1,026 | 94 | 278 | 76 | 2,472 | 57 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | aperta | 2,996 | 26 | 519 | 22 | 3,770 | 58 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,064 | 56 | 23 | 31 | 0,337 | 71 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,1 P10 | 0,152 | 96 | 29 | 86 | 1,137 | 27 |
| C1, 1.701 coppie | parallele a 5 m | aperta | 0,887 | 98 | 617 | 113 | 2,229 | 64 |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,3 P5 | 0,276 | 89 | 166 | 108 | 1,088 | 42 |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,898 | 41 |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,843 | 41 |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,1 P10 | 0,070 | 116 | 37 | 127 | 1,645 | 39 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | aperta | 1,118 | 74 | 547 | 96 | 2,711 | 45 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,036 | 41 | 29 | 80 | 0,241 | 37 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 Track10 P10 | 0,000 | 136 | 0 | 136 | 0,000 | 0 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,1 P10 | 0,415 | 43 | 143 | 76 | 0,805 | 44 |

## 5. Sagoma A dei 3 livelli (posizione e quota)

Mappe normalizzate per quota (come il 3 e 4/12) e, accanto, grezze. Posizione = finestre da 13 che fanno uguale o meglio della striscia P131-143 fra 0 e 35 m (limite 6 su 136). Quota = traslazioni in quota che fanno uguale o meglio (limite 5 su 230). Livelli 1, 2, 3 = media della mappa sul riquadro.

| serie | fianchi | mappa | posizione | quota | livelli (norm.) | posizione grezza | quota grezza |
|---|---|---|---|---|---|---|---|
| linea vera, banco centrale | parallele a 5 m | aperta | 55 su 136 | 4 su 230 | 0,90, 0,60, 0,25 | 52 su 136 | 2 su 230 |
| linea vera, banco centrale | parallele a 5 m | b/a 0,3 P5 | 84 su 136 | 72 su 230 | 0,74, 0,34, 0,35 | 81 su 136 | 15 su 230 |
| linea vera, banco centrale | parallele a 5 m | b/a 0,3 P10 | 91 su 136 | 29 su 230 | 0,65, 0,42, 0,43 | 86 su 136 | 15 su 230 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | aperta | 59 su 136 | 5 su 230 | 0,84, 0,52, 0,36 | 26 su 136 | 5 su 230 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,3 P5 | 62 su 136 | 203 su 230 | 0,45, 0,50, 0,48 | 56 su 136 | 230 su 230 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,3 P10 | 136 su 136 | 212 su 230 | 0,50, 0,50, 0,50 | 136 su 136 | 230 su 230 |
| controllo C1, 138 m a nord | parallele a 5 m | aperta | 92 su 136 | 155 su 230 | 0,41, 0,53, 0,47 | 98 su 136 | 190 su 230 |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,3 P5 | 86 su 136 | 140 su 230 | 0,36, 0,42, 0,61 | 89 su 136 | 176 su 230 |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,3 P10 | 136 su 136 | 142 su 230 | 0,47, 0,45, 0,48 | 136 su 136 | 230 su 230 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | aperta | 76 su 136 | 182 su 230 | 0,51, 0,46, 0,40 | 74 su 136 | 158 su 230 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,3 P5 | 42 su 136 | 103 su 230 | 0,49, 0,50, 0,50 | 41 su 136 | 82 su 230 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,3 P10 | 136 su 136 | 166 su 230 | 0,50, 0,50, 0,50 | 136 su 136 | 230 su 230 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | aperta | 92 su 136 | 48 su 230 | 0,38, 0,47, 0,51 | 71 su 136 | 49 su 230 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,3 P5 | 77 su 136 | 50 su 230 | 0,46, 0,47, 0,56 | 62 su 136 | 61 su 230 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,3 P10 | 136 su 136 | 93 su 230 | 0,49, 0,50, 0,50 | 136 su 136 | 230 su 230 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | aperta | 46 su 136 | 40 su 230 | 0,51, 0,54, 0,64 | 24 su 136 | 67 su 230 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 34 su 136 | 75 su 230 | 0,53, 0,50, 0,48 | 45 su 136 | 82 su 230 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 136 su 136 | 192 su 230 | 0,50, 0,50, 0,50 | 136 su 136 | 230 su 230 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | aperta | 13 su 136 | 37 su 230 | 0,66, 0,60, 0,76 | 18 su 136 | 79 su 230 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,3 P5 | 11 su 136 | 21 su 230 | 0,66, 0,41, 0,87 | 11 su 136 | 22 su 230 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,3 P10 | 16 su 136 | 6 su 230 | 0,61, 0,50, 0,76 | 13 su 136 | 10 su 230 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | aperta | 85 su 136 | 190 su 230 | 0,24, 0,46, 0,60 | 97 su 136 | 197 su 230 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 47 su 136 | 67 su 230 | 0,43, 0,48, 0,65 | 57 su 136 | 13 su 230 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 136 su 136 | 230 su 230 | 0,45, 0,50, 0,50 | 136 su 136 | 230 su 230 |
| linea vera, rumore a moduli conservati | parallele a 5 m | aperta | 19 su 136 | 6 su 230 | 0,77, 0,64, 0,52 | 16 su 136 | 11 su 230 |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,3 P5 | 109 su 136 | 12 su 230 | 0,51, 0,35, 0,51 | 95 su 136 | 6 su 230 |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,3 P10 | 136 su 136 | 202 su 230 | 0,40, 0,43, 0,42 | 136 su 136 | 230 su 230 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | aperta | 45 su 136 | 58 su 230 | 0,62, 0,46, 0,49 | 73 su 136 | 118 su 230 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,3 P5 | 109 su 136 | 143 su 230 | 0,45, 0,48, 0,49 | 108 su 136 | 40 su 230 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,3 P10 | 136 su 136 | 111 su 230 | 0,50, 0,50, 0,50 | 136 su 136 | 230 su 230 |
| linea vera, coppie mescolate | parallele a 5 m | aperta | 35 su 136 | 58 su 230 | 0,43, 0,63, 0,65 | 33 su 136 | 18 su 230 |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,3 P5 | 9 su 136 | 27 su 230 | 0,46, 0,72, 0,64 | 3 su 136 | 9 su 230 |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,3 P10 | 136 su 136 | 73 su 230 | 0,50, 0,50, 0,50 | 136 su 136 | 230 su 230 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | aperta | 109 su 136 | 47 su 230 | 0,43, 0,49, 0,35 | 109 su 136 | 45 su 230 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,3 P5 | 136 su 136 | 101 su 230 | 0,50, 0,50, 0,49 | 136 su 136 | 230 su 230 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,3 P10 | 136 su 136 | 230 su 230 | 0,50, 0,50, 0,50 | 136 su 136 | 230 su 230 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | aperta | 12 su 136 | 8 su 230 | 0,96, 0,57, 0,61 | 13 su 136 | 5 su 230 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P5 | 31 su 136 | 1 su 230 | 0,91, 0,46, 0,64 | 17 su 136 | 0 su 230 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P10 | 50 su 136 | 0 su 230 | 0,88, 0,49, 0,46 | 39 su 136 | 0 su 230 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | aperta | 77 su 136 | 24 su 230 | 0,86, 0,44, 0,24 | 13 su 136 | 5 su 230 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 77 su 136 | 209 su 230 | 0,48, 0,46, 0,46 | 48 su 136 | 230 su 230 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 136 su 136 | 179 su 230 | 0,50, 0,50, 0,50 | 136 su 136 | 230 su 230 |
| C1, maschera da 1.700 Hz | parallele a 5 m | aperta | 72 su 136 | 193 su 230 | 0,47, 0,34, 0,63 | 89 su 136 | 224 su 230 |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P5 | 58 su 136 | 21 su 230 | 0,63, 0,40, 0,67 | 69 su 136 | 103 su 230 |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P10 | 69 su 136 | 45 su 230 | 0,50, 0,45, 0,56 | 63 su 136 | 65 su 230 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | aperta | 65 su 136 | 176 su 230 | 0,49, 0,37, 0,51 | 70 su 136 | 168 su 230 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 36 su 136 | 174 su 230 | 0,49, 0,50, 0,49 | 39 su 136 | 114 su 230 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 32 su 136 | 230 su 230 | 0,50, 0,45, 0,50 | 32 su 136 | 230 su 230 |
| linea vera, 1.701 coppie | parallele a 5 m | aperta | 55 su 136 | 5 su 230 | 0,90, 0,60, 0,25 | 51 su 136 | 2 su 230 |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,3 P5 | 83 su 136 | 72 su 230 | 0,75, 0,34, 0,35 | 80 su 136 | 15 su 230 |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,3 P10 | 74 su 136 | 29 su 230 | 0,65, 0,42, 0,43 | 78 su 136 | 15 su 230 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | aperta | 58 su 136 | 5 su 230 | 0,84, 0,52, 0,36 | 26 su 136 | 5 su 230 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P5 | 61 su 136 | 203 su 230 | 0,45, 0,50, 0,48 | 56 su 136 | 230 su 230 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P10 | 136 su 136 | 212 su 230 | 0,50, 0,50, 0,50 | 136 su 136 | 230 su 230 |
| C1, 1.701 coppie | parallele a 5 m | aperta | 92 su 136 | 153 su 230 | 0,42, 0,53, 0,47 | 98 su 136 | 187 su 230 |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,3 P5 | 86 su 136 | 139 su 230 | 0,36, 0,42, 0,61 | 89 su 136 | 176 su 230 |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,3 P10 | 136 su 136 | 141 su 230 | 0,47, 0,45, 0,48 | 136 su 136 | 230 su 230 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | aperta | 75 su 136 | 181 su 230 | 0,51, 0,46, 0,40 | 74 su 136 | 158 su 230 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P5 | 42 su 136 | 101 su 230 | 0,49, 0,50, 0,50 | 41 su 136 | 84 su 230 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P10 | 136 su 136 | 160 su 230 | 0,50, 0,50, 0,50 | 136 su 136 | 230 su 230 |

## 6. Il complesso intorno a P140: componenti connesse

Celle accese (punteggio positivo dopo b/a, Track e P) unite a 4 vicini, quote fino a 100 m. Per ogni mappa: celle accese in percentuale fra 0 e 100 m, numero di componenti, la più massiccia in assoluto e la più massiccia che tocca P134-146 (fino a 100 m).

| serie | fianchi | mappa | accese % | componenti | la più massiccia | quella che tocca P134-146 |
|---|---|---|---|---|---|---|
| linea vera, banco centrale | parallele a 5 m | b/a 0,3 P5 | 27,6 | 99 | P44-106, 3,2-28,8 m, 1483 celle | P127-148, 1,2-10,8 m, 294 celle |
| linea vera, banco centrale | parallele a 5 m | b/a 0,3 P10 | 10,2 | 49 | P45-93, 87,2-93,8 m, 338 celle | P127-139, 1,8-4,2 m, 72 celle |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,3 P5 | 4,5 | 47 | P72-79, 84,8-90,8 m, 74 celle | P129-140, 56,2-63,8 m, 118 celle |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,1 | 1 | P130-140, 60,8-61,2 m, 22 celle | P130-140, 60,8-61,2 m, 22 celle |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,3 P5 | 19,4 | 95 | P38-61, 9,2-28,8 m, 490 celle | P129-141, 40,8-47,2 m, 128 celle |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,3 P10 | 5,8 | 31 | P38-61, 10,2-20,8 m, 326 celle | P132-141, 45,8-46,8 m, 30 celle |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,3 P5 | 2,2 | 33 | P63-73, 90,2-95,2 m, 76 celle | P128-135, 10,8-11,8 m, 23 celle |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,1 | 2 | P63-72, 90,8-90,8 m, 10 celle | - |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,3 P5 | 12,8 | 78 | P43-75, 75,8-86,2 m, 342 celle | P127-137, 87,8-96,8 m, 158 celle |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,3 P10 | 2,9 | 17 | P70-86, 90,8-98,8 m, 224 celle | P128-137, 91,8-93,8 m, 50 celle |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 2,4 | 31 | P77-87, 57,8-64,2 m, 105 celle | P138-143, 3,2-5,8 m, 31 celle |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,1 | 2 | P77-86, 57,8-57,8 m, 10 celle | - |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,3 P5 | 17,5 | 102 | P74-104, 47,2-64,8 m, 617 celle | P131-148, 26,8-34,8 m, 189 celle |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,3 P10 | 5,3 | 23 | P54-70, 93,2-99,8 m, 192 celle | P132-148, 28,8-31,8 m, 94 celle |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 4,0 | 30 | P30-48, 2,2-10,8 m, 232 celle | P143-147, 71,2-74,2 m, 35 celle |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 1,2 | 5 | P30-48, 2,8-9,2 m, 195 celle | - |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,3 P5 | 29,6 | 125 | P29-64, 27,8-48,8 m, 882 celle | P136-145, 30,2-35,8 m, 81 celle |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,3 P10 | 11,6 | 64 | P29-48, 4,2-13,2 m, 282 celle | - |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,3 P5 | 4,4 | 48 | P81-94, 66,2-80,8 m, 218 celle | - |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,3 | 4 | P81-92, 71,2-72,8 m, 46 celle | - |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,3 P5 | 7,8 | 61 | P32-39, 18,2-28,8 m, 148 celle | P139-146, 26,8-38,8 m, 166 celle |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,3 P10 | 1,3 | 8 | P69-82, 60,8-64,8 m, 105 celle | - |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,3 P5 | 1,2 | 16 | P93-102, 41,8-48,2 m, 100 celle | - |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,0 | 0 | - | - |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P5 | 27,2 | 86 | P43-88, 47,8-85,8 m, 1694 celle | P132-145, 1,8-12,2 m, 191 celle |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P10 | 10,5 | 42 | P44-88, 67,8-77,2 m, 519 celle | P132-145, 6,2-9,2 m, 89 celle |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 4,3 | 45 | P43-48, 54,2-60,8 m, 81 celle | P138-145, 1,8-3,8 m, 31 celle |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,2 | 3 | P66-76, 59,2-60,8 m, 41 celle | - |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P5 | 18,5 | 103 | P27-56, 9,2-28,2 m, 721 celle | P128-140, 77,2-87,2 m, 172 celle |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P10 | 5,0 | 29 | P27-55, 13,8-25,2 m, 467 celle | P128-140, 81,8-84,8 m, 72 celle |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 3,1 | 34 | P38-57, 19,2-30,8 m, 229 celle | P127-138, 15,2-20,2 m, 70 celle |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,3 | 2 | P38-53, 19,8-21,8 m, 76 celle | P127-137, 18,8-19,2 m, 21 celle |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,3 P5 | 27,6 | 99 | P44-106, 3,2-28,8 m, 1484 celle | P127-148, 1,2-10,8 m, 298 celle |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,3 P10 | 10,4 | 48 | P45-93, 84,2-93,8 m, 428 celle | P131-146, 6,8-8,8 m, 68 celle |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P5 | 4,5 | 47 | P72-79, 84,8-90,8 m, 74 celle | P129-140, 56,2-63,8 m, 118 celle |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,1 | 1 | P130-140, 60,8-61,2 m, 22 celle | P130-140, 60,8-61,2 m, 22 celle |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,3 P5 | 19,6 | 96 | P38-61, 9,2-28,8 m, 490 celle | P129-141, 40,8-47,2 m, 128 celle |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,3 P10 | 5,9 | 31 | P38-61, 10,2-20,8 m, 326 celle | P132-141, 45,8-46,8 m, 30 celle |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P5 | 2,2 | 34 | P63-73, 90,2-95,2 m, 76 celle | P128-135, 10,8-11,8 m, 23 celle |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,1 | 2 | P63-72, 90,8-90,8 m, 10 celle | - |

## 7. La massa della striscia P131-143 della linea vera contro le finestre dei controlli

Per ogni controllo, quante delle sue 137 finestre da 13 posizioni (fra 0 e 35 m, stessa mappa) hanno massa uguale o maggiore di quella della striscia della linea vera, e la massa della sua finestra migliore.

| fianchi | mappa | massa vera | controllo | finestre uguali o migliori | massa della migliore | massa a P131 |
|---|---|---|---|---|---|---|
| parallele a 5 m | b/a 0,3 P5 | 0,631 | controllo C1, 138 m a nord | 17 su 137 | 1,087 | 0,275 |
| parallele a 5 m | b/a 0,3 P5 | 0,631 | linea vera, rumore a moduli conservati | 80 su 137 | 2,186 | 0,580 |
| parallele a 5 m | b/a 0,3 P5 | 0,631 | linea vera, coppie mescolate | 0 su 137 | 0,585 | 0,529 |
| parallele a 5 m | b/a 0,3 P5 | 0,631 | linea vera, fetta a meno 19.750 Hz | 31 su 137 | 1,052 | 0,125 |
| parallele a 5 m | b/a 0,3 P5 | 0,631 | linea vera, fetta a più 19.750 Hz | 25 su 137 | 1,355 | 0,950 |
| parallele a 5 m | b/a 0,3 P5 | 0,631 | C1, maschera da 1.700 Hz | 28 su 137 | 1,491 | 0,271 |
| parallele a 5 m | b/a 0,3 P5 | 0,631 | C1, 1.701 coppie | 18 su 137 | 1,088 | 0,276 |
| parallele a 5 m | b/a 0,3 P10 | 0,235 | controllo C1, 138 m a nord | 31 su 137 | 0,898 | 0,000 |
| parallele a 5 m | b/a 0,3 P10 | 0,235 | linea vera, rumore a moduli conservati | 76 su 137 | 1,684 | 0,000 |
| parallele a 5 m | b/a 0,3 P10 | 0,235 | linea vera, coppie mescolate | 0 su 137 | 0,000 | 0,000 |
| parallele a 5 m | b/a 0,3 P10 | 0,235 | linea vera, fetta a meno 19.750 Hz | 13 su 137 | 0,414 | 0,000 |
| parallele a 5 m | b/a 0,3 P10 | 0,235 | linea vera, fetta a più 19.750 Hz | 25 su 137 | 0,588 | 0,348 |
| parallele a 5 m | b/a 0,3 P10 | 0,235 | C1, maschera da 1.700 Hz | 36 su 137 | 1,090 | 0,032 |
| parallele a 5 m | b/a 0,3 P10 | 0,235 | C1, 1.701 coppie | 31 su 137 | 0,898 | 0,000 |
| miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,064 | controllo C1, 138 m a nord | 28 su 137 | 0,240 | 0,036 |
| miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,064 | linea vera, rumore a moduli conservati | 63 su 137 | 0,278 | 0,009 |
| miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,064 | linea vera, coppie mescolate | 13 su 137 | 0,115 | 0,000 |
| miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,064 | linea vera, fetta a meno 19.750 Hz | 27 su 137 | 0,200 | 0,034 |
| miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,064 | linea vera, fetta a più 19.750 Hz | 68 su 137 | 0,948 | 0,116 |
| miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,064 | C1, maschera da 1.700 Hz | 51 su 137 | 0,736 | 0,132 |
| miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,064 | C1, 1.701 coppie | 28 su 137 | 0,241 | 0,036 |
| miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | controllo C1, 138 m a nord | 137 su 137 | 0,000 | 0,000 |
| miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | linea vera, rumore a moduli conservati | 137 su 137 | 0,000 | 0,000 |
| miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | linea vera, coppie mescolate | 137 su 137 | 0,000 | 0,000 |
| miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | linea vera, fetta a meno 19.750 Hz | 137 su 137 | 0,000 | 0,000 |
| miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | linea vera, fetta a più 19.750 Hz | 137 su 137 | 0,697 | 0,000 |
| miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | C1, maschera da 1.700 Hz | 137 su 137 | 0,170 | 0,023 |
| miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,000 | C1, 1.701 coppie | 137 su 137 | 0,000 | 0,000 |

## 8. Contro la figura a P=10 che ha pubblicato il 4 dicembre

La sua figura è letta dai colori (0-50 m). La sua quota z vale la nostra z più dz. Spearman sulle celle, frazione delle sue celle accese che sono accese anche da noi (e la frazione di celle accese nella nostra mappa, cioè il caso), e quanti dei 133 scorrimenti circolari lungo la linea fanno uguale o meglio. Primario dz = 2,5 m. In fondo il dz con lo Spearman più alto fra 0 e 6 m.

| serie | fianchi | mappa | Spearman | scorrimenti uguali o migliori | sue accese, accese da noi | caso | scorrimenti, copertura | dz migliore |
|---|---|---|---|---|---|---|---|---|
| linea vera, banco centrale | parallele a 5 m | b/a 0,3 P10 | 0,02 | 52 su 134 | 0,16 | 0,14 | 62 su 134 | 5,5 m: 0,05 |
| linea vera, banco centrale | parallele a 5 m | b/a 0,3 P5 | -0,01 | 63 su 134 | 0,30 | 0,33 | 66 su 134 | 0,0 m: 0,05 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,3 P10 | nan | 0 su 134 | 0,00 | 0,00 | 134 su 134 | 0,0 m: nan |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,3 P5 | -0,05 | 114 su 134 | 0,01 | 0,04 | 115 su 134 | 6,0 m: 0,00 |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,3 P10 | 0,04 | 38 su 134 | 0,10 | 0,06 | 40 su 134 | 5,0 m: 0,07 |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,3 P5 | 0,09 | 6 su 134 | 0,31 | 0,21 | 5 su 134 | 0,0 m: 0,10 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,3 P10 | nan | 0 su 134 | 0,00 | 0,00 | 134 su 134 | 0,0 m: nan |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,00 | 37 su 134 | 0,02 | 0,02 | 38 su 134 | 3,5 m: 0,01 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,3 P10 | -0,04 | 134 su 134 | 0,00 | 0,02 | 134 su 134 | 0,0 m: -0,00 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,3 P5 | -0,02 | 80 su 134 | 0,09 | 0,11 | 77 su 134 | 6,0 m: 0,00 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | nan | 0 su 134 | 0,00 | 0,00 | 134 su 134 | 0,0 m: nan |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,05 | 17 su 134 | 0,06 | 0,03 | 15 su 134 | 1,0 m: 0,06 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,3 P10 | -0,04 | 109 su 134 | 0,01 | 0,03 | 110 su 134 | 4,0 m: -0,02 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,3 P5 | 0,01 | 51 su 134 | 0,19 | 0,18 | 52 su 134 | 2,0 m: 0,02 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | -0,05 | 134 su 134 | 0,00 | 0,02 | 134 su 134 | 5,5 m: -0,02 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | -0,04 | 110 su 134 | 0,03 | 0,06 | 114 su 134 | 4,0 m: -0,03 |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,3 P10 | 0,01 | 58 su 134 | 0,17 | 0,16 | 62 su 134 | 4,5 m: 0,03 |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,3 P5 | -0,04 | 99 su 134 | 0,28 | 0,36 | 115 su 134 | 0,0 m: 0,01 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,3 P10 | nan | 0 su 134 | 0,00 | 0,00 | 134 su 134 | 0,0 m: nan |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,3 P5 | -0,03 | 102 su 134 | 0,02 | 0,04 | 101 su 134 | 0,0 m: 0,00 |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,3 P10 | -0,02 | 134 su 134 | 0,00 | 0,00 | 134 su 134 | 0,0 m: -0,02 |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,3 P5 | 0,03 | 10 su 134 | 0,13 | 0,10 | 15 su 134 | 3,5 m: 0,05 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,3 P10 | nan | 0 su 134 | 0,00 | 0,00 | 134 su 134 | 0,0 m: nan |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,05 | 28 su 134 | 0,03 | 0,01 | 28 su 134 | 0,0 m: 0,07 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P10 | -0,01 | 68 su 134 | 0,08 | 0,09 | 67 su 134 | 0,0 m: 0,03 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P5 | 0,01 | 51 su 134 | 0,29 | 0,28 | 53 su 134 | 0,0 m: 0,05 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | -0,01 | 134 su 134 | 0,00 | 0,00 | 134 su 134 | 0,0 m: 0,03 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,00 | 73 su 134 | 0,05 | 0,04 | 74 su 134 | 3,0 m: 0,02 |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P10 | -0,08 | 134 su 134 | 0,00 | 0,06 | 134 su 134 | 6,0 m: -0,02 |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P5 | 0,03 | 37 su 134 | 0,22 | 0,18 | 34 su 134 | 0,0 m: 0,07 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,01 | 44 su 134 | 0,01 | 0,01 | 47 su 134 | 0,0 m: 0,04 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,09 | 7 su 134 | 0,10 | 0,04 | 7 su 134 | 2,5 m: 0,09 |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,3 P10 | 0,02 | 53 su 134 | 0,16 | 0,15 | 65 su 134 | 5,5 m: 0,05 |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,3 P5 | -0,01 | 63 su 134 | 0,30 | 0,33 | 67 su 134 | 0,0 m: 0,05 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P10 | nan | 0 su 134 | 0,00 | 0,00 | 134 su 134 | 0,0 m: nan |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P5 | -0,05 | 114 su 134 | 0,01 | 0,04 | 115 su 134 | 6,0 m: 0,00 |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,3 P10 | 0,04 | 38 su 134 | 0,10 | 0,06 | 40 su 134 | 5,0 m: 0,07 |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,3 P5 | 0,09 | 6 su 134 | 0,31 | 0,21 | 5 su 134 | 0,0 m: 0,09 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P10 | nan | 0 su 134 | 0,00 | 0,00 | 134 su 134 | 0,0 m: nan |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P5 | -0,00 | 37 su 134 | 0,02 | 0,02 | 38 su 134 | 3,5 m: 0,01 |

## 9. Luminosità di lato

Spearman fra la mappa e la luminosità di lato prevista dalla sola ampiezza (W=1300, kappa 1, celle da 8 m in giù) e quanti dei scorrimenti lungo la linea fanno uguale o meglio.

| serie | fianchi | mappa | Spearman | scorrimenti uguali o migliori |
|---|---|---|---|---|
| linea vera, banco centrale | parallele a 5 m | aperta | 0,18 | 0 su 134 |
| linea vera, banco centrale | parallele a 5 m | b/a 0,3 P5 | 0,09 | 0 su 134 |
| linea vera, banco centrale | parallele a 5 m | b/a 0,3 P10 | 0,05 | 5 su 134 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | aperta | 0,17 | 0 su 134 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,06 | 6 su 134 |
| linea vera, banco centrale | miei fianchi del 1 dicembre | b/a 0,3 P10 | -0,02 | 96 su 134 |
| controllo C1, 138 m a nord | parallele a 5 m | aperta | 0,14 | 3 su 134 |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,3 P5 | 0,09 | 40 su 134 |
| controllo C1, 138 m a nord | parallele a 5 m | b/a 0,3 P10 | 0,06 | 63 su 134 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | aperta | 0,23 | 0 su 134 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,07 | 31 su 134 |
| controllo C1, 138 m a nord | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,03 | 21 su 134 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | aperta | 0,26 | 0 su 134 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,3 P5 | 0,11 | 0 su 134 |
| linea vera, fetta a meno 19.750 Hz | parallele a 5 m | b/a 0,3 P10 | 0,06 | 0 su 134 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | aperta | 0,26 | 0 su 134 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,01 | 80 su 134 |
| linea vera, fetta a meno 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,00 | 99 su 134 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | aperta | 0,15 | 0 su 134 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,3 P5 | 0,03 | 33 su 134 |
| linea vera, fetta a più 19.750 Hz | parallele a 5 m | b/a 0,3 P10 | 0,03 | 61 su 134 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | aperta | 0,14 | 0 su 134 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,03 | 20 su 134 |
| linea vera, fetta a più 19.750 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | -0,01 | 86 su 134 |
| linea vera, rumore a moduli conservati | parallele a 5 m | aperta | -0,04 | 121 su 134 |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,3 P5 | -0,03 | 114 su 134 |
| linea vera, rumore a moduli conservati | parallele a 5 m | b/a 0,3 P10 | -0,04 | 116 su 134 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | aperta | -0,03 | 123 su 134 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,3 P5 | -0,07 | 131 su 134 |
| linea vera, rumore a moduli conservati | miei fianchi del 1 dicembre | b/a 0,3 P10 | -0,02 | 100 su 134 |
| linea vera, coppie mescolate | parallele a 5 m | aperta | 0,02 | 47 su 134 |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,3 P5 | 0,01 | 72 su 134 |
| linea vera, coppie mescolate | parallele a 5 m | b/a 0,3 P10 | 0,04 | 37 su 134 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | aperta | -0,07 | 127 su 134 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,3 P5 | -0,00 | 81 su 134 |
| linea vera, coppie mescolate | miei fianchi del 1 dicembre | b/a 0,3 P10 | nan | 0 su 134 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | aperta | 0,20 | 0 su 134 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P5 | 0,12 | 0 su 134 |
| linea vera, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P10 | 0,08 | 0 su 134 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | aperta | 0,22 | 0 su 134 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,07 | 0 su 134 |
| linea vera, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,00 | 71 su 134 |
| C1, maschera da 1.700 Hz | parallele a 5 m | aperta | 0,19 | 10 su 134 |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P5 | 0,13 | 28 su 134 |
| C1, maschera da 1.700 Hz | parallele a 5 m | b/a 0,3 P10 | 0,11 | 31 su 134 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | aperta | 0,19 | 0 su 134 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,05 | 6 su 134 |
| C1, maschera da 1.700 Hz | miei fianchi del 1 dicembre | b/a 0,3 P10 | -0,04 | 97 su 134 |
| linea vera, 1.701 coppie | parallele a 5 m | aperta | 0,18 | 0 su 134 |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,3 P5 | 0,09 | 0 su 134 |
| linea vera, 1.701 coppie | parallele a 5 m | b/a 0,3 P10 | 0,06 | 0 su 134 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | aperta | 0,17 | 0 su 134 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,06 | 6 su 134 |
| linea vera, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P10 | -0,02 | 96 su 134 |
| C1, 1.701 coppie | parallele a 5 m | aperta | 0,14 | 3 su 134 |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,3 P5 | 0,09 | 39 su 134 |
| C1, 1.701 coppie | parallele a 5 m | b/a 0,3 P10 | 0,07 | 62 su 134 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | aperta | 0,23 | 0 su 134 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P5 | 0,07 | 32 su 134 |
| C1, 1.701 coppie | miei fianchi del 1 dicembre | b/a 0,3 P10 | 0,03 | 15 su 134 |

## 10. Aggiunto dopo il sigillo, non previsto: il punto più luminoso della sua figura
Il punto più luminoso della sua figura sta a P29 e 29,75 m (nostra quota circa 32 m), dentro la sua seconda componente per massa (P6-35, 26-34 m), non nella prima (P127-147, 8-20 m). Nelle nostre mappe c'è una striscia chiara intorno a P30-35 e 27-40 m (figura `fig/filtrate_P10_it.png`).
Massa della finestra P25-37 fra 26 e 42 m, b/a 0,3, F1 (`prog/dopo_il_sigillo_massimo.py`, `esiti/DOPO_IL_SIGILLO_massimo.json`). Finestra scelta guardando la sua figura e la nostra (`fig/filtrate_P10_it.png`), nessuna probabilità sopra.

| serie | P=10 massa | P=10 rango su 136 | P=5 massa | P=5 rango |
|---|---|---|---|---|
| linea vera, banco centrale | 1,388 | 3 | 1,568 | 2 |
| C1 | 0,152 | 5 | 0,278 | 15 |
| rumore | 0,245 | 53 | 0,324 | 90 |
| coppie mescolate | 0,000 | 136 | 0,099 | 28 |
| fetta a meno 19.750 Hz | 0,000 | 136 | 0,076 | 84 |
| fetta a più 19.750 Hz | 0,000 | 136 | 0,000 | 136 |
| linea vera, maschera da 1.700 Hz | 0,000 | 136 | 0,276 | 76 |

Quindi il suo punto più luminoso lo ritroviamo nel banco centrale (alla stessa finestra massa 9,1 volte quella di C1 e 5,7 volte quella del rumore, e nessuna finestra dei controlli in quella banda la raggiunge), non nelle fette, non con la maschera da 1.700 Hz, non con le coppie mescolate.
Ma (smontatore, `smontatore/sez10b.py`) senza scegliere la finestra il riquadro più pesante di 13 posizioni per 16 m vale 1,504 sulla linea vera (P23-35, 29,75-45,75 m) e 1,358 sul rumore (altrove, 0,90); su C1 il massimo della banda cade a P28, nello stesso punto. Il massimo della singola cella sta a P9 e 98,75 m (P=10) e a P7 e 100,25 m (P=5); per massa su 13 posizioni per 16 m il massimo della nostra mappa a P=10 è invece lì, P23-35. Non abbiamo provato se la feature a P30 segue la luminosità di lato.

## 11. Addendum dopo lo smontatore (6/12/2026)
La variante C (1.701 coppie) usava un kz con 1.700 colonne: la libreria leggeva 1 valore oltre la fine. Corretto in `prog/analisi_k1700.py` (l'originale sigillato resta in `analisi_k1700.v1_sigillata.py`, le mappe vecchie in `mappe_v1_variante_C_kz_corto/`, le letture vecchie in `esiti/LETTURE_k1700.v1_prima_dell_addendum_kz.json`), rifatte mappe e letture. Cambiano le terze cifre, gli esiti no. Rapporto dello smontatore in `smontatore/RAPPORTO.md`.
