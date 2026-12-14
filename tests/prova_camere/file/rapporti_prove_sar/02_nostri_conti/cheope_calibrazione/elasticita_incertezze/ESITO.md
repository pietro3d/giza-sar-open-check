# Le Camere Lasciano Una Firma Simulata, Non Ancora Misurata

5 settembre 2026. Seconda prova meccanica, separata dalla replica SAR.
Segue [il primo esperimento](../elasticita_cavita/ESITO.md).
Nessuna camera o pozzo rilevato: qui confrontiamo modelli numerici.

## La Domanda E Il Risultato

Una piccola variazione della rigidita della pietra puo far vibrare una
piramide piena come quella con le camere del Re e della Regina?

Nel caso provato riesce a imitarne una parte, non tutta. Accordando il
materiale sulle prime 12 frequenze, lo scarto RMS quasi
si dimezza. Ma sulle altre 12 frequenze, escluse dall'accordatura,
la differenza aumenta. Il comportamento si ripete sull'altra mesh,
senza modificare nuovamente i parametri.

Questo lascia aperta una strada meccanica da studiare: non abbiamo
annullato l'intera firma delle camere. Non dimostra pero che quella firma
sia unica o misurabile nei dati satellitari disponibili. Conoscere gia
le camere permette di simularle, non equivale a ritrovarle alla cieca.

## Come Abbiamo Provato

Stesse geometrie e mesh del primo esperimento; base incastrata,
E nominale 81 GPa, densita 2700 kg/m3, coefficiente di Poisson 0.25.
Nel modello pieno E varia nello spazio attraverso otto funzioni
quadratiche regolari, non centrate sulle camere. Ogni coefficiente e
limitato a +/-0.0025: insieme garantiscono una variazione puntuale
non superiore al 2%. E uno scenario di sensibilita, NON un'incertezza
misurata del materiale di Cheope; Cheope non e tutta granito.

Il [protocollo](PROTOCOLLO.md) e stato congelato prima dei nuovi calcoli.
Tre partenze prefissate dell'ottimizzatore, obiettivo sulle frequenze
ordinate 1-12; nessun valore SAR usato. I parametri scelti sono stati
salvati prima del ricalcolo FEM completo a 24 modi. Stessi parametri
trasferiti dalla mesh fine alla medium, senza riaccordatura.
I modi 13-24 sono esclusi dall'obiettivo, ma restano simulazioni dello
stesso sistema: NON sono dati sperimentali indipendenti.

| Mesh e frequenze | RMS prima, Hz | RMS dopo, Hz | Dopo / prima |
|---|---:|---:|---:|
| Fine, 1-12 usate nel fit | 0.006278799 | 0.003306723 | 0.52665 |
| Fine, 13-24 escluse | 0.003491832 | 0.004086759 | 1.17038 |
| Medium, 1-12, senza nuovo fit | 0.005987327 | 0.003365412 | 0.56209 |
| Medium, 13-24 escluse | 0.003551363 | 0.004504265 | 1.26832 |

Quindi: -47.34% sul gruppo accordato fine, +17.04% sul gruppo escluso;
sulla medium rispettivamente -43.79% e +26.83%. Sono variazioni del
residuo RMS, non percentuali di camere riconosciute.

Il profilo scelto ha somma dei moduli dei coefficienti 0.0128182652:
garantisce |Delta E/E| <= 1.28183% ovunque. Questo e un limite superiore,
non l'estremo effettivo del campo. Quattro coefficienti raggiungono
il vincolo imposto. Non abbiamo certificato il minimo globale ne
esaurito i profili materiali possibili.

La base ridotta serve soltanto a velocizzare il fit. Al candidato scelto,
il suo errore RMS rispetto al FEM completo e 0.0000038566 Hz sulle prime
12 frequenze: circa lo 0.117% del residuo rimasto. Il mancato accordo
completo non e quindi spiegato da quell'errore numerico locale.

## Che Cosa Proietterebbe Il Radar

Diagnostica successiva separata, con campionamento fissato prima del
confronto: 129 punti sulle facce ideali e sul tetto; interpolazione nei
tetraedri effettivi. Proiezione delle prime 12 forme di movimento lungo
le direzioni satellitari ricavate dai metadati Capella, al centro delle
due aperture. Quota della base H0=75 m assunta, non misurata.

