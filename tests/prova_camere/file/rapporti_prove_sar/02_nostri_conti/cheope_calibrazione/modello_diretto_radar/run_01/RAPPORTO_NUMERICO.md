# Risultati Numerici Del Forward Armonico

6 settembre 2026. SIMULAZIONI, non estrazione di camere da dati SAR.

Ogni riga comprende 48 casi: 12 sorgenti per ciascuna delle quattro ipotesi.
La graduatoria sceglie sempre un modello, anche se non e discriminante.
I casi piena classificati come cavita sono falsi positivi della graduatoria,
non una stima generale del tasso d'errore di un rivelatore calibrato.

| Geometria orbita | Mesh fit (verita fine) | Sigma fase, rad | Ipotesi corretta / 48 | Piena scelta come cavita / 12 |
|---|---|---:|---:|---:|
|1004|fine|0|48|0|
|1004|fine|1e-08|48|0|
|1004|fine|1e-06|13|8|
|1004|fine|0.0001|12|8|
|1004|medium|0|12|12|
|1004|medium|1e-08|11|12|
|1004|medium|1e-06|12|12|
|1004|medium|0.0001|12|8|
|0916|fine|0|48|0|
|0916|fine|1e-08|48|0|
|0916|fine|1e-06|12|3|
|0916|fine|0.0001|12|4|
|0916|medium|0|12|12|
|0916|medium|1e-08|12|12|
|0916|medium|1e-06|12|11|
|0916|medium|0.0001|12|5|

## Differenza Fra Camere E Discretizzazione

Verita simulata con entrambe le camere, senza rumore. Confronto del residuo
del modello pieno sulla mesh fine con quello del modello corretto sulla mesh
medium. Le sorgenti sono appaiate; E e smorzamento sono scelti sul train.

| Orbita | Piena/fine RMSE mediano, rad | Entrambe/medium RMSE mediano, rad | Mediana dei rapporti appaiati |
|---|---:|---:|---:|
|1004|1.73939961e-09|5.30277707e-08|30.3346|
|0916|1.85613711e-09|5.55044346e-08|29.1701|

Rapporto diagnostico, NON stima certificata dell'errore FEM o della sensibilita SAR.
La mesh fine non e una soluzione analitica esatta. Entrambe le mesh condividono
forti semplificazioni fisiche e geometriche. Nessuna delle due contiene misure.

Norme sorgente fittate: 9.20067946e-07 .. 1.54266232e-06 m;
norma generata 1e-6 m, scelta di scenario, non misurata.
Ranghi del design: [18]; condizionamento 131.543 .. 141.57.
Soluzioni armoniche: 216; residuo massimo 6.02191e-14.
Picco memoria del runner: 1157.0 MiB.

Non si puo convertire sigma fase in una sensibilita reale alle camere:
qui si ipotizzano punti radar isolati, guadagni noti e rumore di fase indipendente.
La graduatoria sui punti esclusi e descrittiva; non e un test di scoperta
con significativita calibrata dopo la ricerca fra ipotesi.
