# Una Strada Da Approfondire, Non Camere Rilevate

5 settembre 2026. Prima prova della proposta alternativa: capire se le
camere cambiano la risposta vibratoria, invece di trasformare una FFT in
una mappa di profondita. E una SIMULAZIONE meccanica. Non abbiamo usato
intensita o fasi SAR reali per accordare questi nuovi modelli.

## Che Cosa E Venuto Fuori

Abbiamo calcolato le prime 12 frequenze di un tronco piramidale elastico
3D, con Re/Regina rappresentate come veri vuoti: quattro ipotesi, tre mesh
e tre scenari di materiale. Geometria locale da Petrie; tetto della Regina
a due falde. Non abbiamo disegnato una ricostruzione per far apparire camere.

Nello scenario nominale, la differenza dovuta a entrambe le camere rimane
dopo avere eliminato la scala globale sqrt(E/rho): residuo RMS 0.0041227982
Hz su 12 frequenze. La variazione del vettore residuo fra le ultime due
mesh e circa il 6.46% della sua norma finale e diminuisce rispetto al
raffinamento precedente. Supera quindi il nostro screening prefissato,
che NON costituisce un limite d'errore rigoroso della discretizzazione.

Lo screening passa per i tre modelli con nu=0.25 e 0.30, ma non per quelli
con nu=0.20. Non selezioniamo soltanto i casi favorevoli. I numeri assoluti
delle frequenze non sono misure della piramide, e l'indice ordinato non
identifica la stessa forma modale in presenza di degenerazioni.

Un controllo aggiuntivo, deciso dopo questo risultato e congelato prima
delle nuove valutazioni, lascia al modello pieno anche nu continuo tra
0.20 e 0.30. Miglior candidato trovato: nu=0.249791917 e fattore E/rho
0.9994991538. Il residuo scende a 0.0038785644 Hz: ne rimane circa il 94.08%.
Questi due parametri omogenei non cancellano quindi la firma calcolata
nel miglior candidato esaminato. Non e una certificazione di minimo globale
o della stabilita su mesh diverse di questo secondo fit.

Questa e la parte favorevole: c'e una differenza meccanica modellabile da
studiare, non soltanto una somiglianza visiva nelle sezioni a colori.
Ma non abbiamo ancora dimostrato che quella differenza identifichi una
cavita, e neppure che sia presente con ampiezza misurabile nei dati SAR.

## Perche Non Basta Ancora

Il modello e monolitico e omogeneo, ha base perfettamente incastrata e
omette giunti, stratificazione, accoppiamento col terreno, smorzamento,
prestress e tutte le altre strutture interne. E=81 GPa, rho=2700 kg/m3 e
nu=0.25 danno vP=6000 m/s: e uno scenario assunto, non una misura di Giza.
Cheope non e tutta granito. La topografia attuale e idealizzata e resta
la discrepanza nominale di 0.2159 m della Regina documentata nel catalogo.

Le forme modali sono normalizzate a massa unitaria, NON a uno spostamento
fisico misurato. Le frequenze proprie non stabiliscono quanto ogni modo
venga eccitato, quanto duri o quanto contribuisca alla fase radar in una
cella di superficie. Mancano ancora ampiezza, sorgenti e rumore reale
della misura di moto su Cheope. Non assegniamo loro valori inventati.

Le durate Capella lette dai soli metadati sono 32.868617740 e 31.847119489 s.
Il confronto con toni coerenti normalizzati e solo condizionale: non
riproduce l'eccitazione ambientale, la risposta dei riflettori o il SAR
completo. 1/T e una spaziatura Fourier, non una soglia universale sotto
la quale sia impossibile stimare differenze di frequenza.

Inoltre confrontare due geometrie gia note non significa trovare la
posizione di una camera sconosciuta. Non abbiamo invertito una mappa di
cavita e non abbiamo studiato gli oggetti dentro le stanze o i 648 m.

## Prossimo Criterio Tecnico

La prossima fase utile sarebbe verificare se la firma sopravvive a
incertezze spaziali realistiche della muratura e del basamento e a una
proiezione radar dei moti superficiali. In parallelo serve un estimatore
di moto validato sulle celle reali, non soltanto su punti sintetici isolati.
Se alternative senza quelle camere spiegassero altrettanto bene le misure,
non potremmo attribuire il risultato alle camere. Nessun ulteriore fit o
modello 3D eliminerebbe da solo questa ambiguita.

Questa prima fase e conclusa: non e una validazione del lavoro degli autori,
ne una prova dell'impossibilita di ogni metodo alternativo. Il risultato
giustifica un approfondimento condizionale, non l'annuncio di un ritrovamento.
Non restano processi di calcolo attivi per questo esperimento.

## Verifiche E Riproduzione

- 26 test del modello/geometria/riepilogo e 14 test dell'audit/ripresa: tutti passati.
- 36 problemi principali, 432 modi: energie P1 ricalcolate indipendentemente senza il solver FEM; errore Rayleigh relativo massimo 9.96e-15.
- 15 valutazioni del fit aggiuntivo, 180 modi: controllo analitico delle energie e ricalcolo della scala/residuo completati in `nuisance_nu/VERIFICA.json`.
- Vincoli, massa, ortogonalita, volumi, hash e corrispondenze JSON/NPZ controllati. L'audit e successivo, non cieco, e non certifica l'osservabilita SAR.
- Primo run: 41.70 s, picco RSS circa 481 MiB; tutti i prodotti nuovi occupano circa 45 MiB, oltre a circa 4 MiB di codice/dipendenze. Nessuna nuova FFT gigante o cancellazione.

Le configurazioni e i sorgenti principali rimangono congelati. Per una
ripresa usare il wrapper separato, che controlla le cache prima di delegare
al runner originale:

```
~/sar/venv/bin/python 03_codice/cheope_calibrazione/elasticita_cavita/diagnostics/checked_run.py --check-only --output 02_nostri_conti/cheope_calibrazione/elasticita_cavita
```

Il runner originario conservato non confrontava le frequenze JSON delle
cache con le NPZ e segnalava male un'interruzione fra dati e sidecar. Nel
primo run pulito questo non ha alterato i risultati; l'audit lo ha verificato.
Il wrapper rifiuta ora incongruenze e file orfani, senza cancellare prove.
Una cache orfana va conservata e la prova ripetuta in una nuova directory.

Per i test diagnostici impostare
`PYTHONPATH=03_codice/cheope_calibrazione`.
`PROTOCOLLO.md` contiene fonti primarie e assunzioni; `RAPPORTO.md` la
tabella completa; `SENSIBILITA_SIMULATA.png` il grafico, non una sezione SAR.
