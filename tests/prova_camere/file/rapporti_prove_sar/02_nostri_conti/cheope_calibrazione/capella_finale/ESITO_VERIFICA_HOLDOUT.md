# Verifica numerica holdout e limite di copertura

Verifica eseguita il 2026-09-05 sul risultato completo in
`holdout_layout_fix/HOLDOUT.json`, senza cambiare criteri o file congelati.
L'adattatore corregge soltanto la cache dei tempi fra segni; l'esecuzione
parziale precedente in `holdout` resta conservata.

## Integrita e ricalcolo

Il verificatore originale `verify_holdouts.py`, senza usare l'adattatore,
ha ricalcolato tutti i 100 record, 26 cubi distinti, 100 collegamenti
famiglia/data e 1.600 gruppi di supporto: 430.844 valori e 4.800 query
geometriche scalari. Nessuna discrepanza entro i criteri prefissati.
Errore massimo di interpolazione rispetto al massimo del supporto:
5.14e-16; differenza massima query scalare/bulk: 3.06e-13 celle; equivalenza
H0+offset contro z+offset: 9.31e-10 m ECEF. Sono controlli numerici,
non accuratezze fisiche o una certificazione delle cavita.

Sono stati inoltre controllati 11 hash di sorgenti, input e sidecar
dell'errata. I sidecar legano 26 letture e quattro chiavi scena/segno al
risultato effettivamente ricalcolato. Il ripristino del lettore e registrato
nel sidecar e garantito dal `finally` testato; non viene dichiarata una
osservazione retroattiva diretta della memoria del processo terminato.
Dettagli: `VERIFICA_HOLDOUT.json` e `VERIFICA_HOLDOUT_ADATTATORE.json`.

## I quattro record nella posizione reale

Entrambe le famiglie scelgono offset -24 m, H0 condizionale 51 m, non una
quota rilevata. La primaria usa `raw_pinv/-1/los_perpendicular_baseline_norm`
a 10511.205190671428 Hz; la complessiva usa
`demean_pinv/-1/slant_plane_elevation` a 6250 Hz. Le scelte restano identiche
sulla seconda data. Le coperture geometriche sono uguali fra le famiglie.

| Famiglia/data | GG core/shell | Sotterranea core/shell | Rapporti GG/SC |
|---|---|---|---|
| Primaria 1004 | 100% / 92.1875% | 0% / 0% | null / null |
| Primaria 0916 | 100% / 96.6146% | 100% / 79.1667% | null / null |
| Complessiva 1004 | 100% / 92.1875% | 0% / 0% | null / null |
| Complessiva 0916 | 100% / 96.6146% | 100% / 79.1667% | null / null |

La copertura minima shell congelata e 99%. Non la abbassiamo per ottenere
un numero. Questi sono confronti NON UTILIZZABILI per copertura, non
contrasti falliti e non camere assenti. Il numero dei controlli con rapporto
valido GG/SC, su 24 per bersaglio, e rispettivamente 6/16, 10/20, 1/0 e
10/6 nelle quattro righe della tabella. Nessun rango rispetto alla posizione
reale e definibile, perche il suo rapporto e nullo. Non sono p-value.

La diagnostica identifica una causa specifica: escono campioni dagli assi
spaziali del cubo 41 per 61 celle, NON dal dominio verticale. Sulla 1004
tutto il core e tutta la shell sotterranea sono oltre l'ultima colonna;
sulla 0916 ne sono fuori 25 dei 120 campioni shell. Per GG 104 campioni
shell oltrepassano l'ultima riga su entrambe le date; sulla 1004 ci sono
anche 153 superamenti in colonna, con sovrapposizioni fra conteggi.
Dettagli riproducibili: `DIAGNOSTICA_COPERTURA_HOLDOUT.json`.

## Big Void e portata

Nei quattro record tutti i centri e le barre z hanno copertura 100%.
Anche le barre N sono complete salvo la quarta localizzazione:
135/140 punti (96.43%) sulla 1004 e 137/140 (97.86%) sulla 0916.
Sono conservati separatamente tutti i supporti e tutte le traslazioni.
Nessun punteggio di cavita, nessuna E selezionata e nessuna nuova accordatura.
La copertura non e un esito di rilevazione. Resta un confronto regionale
condizionale, incapace di riscattare un gate Re/Regina non superato.

Il riepilogo completo e in `RIEPILOGO_HOLDOUT.json`. Per completare il
confronto GG/SC occorrerebbe un'estensione spaziale basata soltanto sulla
geometria dei supporti gia congelati, preservando scelte, passo, soglie e
controlli. Questa verifica non l'ha eseguita e non modifica il protocollo.
Il limite va attribuito alla nostra estrazione, non alla fisica degli
autori o all'assenza delle cavita note.
