# 3 dicembre 2026, il muro finto attraverso i filtri in serie

Ripresa ICEYE X50 (prodotto 4806740), banco rettangolare a 1 Hz con 3.360 coppie, linea di controllo su terreno aperto con 61 posizioni,
62 metri in media a nord della linea GCF5-GCF6 di Seyfzadeh. Il muro finto è una fila di 485 punti, 1 per ogni campione di range, tutti
sulla stessa linea di azimut, con una fase a caso per punto, a 10 o a 30 volte l'rms della striscia. Nei file "righe" vuol dire pixel di
azimut, cioè colonne del TIFF. Il "rapporto di fascia" è la media del punteggio entro 5,5 metri dalla quota prevista divisa per la fascia
più forte della stessa larghezza che la linea mostra senza muro, a qualunque quota.

## 1. Prima serie, addendum C, sigillata alle 7.45.07 UTC
Il criterio contava le celle accese nella fascia prevista, almeno il 50% e almeno il doppio che senza muro, con il massimo del profilo entro
2 metri dalla quota prevista. Alla regolazione principale della mia replica (finestra 1.990, b/a sopra 0,10, persistenza 10, sostegno dei vicini 8) è fallita
in 2 previsioni su 3. Muro a 30 volte l'rms a 330 pixel, celle accese 22,1% contro 37,7% senza muro, massimo a 36,75 metri. Muro a 30 volte
a 927 pixel, 33,9% contro 29,5%, massimo a 95,25 metri. Avverata quella a 10 volte a 330 pixel, dove bastava una frazione più alta che senza muro, 53,3% contro 37,7%.
Era una misura scelta male. Alla regolazione più larga, dove la fascia c'è, le celle accese passano solo da 69,9% a 71,0% mentre il
punteggio medio sale di 6,7 volte. Non l'avevo provata prima sul caso in cui l'effetto era già noto.

## 2. Analisi esplorativa C2, fatta dopo aver visto la prima serie
Tabelle in `TABELLE_C2_esplorativa.md`. L'addendum C3 riporta i suoi conteggi così come li avevo allora, con il muro a 30 volte 121 combinazioni
sopra soglia su 270 a 330 pixel e 116 a 927. Vanno corretti. Dentro ci sono 32 e 34 combinazioni in cui la fascia senza muro è vuota, e con
la fascia senza muro non vuota sono 89 e 82. Inoltre il criterio del 1 dicembre chiedeva anche il massimo del profilo entro 2 metri, e in C2 non l'ho applicato.

## 3. Seconda serie, addendum C3, sigillata alle 8.04.22 UTC
Calcolo dalle 8.04.28 alle 8.14.19 UTC. Muro nuovo a 627 pixel di azimut (41,2 metri), quota prevista 62,9 metri. Controllo dello
strumento, il muro a 330 pixel rifatto con lo stesso lanciatore ridà gli stessi spostamenti del 1 dicembre, scarto 0.

| Previsione sigillata | Esito |
|---|---|
| 1. Regolazione principale, 30 volte, fascia di 5,5 metri almeno il doppio che senza muro | Avverata, 18,35 volte |
| 2. Stessa regolazione, 30 volte, fascia sopra il 95° percentile delle fasce senza muro a tutte le quote | Avverata, 0,00320 contro 0,00074, e 3,91 volte la fascia più forte senza muro |
| 3. Sulle 270 combinazioni di b/a, persistenza, settore, partenza condivisa e vicini, fascia di 1,5 metri almeno il doppio nell'80% di quelle non vuote senza muro | Non avverata, 53 su 106. Tutte le 52 con b/a sopra 0,10 e 0,20, 1 su 54 da 0,30 in su |
| 4. Regolazione principale, 10 volte, fascia di 5,5 metri almeno 1,3 volte | Avverata, 4,44 volte |

La fascia di 5,5 metri contiene anche le copie che la correzione dei fianchi mette 4 metri sopra e sotto. Il massimo del profilo cade
a 62,75 metri con il muro a 30 volte e a 63,25 con quello a 10 volte, un dato che non era fra le previsioni. La previsione 4 è avverata, ma rispetto
alla fascia più forte senza muro il muro a 10 volte vale 0,95, cioè quanto le fasce naturali più forti della linea. Il 18,35 della previsione
1 è alto anche perché a 62,9 metri la linea senza muro è tranquilla.

