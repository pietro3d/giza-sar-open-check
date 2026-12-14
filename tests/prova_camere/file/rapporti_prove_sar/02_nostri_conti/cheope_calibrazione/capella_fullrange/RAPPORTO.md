# Controllo Capella A Larghezza Completa

5 settembre 2026. Entrambe le acquisizioni sono state completate e verificate.
Questo e un confronto strumentale circoscritto: sei look, tre coppie di
tracking, 2501 patch per coppia, entrambi i segni. NON e un'inversione
completa delle camere basata su 513 nuovi look full-range.

## Che Cosa E Stato Cambiato

La FFT mantiene tutta la larghezza della SLC, invece di tagliarla a 1024
o 2048 colonne prima di separare le sotto-aperture. Restano tutte le righe
azimutali e le stesse ROI finali, tempi nominali, finestre rettangolari di
meta apertura e parametri del tracker. Scala dal metadata; Tukey .02
azimutale e .5 in range, ora sul dominio nativo intero. Quindi il confronto
include il cambio dell'apodizzazione, non solo la rimozione del ritaglio.

Calcolo complesso64 a blocchi, zero padding finale a next_fast_len,
frequenze non shiftate. Nessun deramp aggiuntivo. Nell'inversa vengono
conservate tutte le frequenze range fino all'ultima IFFT, e solo dopo si
ritaglia la ROI. Non abbiamo recuperato i campioni polari radar originali.

Il codice controlla una riserva stimata di 15 GiB di memoria disponibile
e usa al massimo due worker FFT. Non applica il vecchio preflight per
grandi array simultanei all'intera scena: li sostituisce con piccoli
array di lavoro e memmap persistenti. Ogni blocco completato e sincronizzato
su disco e dotato di checksum prima del checkpoint. I file incompleti non
sono trattati come risultati completi.

## Differenze Misurate

Percentuale: RMS della differenza fra shift full-range e shift della strip,
divisa per RMS degli shift della stessa strip, sulla stessa componente
azimutale o slant-range. Non e percentuale di errore fisico del satellite.

| Data / segno | Rispetto a strip1024: azimut | Rispetto a strip1024: range | Rispetto a strip2048: azimut | Rispetto a strip2048: range |
|---|---:|---:|---:|---:|
| 1004 + | 10.203% | 12.862% | 6.635% | 8.312% |
| 1004 - | 12.692% | 15.132% | 7.285% | 9.098% |
| 0916 + | 7.130% | 8.489% | 5.054% | 6.006% |
| 0916 - | 7.167% | 7.984% | 5.333% | 6.203% |

Le differenze assolute rispetto alla strip1024 sono 0.0234-0.0399 mm nella
componente azimutale e 0.0559-0.0905 mm nella componente range, nei casi
verificati. Sono shift apparenti dell'immagine PFA, non spostamenti del
terreno in coordinate geografiche e non accuratezza sismica certificata.

Le immagini complesse cambiano molto meno: massimo errore relativo L2
full-range/strip1024 fra 0.417% e 0.744%, secondo data e segno. Una forte
somiglianza delle immagini non garantisce quindi stabilita micrometrica
del tracking. Nessuna patch satura, nessun riallineamento, guadagno
adattato, rigetto per qualita o selezione visiva e stato applicato.

La strip2048 e piu vicina al risultato full-range della strip1024 per
ogni RMS riportato, ma resta una differenza circa 5-9%. Il full-range
rimuove quell'approssimazione di ritaglio; non elimina il bordo del raster,
il taper, le ambiguita PFA o gli effetti delle finestre finite.

## Verifiche

Undici test numerici superati, incluso confronto con FFT2 e IFFT2 complete,
dimensioni pari/dispari, padding, ROI non nulla, ripresa bit-identica e
corruzione rifiutata. Le due SLC conservano gli SHA originali del dossier.

Il round trip reale senza maschera restituisce la ROI sorgente apodizzata:
errore relativo complesso L2 3.8827338e-7 per 1004 e 3.7239085e-7 per 0916,
inferiore alla tolleranza preregolata 2e-6. Questa prova controlla il
calcolo, non la fisica acustica.

La verifica indipendente per ciascuna data confronta input e sorgenti,
ricalcola tutte le RMS dagli array e 54 shift con il correlatore scalare
separato. Controlla anche che gli shift full-range siano identici nei due
confronti contro strip1024 e strip2048. Risultati e hash sono in
`1004/VERIFICA.json` e `0916/VERIFICA.json`.

## Limite E Prossimo Passo

Le conclusioni del nuovo test del deficit del modulo usano ancora i cubi
precedenti della strip1024: non vanno presentate come ricalcolate dal
full-range. Le sole tre coppie non permettono di propagare un limite
numerico rigoroso a tutti i 512 shift o ai punteggi delle camere.

Gli spettri full-scene sono ora disponibili. Una successiva catena completa
potra usarli per verificare l'effetto su tutti i look, sul tracking e
sull'inversione, mantenendo i confronti fra date e i controlli. Un eventuale
miglioramento non sostituira il modello fisico che collega cavita, campo
vibratorio e osservabile radar. Nessuna ricerca a 648 m e stata eseguita.

## Riproduzione

Dal dossier, con l'ambiente scientifico gia installato:

```bash
env PYTHONPATH=03_codice/cheope_calibrazione OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 ~/sar/venv/bin/python 03_codice/cheope_calibrazione/capella_fullrange/run.py --scene 1004
env PYTHONPATH=03_codice/cheope_calibrazione OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 ~/sar/venv/bin/python 03_codice/cheope_calibrazione/capella_fullrange/run.py --scene 0916
env PYTHONPATH=03_codice/cheope_calibrazione OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 ~/sar/venv/bin/python 03_codice/cheope_calibrazione/capella_fullrange_audit.py --scene 1004
env PYTHONPATH=03_codice/cheope_calibrazione OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 ~/sar/venv/bin/python 03_codice/cheope_calibrazione/capella_fullrange_audit.py --scene 0916
```

Il runner rifiuta input/configurazioni diversi; non sovrascrivere il ramo
congelato con una nuova scelta scientifica. Il manifest FFT include tempi
di esecuzione che possono aggiornarsi su ripresa; identita scientifica e
checksum dello spettro sono mantenuti separati da quei tempi.
