# Audit inversione: singolo punto senza cavita

Il controllo riusa gli shift con segno del punto artificiale da 1 mm a 5 Hz, senza fondo reale. L'inversore e' la stessa famiglia numerica dichiarata per la prova camere, non il software privato degli autori e non una funzione di Green elastodinamica verificata.

## Parametri fissati prima del calcolo

Y = range + i azimuth, gia' slave-minus-master. Nessun valore assoluto prima dell'inversione. A = exp(i Kz z), v = 6000 m/s, f = 6250/12500/25000 Hz, z = -80..140 m a passo 1 m, offset 0, ridge 1% del primo valore singolare. Entrambi i segni PFA e il punto fermo restano controlli, non alternative fra cui scegliere il risultato favorevole. Salviamo sia A/Y grezzi sia P A/P Y, dove P rimuove la stessa media complessa.

## Risultati

Valori seguenti per P A/P Y. Il massimo esiste matematicamente per ogni profilo non nullo: non e' di per se' una rilevazione. I residui misurano l'accordo con il solo operatore numerico.

| Geometria | f Hz | Caso | Massimo asse m | Residuo relativo | Potenza max / fermo |
|---|---:|---|---:|---:|---:|
| quota PFA | 6250 | mobile + | -80 | 0.999936 | 744.68 |
| quota PFA | 6250 | mobile - | -80 | 0.999935 | 685.33 |
| quota PFA | 12500 | mobile + | 140 | 0.999926 | 563.1 |
| quota PFA | 12500 | mobile - | 140 | 0.999926 | 572.63 |
| quota PFA | 25000 | mobile + | 140 | 0.999882 | 663.95 |
| quota PFA | 25000 | mobile - | 140 | 0.999882 | 640.29 |
| norma Bperp | 6250 | mobile + | 136 | 0.986735 | 3918.2 |
| norma Bperp | 6250 | mobile - | 136 | 0.986701 | 3922.1 |
| norma Bperp | 12500 | mobile + | -78 | 0.347841 | 1383.1 |
| norma Bperp | 12500 | mobile - | -78 | 0.347740 | 1383.7 |
| norma Bperp | 25000 | mobile + | -39 | 0.688790 | 8573 |
| norma Bperp | 25000 | mobile - | -39 | 0.688853 | 8572.8 |

## Limiti e interpretazione

Il punto e' definito su una griglia FFT, non georeferenziato a Cheope: non ha una quota HAE o una profondita' vera assegnata. Usiamo l'orbita e lo SCP del metadata 1004 come riferimento esplicito di questo audit. Un massimo a z non dimostra quindi una localizzazione errata di un bersaglio di quota nota; dimostra che un'oscillazione artificiale puo' produrre un massimo sull'asse trasformato anche se nessuna cavita compare nel modello generatore.

I tempi sono i centri nominali delle coppie salvati nel controllo sintetico. L'inversione reale usa invece le medie temporali PFA flat-spectrum e un riferimento P0 a Cheope. Famiglia dell'operatore, packing e regolarizzazione coincidono; la matrice numerica non e' identica. Le due ipotesi di Kz rimangono distinte, senza rinominare bin FFT in metri.

Gli shift sono differenze di immagini da finestre lunghe meta' raccolta e quasi totalmente sovrapposte. Questo A puntuale non e' una derivazione dimostrata della risposta del correlatore a finestre finite. Il controllo verifica le conseguenze condizionali del nostro inversore, non chiude da solo la questione fisica di un metodo acustico diverso.

Kz contiene gia' radianti per metro: non includiamo l'ulteriore 2*pi*t stampato nell'equazione 22. Si tratta della convenzione esplicita gia' documentata, non di una correzione attribuibile agli autori. Un altro operatore, l'origine del fasore o un modello acustico completo potrebbero cambiare i risultati e richiederebbero una prova autonoma.

Il criterio sul massimo intervallo di Kz controlla il campionamento del dominio di 220 m, non garantisce risoluzione, indipendenza statistica dei 512 campioni o validita' fisica. Le potenze dell'inversore sono in unita' derivate dagli shift e dalla normalizzazione della matrice: non sono energia acustica o riflettivita' misurata del sottosuolo.

Nessuna frequenza, quota, offset o soglia e' stata ottimizzata sulle camere; nessuna camera e' presente nel controllo. Il file NPZ conserva tutti i profili complessi, inclusi i controlli fermi e la versione senza rimozione della media.