Il confronto usa lo spazio generato dalle 12 forme, non il singolo modo:
massimo angolo principale pieno/camere di 0.31529 e 0.25027 gradi per
1004 e 0916; dopo il fit del materiale 0.42242 e 0.77081 gradi. In questa
diagnostica l'accordatura delle frequenze non migliora la somiglianza
complessiva delle forme proiettate.

Questi sono angoli tra spazi matematici, NON inclinazioni dei muri o
ampiezze di vibrazione. Ammettono combinazioni anche di modi a frequenze
diverse: non confrontano l'intera risposta fisica frequenza per frequenza.
Le forme sono normalizzate a massa modale unitaria, non in nanometri.
Non sono calibrati eccitazione, smorzamento, riflettori, guadagni complessi
o rumore. Le due date non sono simultanee e non costituiscono una misura
vettoriale 3D. La visibilita geometrica non garantisce un bersaglio radar
coerente; manca anche la variazione della LOS durante il passaggio.

## Verifiche E Riproducibilita

- 26 nuovi test unitari superati: 6 modello, 5 audit energetico, 15 LOS.
- Ricalcolo analitico indipendente delle energie di 144 modi: errore
  relativo Rayleigh massimo 9.03e-15; controllati 188 hash.
- Interpolazione LOS ricalcolata con determinanti e confronto con QR:
  differenza massima dei pesi 4.00e-15, dei coseni principali 1.23e-15.
- Gli otto RMS e i quattro vettori residui sono stati ricalcolati dai
  prodotti NPZ: coincidono con la sintesi JSON; controllati anche i
  vincoli hash del piano LOS complessivo e delle due fonti archiviate.
- Parametri, modelli e sorgenti congelati preservati. Calcolo FEM
  principale 29.4 s, picco RAM circa 715 MiB; due thread numerici.

I dettagli sono in [RISULTATI.json](RISULTATI.json),
[PARAMETRI_FISSATI.json](PARAMETRI_FISSATI.json),
[audit FEM](diagnostics/VERIFICA_RUN.json) e
[audit proiezione](los/VERIFICA_PROIEZIONE.json).
Gli audit controllano numeri e provenienza, non validita fisica.
Comandi riproducibili nel
[README del codice](../../../03_codice/cheope_calibrazione/elasticita_incertezze/README.md).

Il wrapper operativo del primo esperimento e stato revisionato e
ricontrollato separatamente: 10 test in
`../elasticita_cavita/diagnostics/TEST_WRAPPER_REVISIONE.log`.
Non modifica i risultati storici. La prima invocazione dei cinque test
del nuovo audit aveva una directory di importazione errata; il log
`diagnostics/TEST_INVOCATION_ERROR.log` e conservato. Il successivo
`diagnostics/TEST.log` documenta i cinque test effettivamente eseguiti.

## Cosa Manca E Quale Passo Ha Senso

Non sono stati aggiunti terreno deformabile, giunti, altre strutture
interne, prestress, smorzamento o sorgenti reali. Non abbiamo stimato
dal SAR le 24 frequenze e le corrispondenti forme di movimento.
Nessuna nuova sezione in profondita e nessun test sui pozzi di 648 m.

E stato individuato un riferimento sperimentale da valutare prima di
ulteriori accordature: [nota sulle misure reali HVSR](MISURE_REALI_HVSR.md).
E successivo al congelamento dei nostri modelli e non e stato usato
nel fit. Non fornisce automaticamente la firma delle camere.

La migliore obiezione contro questa prova e solida: una piramide
monolitica con due soli vuoti e base incastrata non rappresenta ancora
Cheope, e un residuo simulato non e un segnale osservato. Per procedere
serve confrontare lo stesso osservabile fisico con misure reali, con
incertezze esplicite, prima di invertire per cavita sconosciute.
Cambiare colori o aggiungere un modello 3D non colmerebbe questo passaggio.

Questa fase e terminata; nessun calcolo lasciato in coda. Nessuna
ulteriore cancellazione o compattazione WSL.
