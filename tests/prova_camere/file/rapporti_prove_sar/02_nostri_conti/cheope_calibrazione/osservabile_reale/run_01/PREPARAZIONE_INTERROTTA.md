# Preparazione Interrotta, Non Esperimento

7 settembre 2026. La serializzazione NPY dei PVP CPHD e fallita per campi
con offset sovrapposti: formato ammesso nel CPHD ma non nel descrittore NPY.
Nessun FREEZE.json prodotto, nessuna nuova storia del segnale CPHD estratta.
Il contenuto qui e soltanto una preparazione incompleta, NON risultati.

Correzione prima del congelamento: layout PVP non sovrapposto preservando
esattamente ogni valore di ogni campo. Aggiunto test di roundtrip sintetico.
La nuova preparazione usa run_02, senza sovrascrivere questo tentativo.
