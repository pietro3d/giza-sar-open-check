# Correzione Numerica Comune, Non Camere Rilevate

Prova successiva a run_01, motivata dai risultati gia osservati.
Formula prefissata: fine_piena + (medium_H - medium_piena).
Non sono stati accordati coefficienti sulle risposte fini delle camere.
Il controllo pieno coincide per costruzione col riferimento fine:
il suo successo non e una conferma sperimentale indipendente.

| Orbita | Sigma fase rad | Ipotesi corretta / 48 | Piena scelta come cavita / 12 |
|---|---:|---:|---:|
|1004|0|48|0|
|1004|1e-08|48|0|
|1004|1e-06|12|8|
|1004|0.0001|12|8|
|0916|0|48|0|
|0916|1e-08|48|0|
|0916|1e-06|13|3|
|0916|0.0001|12|4|

## Errore Sulle Camere Escluse Dalla Correzione

Verita con entrambe le camere, senza rumore: errori sui punti non usati nel fit.

| Orbita | RMSE prima, rad (mediana) | RMSE dopo, rad (mediana) | Riduzione, mediana appaiata |
|---|---:|---:|---:|
|1004|5.30277707e-08|2.33703791e-10|224.702|
|0916|5.55044346e-08|2.6439631e-10|208.759|

La riduzione riguarda solo questo confronto tra due discretizzazioni.
Non e un miglioramento misurato rispetto a Biondi/Malanga, ne al SAR reale.
Non corregge sorgenti, materiali, terreno, scattering, decorrelazione o rumore reali.
Aumentando il rumore ipotetico, la graduatoria torna poco discriminante;
non abbiamo misurato quale di questi scenari corrisponda ai dati Capella.

Nessuna nuova soluzione FEM: riuso dei trasferimenti congelati in run_01.
Nessuna camera localizzata: le quattro geometrie sono ipotesi fornite in ingresso.
Big Void, NFC e pozzi a648 m non inclusi in questo benchmark.
