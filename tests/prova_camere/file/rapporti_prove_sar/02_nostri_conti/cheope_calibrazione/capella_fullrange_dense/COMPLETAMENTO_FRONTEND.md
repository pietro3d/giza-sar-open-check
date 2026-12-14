# Front-end completo, 5 settembre 2026

Alle 13:28:51 UTC sono terminati tutti e quattro i rami full-range: 1004 e
0916, ciascuno nei due segni della convenzione spettrale. Ogni ramo contiene
513 immagini complesse di 2048 x 512 pixel. Non sono state usate etichette
di camere per scegliere segno, filtri o finestre.

## Controlli numerici

Il protocollo originale e `RUN_PROTOCOL.json`, SHA256
`0bad3f2244597af0fe5c17738f545f03b5e596a5b30ddeac068992a6d5141a59`.
I cinque test dell'adapter sono stati rieseguiti indipendentemente dal
coordinatore prima del calcolo reale. Confrontano anche tutte le 513
finestre sintetiche con IFFT2 diretta, padding finale, ROI non nulla,
entrambi i segni, ripresa e rifiuto di checkpoint alterati.

Per ciascun ramo reale, i look prefissati 0, 1, 255, 256, 511, 512 sono
stati confrontati con l'inversa full-range indipendente a blocchi.
Coordinate e segno devono coincidere; tolleranza temporale 1e-12 s;
tolleranza relativa L2 complessa 2e-6, fissata prima dei risultati.
Non e stato adattato alcun guadagno, fase o spostamento.

| Ramo | Massimo errore L2 relativo sui sei look | Esito |
| --- | ---: | --- |
| 1004/sign_plus | 2.825441025072185e-7 | Superato |
| 1004/sign_minus | 2.8251080663625374e-7 | Superato |
| 0916/sign_plus | 2.558582076715112e-7 | Superato |
| 0916/sign_minus | 2.560265819805525e-7 | Superato |

I file `SCENA/SEGNO/manifest.json` contengono completezza, hash dei
prodotti, sorgenti, metadati, spettro di ingresso e firma dei parametri.
`VERIFICA_6_LOOK.json` contiene ogni confronto e gli hash dei riferimenti.
Gli otto hash di questi documenti sono nella ricevuta `COMPLETAMENTO.json`.

## Ripresa dopo WSL

L'ultimo ramo e ripartito dal look379, dopo verifica SHA256
dell'accumulatore, senza rifare i primi tre rami e senza cambiare il codice
numerico congelato. Il wrapper operativo e i log sono in
`ripresa_20260905/`. Il limite temporaneo di cgroup e stato 10 GiB massimo,
swap disabilitato, soft limit iniziale 8 GiB poi 9.5 GiB autorizzati.
Sono rimasti invariati due worker, riserva globale di RAM di 15 GiB e
gate su C: 22 GiB prima del job, 20 GiB a ogni look committato.
L'aumento del solo limite soft e registrato in `MEMORY_HIGH_CHANGE.json`.
Nessun limite OOM e stato raggiunto nell'ultima lettura disponibile;
il processo e terminato normalmente con codice 0. C aveva 27.87 GiB
liberi alla conclusione.

Dopo il controllo dei sei look e stato eseguito soltanto il tracking
0916/sign_minus del protocollo finale: 512 coppie, 2501 patch, nessuna
stima saturata; RMS di spostamento immagine 0.3542 mm azimutale e
0.8155 mm range. Questa e una misura del tracking, non di moto sotterraneo.
Il prodotto e in `../capella_finale/0916/sign_minus/tracking/`.

## Cosa dimostra e cosa no

Questo ramo elimina il ritaglio arbitrario della strip range prima della
FFT e supera il controllo numerico contro l'IFFT completa. Non recupera
la storia di fase grezza del radar e non certifica la convenzione del
segno del prodotto commerciale: per questo i due segni sono conservati.
Le finestre durano meta acquisizione e quelle adiacenti condividono
511 bande su 512; i loro centri non sono campioni istantanei indipendenti.
Questi controlli non dimostrano camere, profondita o vibrazioni fisiche.
La verifica delle camere appartiene alla pipeline separata
`capella_finale`, con inversione, controlli spaziali e data indipendente.
