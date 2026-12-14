# Banco con scarto di 2 Hz e passo di 1 Hz sulla linea GCF5-GCF6 (4/12/2026)

Scritto e sigillato prima di lanciare il tracking a 2 Hz. Risponde alla richiesta di Seyfzadeh sotto il video
(commento del 3/12/2026 22:28 UTC, modificato alle 22:54): rifare la stessa immagine del 3 dicembre cambiando solo il banco,
«cut at 2 Hz and move 1 Hz», cioè coppie sovrapposte al 50%, con i filtri aperti.

## Cosa cambia, e solo questo
Il 3 dicembre la coppia numero i era (look i, look i+1): scarto di 1 Hz fra le 2 maschere, passo di 1 Hz. Oggi la coppia i è
(look i, look i+2): scarto di 2 Hz, passo di 1 Hz. I look sono gli stessi 3.361 (maschere rettangolari da 1.772,85 Hz, 1 per Hz,
niente deramp), quindi le coppie diventano 3.359. Lettura mia delle sue parole: «cut» è la distanza fra le 2 maschere della
coppia, «leap» lo spostamento da una coppia alla successiva.

Resta tutto il resto: scena ICEYE X50, linea GCF5-GCF6 con le 149 posizioni, registrazione 128x128 poi 24x32, fianchi F1
(2 parallele a 5 m, mediana geometrica) per la figura, finestra 1.990, 2 componenti, filtri aperti (per ogni cella il punteggio
più alto fra le finestre), numeri d'onda lineari del 3 dicembre (il passo fra le coppie non cambia; la mezza coppia di differenza
è una costante e ruota solo la base del fit).

Codice: `prog/traccia_gap.py`. Controllo già fatto prima del sigillo: con scarto 1 ridà il tracking del 3 dicembre sulle coppie
1000-1111 con differenza massima 9e-16 pixel.

## Lanci
Scarto 2 Hz, K = 3360 look, 28 processi: linea vera banco centrale, controllo C1 (138 m a nord) banco centrale, linea vera a
-19.750 Hz, linea vera a +19.750 Hz.

## Cosa leggo
1. Somma. Per ogni posizione, correlazione di Pearson lungo le coppie fra lo spostamento a 2 Hz y2(i) e la somma y1(i)+y1(i+1)
   degli spostamenti del 3 dicembre (riquadro centrale, azimut e range separati, pixel grezzi). Riporto mediana, minimo e massimo.
2. Mappa nuova contro mappa del 3 dicembre (banco centrale, F1, finestra 1.990, filtri aperti): Spearman su tutte le celle fra
   0 e 100 m, fra 8 e 100 m, e sulle mappe normalizzate per quota. Lo stesso per C1 e per le 2 fette.
3. Mappa nuova contro la sua figura X50 del 25 novembre riletta dai colori, fra 8 e 100 m, con lo scorrimento lungo la linea
   (stessa funzione del 3 dicembre, che aveva dato 0,60).
4. Le 4 statistiche della sagoma (`sagome.tutte`, sagome A, B, C) sulla mappa nuova, per i 3 banchi, con i fianchi F1 e F3,
   accanto agli stessi numeri ricalcolati sulle mappe del 3 dicembre.
5. Figura: gli stessi 4 pannelli del 3 dicembre con la mappa nuova, stessa scala di colore del 3 dicembre, più una figura a
   2 pannelli con la mappa del 3 dicembre accanto alla nuova.

## Previsione, scritta prima
Se lo spostamento che la registrazione misura si somma da una coppia alla successiva, la serie a 2 Hz è la somma di 2 termini
vicini di quella a 1 Hz. Le oscillazioni che il fit cerca hanno periodi di decine o centinaia di coppie, quindi la somma le
raddoppia senza cambiarne la forma e il punteggio, che è normalizzato, resta quasi lo stesso. Prevedo: correlazione del punto 1
con mediana sopra 0,9; Spearman del punto 2 sopra 0,9 sul banco centrale; esiti del punto 4 uguali a quelli del 3 dicembre.
Se va diversamente lo scrivo.

## Cosa non è
Non rifà la regola di lettura sigillata il 3 dicembre su P131 (40 varianti, controlli a nord e rumore). Non prova scarti più
grandi (ha citato 88 Hz) né passi diversi. Non cambia i filtri.
