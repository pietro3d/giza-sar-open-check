# Un Riferimento Reale, Non Una Calibrazione Gia Eseguita

Controllo del 5 settembre 2026, successivo all'esperimento sintetico.

Fonte primaria: ELGabry et al., *Architectural and geotechnical aspects
affecting earthquake resilience for the antique Egyptian Khufu pyramid*,
Scientific Reports 16, 14032 (21 maggio 2026),
[DOI 10.1038/s41598-026-49962-6](https://www.nature.com/articles/s41598-026-49962-6).
PDF originale conservato in [fonti](fonti/), con checksum nel manifest.

## Dati Utili E Problemi Della Fonte

Lo studio riporta misure di rumore ambientale in 37 punti interni ed
esterni, 15 minuti per punto, campionamento a 100 Hz, blocchi da 2048
campioni e smoothing a 0.25 Hz. Molti picchi H/V sono tra 2.0 e 2.6 Hz;
il terreno vicino circa 0.6 Hz. Il metodo non ricostruisce tutti i modi.
[Metodi e discussione](https://www.nature.com/articles/s41598-026-49962-6).

Ci sono incongruenze: per Mp35 testo e tabella indicano 2.4 Hz,
didascalia Fig11 2.6; per Mp37 il testo dice 2.4, tabella e didascalia
2.6. Non scegliamo il valore piu utile al modello.
[Tabella 1](https://www.nature.com/articles/s41598-026-49962-6/tables/1).

Nei materiali pubblici controllati non abbiamo trovato serie temporali
grezze scaricabili. La sezione Data availability rimanda agli autori per
materiale ulteriore. Non abbiamo verificato la simultaneita dei punti
o la coincidenza con acquisizioni SAR. Nessun contatto inviato.

## Perche Non Basta Accordare Il Modello A Un Picco

Un rapporto H/V non e una lista di autovalori: mette in rapporto potenze
orizzontali e verticali, non misura da solo l'ampiezza assoluta del moto.
Non possiamo quindi assegnare automaticamente il suo primo picco al
nostro primo modo con base incastrata, ne ricavarne uno spostamento
radar. Questo e il limite del confronto che proponiamo, non un fallimento
del SAR dimostrato dal nuovo articolo.

Il nostro modello produce modi ordinati; non include la sorgente che
li eccita, lo smorzamento o l'accoppiamento col terreno. Scelto un
modello di eccitazione, l'osservabile H/V andrebbe calcolato dalla
risposta dinamica nelle stesse posizioni di misura. Senza questa
corrispondenza, modificare E finche compare 2.3 Hz sarebbe soltanto
un'accordatura imposta, non una validazione.

Anche i numeri pubblicati hanno una granularita e una procedura di
elaborazione diverse dai nostri piccoli scarti tra frequenze simulate.
Questo non autorizza a usare 1/T come barriera universale di precisione,
ne a inventare errori sperimentali assenti.

## Decisione Per La Continuazione

Usare lo studio come vincolo qualitativo e come fonte potenziale di
misure, non come prova della firma di Re/Regina. Non ritoccare il
protocollo gia eseguito. Un confronto quantitativo richiedera chiarire
le incongruenze e avere curve numeriche/registrazioni, calibrazione e
posizioni dei sensori, poi un modello dell'osservabile confrontabile.
Per chiedere materiali agli autori serve prima concordare il contatto
con l'utente; non e una procedura gia avviata.