## 4. Letto dopo, senza previsioni (C4 e C5)
Rapporto di fascia alla regolazione principale, finestra 1.990. Muro a 30 volte, 3,40 a 330 pixel con il massimo a 36,75 metri, vicino alla
copia che la correzione dei fianchi mette a 40 pixel, 3,44 a 927 pixel con il massimo a 95,25, 3,91 a 627 pixel. Muro a 10 volte, 2,00 a
330 pixel e 0,95 a 627.

Per questa ripresa Seyfzadeh dichiara P=2 e i filtri M e T aperti. Nella mia replica sono sostegno dei vicini 2, persistenza 1 e modi aperti. Il b/a sopra
0,10, la partenza condivisa e il settore aperti sono una scelta mia.

| Muro a 30 volte | finestra 1.990 | finestra 2.500 | quota prevista |
|---|---|---|---|
| 330 pixel | 4,04, massimo a 32,75 m | 4,24, massimo a 33,25 m | 33,1 m |
| 627 pixel | 4,00, massimo a 62,75 m | 3,78, massimo a 59,75 m | 62,9 m |
| 927 pixel | 3,77, massimo a 95,25 m | 3,96, massimo a 94,75 m | 93,0 m |

A 10 volte, finestra 1.990, 1,81 a 330 pixel e 1,08 a 627. Con persistenza 10 e 8 vicini a finestra 2.500 le 3 fasce a 30 volte perdono
dal 72 all'86% del punteggio rispetto alla regolazione dichiarata per X50, e il rapporto di fascia scende a 1,74, 2,11 e 1,09.

Nella fascia di 1,5 metri, da b/a 0,30 in su, fra le combinazioni in cui la fascia senza muro non è vuota, il punteggio raddoppia in 45 su 46 a 330 pixel, in 34 su 38 a 927 e in 1 su 54
a 627. La causa di questa differenza non l'ho verificata. Nella fascia di 5,5 metri il muro a 30 volte raddoppia il punteggio in tutte le
combinazioni non vuote senza muro, a tutte e 3 le distanze.

## 5. Limiti
- Nella ripresa niente è allineato come il muro. Nei 485 campioni di range della linea di controllo la scena ha singoli pixel fino a 259
  volte l'rms, ma mai più di 9 sopra le 30 volte sulla stessa linea di azimut. Sulla striscia intera, 1.536 campioni di range,
  fino a 828 volte l'rms e fino a 19 pixel sopra le 30 volte sulla stessa linea.
- In una prova piccola (5 posizioni, 1.400 coppie), con la stessa fase su tutti i punti invece di una a caso per punto, l'oscillazione nella
  componente in range dei vettori non sale sopra quella della scena, a tutte e 3 le dimensioni del riquadro provate.
- La correzione dei fianchi è la mia (a 40 pixel, mediana di 3 posizioni per lato), la sua usa 10 riquadri per lato. La mia baseline è
  cumulativa dal centro del banco, Seyfzadeh scrive che la sua è incrementale.
- 1 ripresa, 1 linea di controllo, la mia lettura dei suoi filtri.

## 6. Cosa si può dire e cosa no
Si può dire che nella mia replica, a queste regolazioni, i filtri in serie indeboliscono la fascia di un muro finto a 30 volte l'rms e non
la tolgono. Non si può dire che i filtri non la tolgano mai, che un muro a 10 volte si distingua dalle fasce naturali, né che questo spieghi
le figure di Seyfzadeh.

## File
`ADDENDUM_C.md` e `ADDENDUM_C3.md` con i sigilli, `TABELLE_C.md`, `TABELLE_C2_esplorativa.md`, `TABELLE_C3.md`, `TABELLE_C4_riassunto.md`,
`TABELLE_C5_regolazione_x50.md` (finestra 1.990), `TABELLE_C5_regolazione_x50_W2500.md`. Il codice è in `codice_3_dicembre.zip`, con lo
stesso albero di cartelle delle impronte.
