# Perché la somma fallisce in azimut

**6 · CONFERMATO per la replica del 4/12.** Quasi tutto l'errore quadratico viene da scatti di circa 0,01 pixel. L'origine è il primo dei 2 passaggi della registrazione. Se ne affino la griglia, a parità di dati, l'accordo con la somma sale da 0,7023 a 0,9993 sulle 7 posizioni rieseguite. Questa è una prova sul codice della replica. Non conosciamo il codice di Manu.

## I dati storici

ICEYE X50 del 2/6/2025, linea GCF5–GCF6, banco centrato a 0 Hz, maschera rettangolare nominale 1.772,85 Hz, 1.773 bin, K = 3.360, passo 1 Hz. Gli stessi 3.361 look danno 3.360 coppie a scarto 1 Hz e 3.359 a scarto 2 Hz. Confronto i vettori grezzi dei centri, prima dei fianchi, prima di W e dei filtri. La prova non dipende da come si cambia la scala in metri o si sceglie la profondità.

- Sotto `ARCHIVIO/` i file sono `44_linea_manu_20261203/tracking/K3360_manu_reale_intera.npz` e `45_banco_2hz_20261204/tracking/K3360_gap2_manu_reale_intera.npz`, array `y_centro`. I centri coincidono. Confronto con `45_banco_2hz_20261204/prog/analisi_gap.py:71–84`, `esiti/LETTURE_gap2.json:5–28` ed `ESITO_2HZ.md:12–23`.
- Per ogni posizione e asse, la serie da confrontare con y2(i) è s(i) = y1(i) + y1(i+1). Calcolo Pearson lungo i 3.359 valori e ne prendo la mediana tra posizioni. RMS è la radice della media dei quadrati su tutta la matrice. L'errore e è y2 − s.
- Su 149 posizioni in azimut la mediana è 0,688739. Il rapporto 2,16874 confronta RMS(y2) con RMS(y1). Con RMS(s) al denominatore è 1,39705. In range sono rispettivamente 0,999734, 1,63867 e 1,00049. Ricalcolo in `storico.py:16–51` e `storico.csv:2–3`.
- In azimut, 70.902 errori su 500.491 hanno valore assoluto tra 0,0091 e 0,0108 px. Gli altri non superano 0,0010 px. I primi portano il 99,932% della somma di e². La separazione a 0,005 è descrittiva, scelta dopo aver visto i valori. Su C1, stessa geometria traslata di 2.100 campioni in azimut verso nord, circa 138 m, i salti sono 79.973 su 500.491 e la quota è 99,945%. Sulla linea vera a −19.750 e +19.750 Hz le quote sono 99,887% e 99,911%. In range, nelle 4 serie non ci sono salti oltre 0,005 px. In `storico.csv:2–9` le colonne degli estremi e la soglia 50 usano unità di 0,0001 pixel. I valori RMS sono in pixel.

## Intervento sulla registrazione

`42_sette_filtri_20261201/replica/registrazione.py:91–112` stima d su 128 × 128 con griglia di 0,01 px, riallinea il riquadro, ritaglia il nucleo 24 × 32 e stima il residuo su 0,0001 px. Poi somma d e residuo. Sommare 2 valori arrotondati separatamente può dare un passo di differenza rispetto ad arrotondare la somma. Il nucleo usa un supporto diverso e su queste immagini assorbe ben poco dello scatto. La risoluzione della griglia finale da sola dice poco sull'accuratezza del risultato.

Ho ricostruito i look dalla striscia di X50 in `42_sette_filtri_20261201/input/iceye/4806740`, su P0, P37, P74, P111, P131, P140, P148. Ho incluso i quarti di linea e le 2 posizioni in discussione. È un controllo esplorativo su 7 posizioni. I vettori storici coincidono esattamente sui 2 assi e per entrambi gli scarti con quelli rigenerati, differenza massima 0 px. I 3.311 salti oltre 0,005 su 23.513 confronti in azimut coincidono esattamente, anche nel segno, con gli scatti di d2(i) − d1(i) − d1(i+1). Togliendo solo quella differenza, RMS(e) scende da 0,003721 a 0,000103 px. Vedi `salti.csv:2`.

| Intervento sul primo passaggio | Mediana r in azimut | RMS(y2) / RMS(y1) | RMS(y2) / RMS(s) | Salti su 23.513 |
|---|---:|---:|---:|---:|
| Storico | 0,7023 | 2,2315 | 1,4344 | 3.311 |
| Stima di d in azimut a 0,0001 px, d in range identico allo storico | 0,9993 | 1,6523 | 0,9996 | 0 |
| d in azimut azzerato, d in range identico allo storico | 0,9989 | 1,6533 | 0,9998 | 0 |

In ogni caso ricalcolo il nucleo dopo il riallineamento corrispondente. Quando d in azimut è diverso da zero, la differenza tra la versione storica e quella con d in azimut azzerato divisa per d è 0,99 in mediana a entrambi gli scarti. d in azimut è diverso da zero in 804 delle 23.520 misure a 1 Hz e in 4.403 delle 23.513 misure a 2 Hz. In range il primo passo è diverso da zero su 0 e 4 casi, rispettivamente. Dettagli in `varia_griglia.py:15–36`, `varianti.csv:2–9`, `impatto.csv:2–3` e `per_posizione.csv`.

## Traslazione nota

Nel solo look centrato a 0 Hz dei medesimi 7 riquadri ho imposto in azimut 2 traslazioni circolari da +0,0040 px mediante fase della DFT. Ho scelto apposta un passo inferiore a 0,005 px il cui doppio supera la soglia. Il codice storico legge in mediana 0,0001 e 0,0001 px sui 2 passi, e 0,0099 sul doppio. Con la prima griglia affinata in azimut legge 0,0040, 0,0040 e 0,0080. A segno invertito si invertono i valori. Il codice storico applicato a traslazioni in range legge 0,0038, 0,0038 e 0,0081. Vedi `taratura.py:20–35` e `taratura.csv:2–3,7–8,12`.

La traslazione è costruita esattamente sul supporto 128 × 128 del primo stadio, quindi lo favorisce. È una verifica del meccanismo. La quasi additività da sola non certifica l'ampiezza giusta. Per esempio azzerare d in azimut migliora la correlazione ma fa leggere solo 0,0002 px sul doppio imposto di 0,0080. Rimane da verificare separatamente quanto la griglia cambi le mappe filtrate, in particolare a 850 Hz. Non segue da questa prova che si perda il gruppo a P140 oppure che si spieghi l'accordo dei 3 livelli a P131.

## Riproduzione

Dalla radice del lavoro eseguire `bash azimut/rifai.sh` e poi `(cd azimut && sha256sum -c prova.sha256)`. Il primo comando rigenera in questa cartella le funzioni strettamente necessarie di 42 tramite `sorgenti.py`, rilegge gli output di 44 e 45, ricalcola i look del sottoinsieme e fa la prova a traslazione nota. Non importa codice dalle cartelle di origine. I numeri binari di `ri_registrazione.npz` sono in pixel. Gli assi dei tensori `uno` e `due` sono coppia, posizione, variante, componente. Le componenti sono azimut e range. Le etichette sono in `pos` e `varianti`. Le impronte verificano il ricalcolo nello stesso ambiente.
