# Esito del protocollo a stadi

## Avvertenza del 4 settembre 2026

Questo e un risultato storico, da leggere con le correzioni successive in
[`AUDIT_TEST_CAMERE.md`](../cheope_calibrazione/AUDIT_TEST_CAMERE.md).
La coordinata est della camera sotterranea era trascritta male di 5.7404 m;
il punto del Re non era il centro del vano. Anche riferimento geografico e
punto della Regina richiedono revisione. La quota del controllo escluso
interveniva inoltre nel limite delle rette candidate, pur senza usarne il
segnale. I numeri sotto non sono stati rigenerati: descrivono quel tentativo,
non una verifica geometrica precisa delle camere e non una replica conclusiva
del software degli autori.

## Stato del metodo

**IMPRECISO - questa e una replica esatta del software Biondi-Malanga.** E una famiglia di reverse engineering piu vicina al paper delle surrogate precedenti: finestre master/slave larghe meta banda, pixel tracking dell'ampiezza e DFT degli spostamenti. I parametri originali mancanti impediscono l'identita computazionale.

**CONFERMATO - il test separa calibrazione e verifica.** La configurazione `r128_c16` e i bin Regina `24` e Re `28` sono stati scelti solo sulla scena del 4 ottobre. Il bin `15` della camera sotterranea deriva dalla trasformazione affine congelata, non da una ricerca sul suo profilo.

**FALSO - l'accordatura trova in modo significativo entrambi i target di train.** Anche prima della correzione per la ricerca fra configurazioni e coppie di bin, Regina ha `p=0.040` e Re `p=0.060`. Il secondo non supera la soglia `0,05`; i p di train sono comunque descrittivi perche usati nella selezione.

## Risultato numerico

**FALSO - la calibrazione supera sia holdout sia acquisizione indipendente.** Il criterio era `p <= 0,05` contro 99 controlli appaiati per il holdout e per tutti i bersagli nella seconda scena. Holdout 4 ottobre: `p=0.990`. Seconda scena: Regina `p=0.410`, Re `p=0.090`, sotterranea `p=0.020`.

**FALSO - una patch alternativa favorevole al training salva il risultato.** Con `r256_c32`, Regina/Re hanno p nominali `0.030`/`0.040`, ma il holdout ha `p=1.000`. Nella seconda scena i tre p-value sono `0.960`, `0.410` e `0.950`.

**NON VERIFICABILE - profondita metrica.** La trasformazione affine e addestrata su due soli livelli e usa un punto-tetto per il holdout. Non esistono ancora mesh 3D, errori di registrazione e controlli solidi certificati; pertanto l'asse della seconda figura e una scala addestrata, non una profondita misurata.

**FALSO - si puo procedere ora verso 648 m.** Anche un eventuale passaggio di questo test interno a Cheope non autorizza estrapolazione sotto il bersaglio noto piu profondo. Servono controlli indipendenti intermedi e un sito noto a centinaia di metri.

## Diagnostica

- Configurazione scelta: `{"config_name": "r128_c16", "queen_bin": 24, "king_bin": 28, "holdout_bin": 15, "intercept_m": -109.62639999999999, "slope_m_per_bin": 5.4508399999999995, "objective": 6.199216842651367}`
- Null di ordine, correlazione fra immagini: `0.951`; esclusi notch DC e bin adiacenti: `0.056`.
- La banda blu continua al centro delle figure e il notch DC imposto dal detrending, non una struttura: compare in ogni posizione e sopravvive alla permutazione.
- Le scene Capella hanno lato di vista e incidenza differenti: la seconda e un test di trasferimento dell'ampiezza/geometria, non una coppia interferometrica phase-coherent.
- Le coordinate del centro WGS84 e il modello del guscio attuale sono provvisori; Petrie fornisce le coordinate interne relative e le quote, non questa georeferenziazione moderna.
- I decoy sono punti presumibilmente solidi, selezionati senza guardare il tomogramma; non sono volumi solidi certificati.
