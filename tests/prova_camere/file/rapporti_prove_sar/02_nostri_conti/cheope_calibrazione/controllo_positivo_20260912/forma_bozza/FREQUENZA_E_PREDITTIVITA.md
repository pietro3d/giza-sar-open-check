# Frequenza: cosa predice il protocollo e cosa non identifica

12 settembre 2026. Audit documentale e aritmetico, senza nuove intensita.

## Risposta alla domanda diretta

Nel protocollo ereditato **non esiste una funzione che assegni la frequenza
dalla profondita, quota o dimensione del bersaglio**. La frequenza viene
scelta sulle camere Re/Regina della scena 1004 e poi congelata per l'altra
data e i nuovi bersagli. Fonti locali:

- `capella_finale/PROTOCOLLO_CONGELATO.json`, righe 71-78 e 127: ricerca
  sul training, blocco delle scelte e selezione della famiglia.
- `capella_finale/SPEC_HOLDOUT.md`, apertura: frequenza, offset e modello
  ereditati dalle sole Re/Regina, senza una nuova selezione sui holdout.
- `03_codice/cheope_calibrazione/firma_cavita/criterion.py`, select():
  argmax del minore dei due rapporti, non una legge fisica del bersaglio.

Big Void resta quindi a **10511.205190671428 Hz nel primario e 6250 Hz nel
diagnostico**, non perche quelle frequenze gli spettino fisicamente ma
perche e il trasferimento fuori accordatura gia dichiarato. Assegnargli
ora un'altra frequenza dalla quota inventerebbe una nuova regola e
cambierebbe l'operatore: non viene eseguito.

## Il confronto fra i due rami non isola la frequenza

| Ruolo | Hz | Proiezione temporale | Geometria del kernel |
|---|---:|---|---|
| Primario | 10511.205190671428 | raw | norma baseline perpendicolare LOS |
| Diagnostico | 6250 | demean | derivata di quota sul piano slant/PFA |

Fonte: `controllo_positivo_20260912/PROTOCOLLO_GG_SC.json`, righe 24-47.
Cambiano TRE elementi contemporaneamente. Non possiamo attribuire alla
sola frequenza il miglioramento del diagnostico, e i rapporti 1.18..1.39
sono deficit ripetibili, non ancora camere riconosciute. Un esperimento
che isolasse f richiederebbe altri operatori, vietati in questa fase.

## La formula pubblicata e una risoluzione, non una quota

La copia primaria locale del paper 2022 riporta:

```text
delta_T = lambda*R/(2*A) = v*R/(2*A*f)
```

R e la distanza obliqua satellite-bersaglio, non la profondita sotterranea;
A e l'apertura orbitale della sintesi. Non si sostituisce R con la quota
del Big Void. Si potrebbe invertire la formula per scegliere una risoluzione
DESIDERATA, ma questa sarebbe una regola progettuale nuova, non una misura
della frequenza fisica di una cavita. Scegliere la dimensione del bersaglio
come delta non e una prescrizione del protocollo ereditato.

Fonte: [paper locale](../../../../01_loro/paper_2022_pagina_MDPI.txt), righe
503-521, sezione 4. Il testo dichiara 12500 Hz e apertura 42000 m, mentre
le sostituzioni usano 25000 Hz e 84000 m. Questa incongruenza va conservata;
non si sceglie la combinazione che fornisce il numero piu favorevole.
La stessa pagina dichiara l'impostazione per tutta la sezione sperimentale,
non frequenze assegnate alle singole camere secondo la loro quota.

Ricalcolo diretto con v=6000 m/s e R=650000 m, i numeri stampati:

| f Hz | lambda m | delta con A=42000 m | delta con A=84000 m |
|---|---:|---:|---:|
| 6250 | 0.960000 | 7.428571 m | 3.714286 m |
| 10511.205190671428 | 0.570819 | 4.417055 m | 2.208527 m |
| 12500 | 0.480000 | 3.714286 m | 1.857143 m |
| 25000 | 0.240000 | 1.857143 m | 0.928571 m |

Questi NON sono stime della risoluzione delle nostre Capella o una prova
di risoluzione fisica. Servono a verificare formula, significato e numeri
del testo senza usarli come una nuova calibrazione del bersaglio.

Nel codice effettivo `inversione_pubblica/geometry.py`, wavenumbers(),
e `inversione_pubblica/tomography.py`, steering_matrix(), si hanno
k_i=g_i*f/v e A_ij=exp(i*k_i*z_j). A geometria e velocita fissate, la
singola colonna dipende dal prodotto f*z: A(f,z)=A(c*f,z/c). Questo e
un legame di scala della fase, NON una legge che determina f conoscendo z.
Non implica che inverse su una griglia finita e con cutoff SVD fissato
si riscalino esattamente. Il dominio delle quote resta intoccabile.

L'audit del libro ha controllato index_split_007.html dell'EPUB, riferimenti
Kobo257.1 e Kobo545.1-545.3: scelta empirica, 432 Hz e, in altro passaggio,
4.32 Hz con multipli ed esperienza nel ridurre ambiguita. Non e li fornita
una funzione deterministica bersaglio->frequenza. Non si estende questa
constatazione alla pretesa di avere escluso ogni frase in ogni conferenza
o una regola presente soltanto nel software non disponibile degli autori.

## Conclusione da pubblicare

Manca una legge fisica identificata e dichiarata che prescriva la frequenza
del singolo bersaglio. Non ne segue pero che qualunque metodo con un
parametro appreso sia privo di predittivita: **un parametro selezionato sul
training e poi bloccato produce previsioni verificabili su nuovi bersagli**.
E precisamente la generalizzazione empirica che stiamo cercando di misurare.

Se invece si potesse cambiare frequenza per ogni bersaglio fino a riconoscere
la figura attesa, senza regola o prova indipendente, QUEL procedimento non
costituirebbe una previsione fuori accordatura. Non confondiamo questa
critica condizionale con una dimostrazione che ogni versione del metodo
degli autori sia non predittiva.

La conclusione corretta e quindi: frequenza empiricamente selezionata e
poi congelata nel nostro esperimento; identificazione fisica e legge
pubblica bersaglio->frequenza non stabilite dai documenti controllati;
capacita di generalizzare ancora da valutare, non esclusa per definizione.
