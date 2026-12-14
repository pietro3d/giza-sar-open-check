# B1 concluso: frequenza parzialmente recuperata, rilevamento non validato

14 settembre 2026. Unica esecuzione del protocollo B1, completata senza
incidenti o cambiamenti dei parametri. Questa relazione e' successiva
alla verifica indipendente; non riscrive il protocollo o gli esiti A2.

## Risposta breve

**B1 non supera i criteri congelati. Ma sarebbe sbagliato concludere
che non emerge alcuna risposta al moto.** Nella simulazione con moto
radiale di 5 mm, la frequenza viene recuperata in 26 casi su 32. Con
1 mm, zero su 32. Nessun caso supera tutti i requisiti di rilevamento.

Il dato favorevole piu' consistente e' 5 mm a 2.317 Hz: il fit cieco
restituisce 2.32 Hz in tutti i 16 casi, sulle due geometrie e con entrambi
i segni spettrali. Non ha ricevuto la frequenza iniettata in ingresso.

**Non sono state viste camere, ne' validati ampiezza fisica del moto,
sensibilita' sulle immagini reali o profondita'.** Si tratta di un
forward sintetico con geometrie tratte dalle metadata Capella, non di
un rilevamento sui pixel delle acquisizioni reali. Nessun confronto
prestazionale o equivalenza col software Biondi-Malanga e' dimostrato.

## Che cosa e' stato verificato

Un punto con moto LOS sinusoidale, otto punti fermi, somma coerente e
rumore complesso persistente per bin. Nessuna risposta statica esatta
consegnata all'estimatore. ROI e misuratore Fourier A2 invariati;
513 look rettangolari di durata T/2, 512 confronti adiacenti per caso.

76 casi statici di calibrazione, derivati da 19 scene; poi 16 casi statici
holdout e 64 mobili, derivati da quattro scene nuove. Totale 156 casi e
79872 confronti di look. Le quattro scene
holdout sono ripetute fra condizioni, geometrie e segni: i conteggi
non rappresentano altrettante repliche statisticamente indipendenti.

Il bersaglio e' vicino al centro di una ROI assegnata e ha la maggiore
potenza nominale individuale. Il rumore e' nominalmente a 40 dB rispetto
alla somma delle potenze dei coefficienti: non e' l'SNR misurato in un
SAR reale. Le ampiezze 1/5 mm sono iniezioni, non misure della piramide;
qui non ne e' stata verificata la plausibilita' ambientale.

## Il risultato favorevole, senza nasconderlo

La frequenza corretta significa errore <=1/span temporale, come fissato
prima dei risultati. La ricerca va da 0.2 a 10 Hz a passo 0.01, senza
leggere la frequenza vera. La tabella unisce i due segni SOLO per
leggibilita': ogni denominatore otto comprende quattro scene x due segni.
Il file JSON conserva tutte le condizioni separate.

| Moto iniettato | Frequenza | Corretta su 0916 | Corretta su 1004 | Rilevamenti completi |
| --- | ---: | ---: | ---: | ---: |
| 1 mm | 2.317 Hz | 0/8 | 0/8 | 0/16 |
| 1 mm | 5.173 Hz | 0/8 | 0/8 | 0/16 |
| 5 mm | 2.317 Hz | 8/8 | 8/8 | 0/16 |
| 5 mm | 5.173 Hz | 2/8 | 8/8 | 0/16 |

A 5 mm/5.173 Hz, nella geometria 1004 il massimo cade a 5.17 o
5.18 Hz; su 0916, oltre ai due casi corretti, compaiono massimi a
4.86, 4.96 e 5.33 Hz, oppure una serie nulla. Non selezioniamo la sola
geometria favorevole.

In totale, 31/64 casi mobili hanno potenza armonica maggiore del
massimo statico: 30 sono a 5 mm e uno a 1 mm. In 26/64 il massimo e'
anche alla frequenza corretta. Questi 26 appartengono tutti al gruppo
5 mm e costituiscono un risultato parziale positivo del forward e del
misuratore, non il successo del criterio completo.

## Perche' il test completo fallisce

Tutti i 79872 confronti sono finiti e accettati da A2. Quindi non sono
i rifiuti o una copertura insufficiente a far fallire B1.

Tutti i 76 score statici di calibrazione sono zero; cosi' anche quelli
dei 16 statici holdout. Per questi casi anche gli shift grezzi sono
esattamente zero sulla griglia A2. **Non significa che il rumore fisico
sia zero:** significa che questo osservabile discretizzato restituisce
zero in quei casi sintetici. I 16 controlli holdout non hanno falsi
rilevamenti, ma sono pochi e non certificano un FPR universale.

Nei 31 mobili con S>0, il superamento del fondo e il rango 1/20 passano.
Fallisce invece la condizione prescritta: una sola armonica deve
spiegare almeno l'80% del residuo dopo il trend. Il massimo osservato
e' 78.7616%; molte altre frazioni sono sensibilmente inferiori.

- A 5 mm/2.317 Hz la frazione spiegata va da 20.6508% a 78.7616%.
- A 5 mm/5.173 Hz va da 2.5033% a 63.3640%, nei casi con energia residua.
- Nel solo caso 1 mm non nullo e' 0.4624%, con massimo a 0.61 Hz,
  non alla frequenza vera di 2.317 Hz.

Gli altri 33 mobili non hanno energia residua. Quindi il risultato
registrato resta **0/64 rilevamenti completi**, zero condizioni mobili
superate su 16 e zero strati B1 superati su quattro. Non abbassiamo
l'80% per promuovere un risultato gia' osservato.

Quell'80% e' una scelta ingegneristica congelata, non una legge fisica.
Non raggiungerlo non dimostra assenza di informazione sul movimento.

## Cosa mostrano le tracce grezze

Tutti gli shift range sono zero. Gli shift azimuth mobili sono quasi
sempre 0 o +/-1/256 pixel; compare una sola stima a -2/256.
A 1 mm, 16383 confronti su 16384 sono zero: rimane un solo passo
azimuth a -1/256. A 5 mm la risposta e' piu' articolata e in molte
condizioni periodica, ma fortemente quantizzata.

Questo documenta un limite dell'osservabile rispetto alla sinusoide
fisica iniettata. Non abbiamo isolato con un esperimento fattoriale
quanta perdita dipenda da quantizzazione, ROI, PSF o passaggio al modulo.
Moltiplicare questi shift per la spaziatura del pixel non recupera
automaticamente l'ampiezza radiale vera.

## Limite fisico individuato prima di leggere gli esiti

Durante l'elaborazione, alle 12:22:30 UTC, e' stata salvata una
[nota analitica separata](NOTA_TRASFERIMENTO_PRE_ESITO.md), senza leggere
le tracce mobili. Non e' una nuova preregistrazione e non modifica B1.
Il calcolo e' riproducibile in [ANALISI_TRASFERIMENTO.json](ANALISI_TRASFERIMENTO.json).

Nell'approssimazione locale del forward, una modulazione sinusoidale
della fase produce repliche coerenti della PSF, non una figura che
si sposta rigidamente. I centri delle prime repliche azimuth risultano
a circa 3.76--4.05 m per 2.317 Hz e 8.39--9.05 m per 5.173 Hz, mentre
la semilarghezza della ROI e' circa 2.70--2.99 m.

L'espansione in serie e le derivate sono state ricalcolate e controllate
numericamente. Ma questa e' una linearizzazione locale: non misura la
risposta dei lobi laterali e NON dimostra che allargando la ROI avremmo
superato il test. Mostra perche' non e' lecito dedurre da B1 che la fase
SAR, o il campo ricostruito esterno alla ROI, non contengano informazione.

La migliore obiezione di un ingegnere radar a una nostra conclusione
troppo negativa sarebbe: "stai cercando traslazioni del modulo in una
ROI piccola, mentre il moto modula la fase e puo' distribuirsi in
repliche e deformazioni". **Questa obiezione regge contro l'inferenza
'il SAR non puo' misurare moto'. Non dimostra nulla sulle camere o sui
pozzi di Biondi-Malanga.** Anche il recupero parziale di frequenza in B1
impedisce di dire che qui non esista alcuna risposta al movimento.

## Integrita' e verifica indipendente

- Sigillo di 85 file: 11:39:08.562212 UTC.
- Avvio B1: 11:39:13.062013 UTC.
- Calibrazione salvata: 12:13:22.685908 UTC.
- Avvio holdout: 12:13:22.688659 UTC, prima di ciascun caso holdout.
- Fine: 12:52:19.920600 UTC, 156/156 casi completati; circa 73 minuti.

SHA-256 del sigillo B1:
`fc78d2867a074c2c34babd975b01c4257b6b8f982c021a779711728336bcd6d6`.

54 test software superati prima del sigillo. Il massimo errore relativo
fra ricostruzione diretta e ricorsiva durante B1 e' 1.391e-10, contro
il limite 1e-7. Nessun incidente e nessuna ripetizione dell'esperimento.

La [verifica indipendente](VERIFICA_INDIPENDENTE_B1.json) ricalcola le
statistiche dai CSV con una proiezione QR distinta dal codice del fit:
**887543 controlli, zero discrepanze**, 156 casi e 79872 coppie.
Verificati 85 input e 472 output, prima e dopo l'audit; controllate
cronologia, copertura, rango, frequenza e denominatori.

Non rigenera immagini, non ricalcola A2 o i gradienti dalle immagini,
e non costituisce una verifica indipendente della fisica del forward.
Hash e orari locali non sono una marca temporale esterna.

File principali: [protocollo](PROTOCOLLO_B1.md),
[esito completo](RISULTATI_B1/ESITO_B1.json),
[fondo congelato](RISULTATI_B1/CALIBRAZIONE_B1.json),
[manifest di chiusura](RISULTATI_B1/FINE.json).
Ogni directory `RISULTATI_B1/B1_xxxx` conserva il proprio `SHIFT.csv`
e `MISURA.json`. Cartella dei risultati e documenti circa 18 MB;
nessuno stack raster pesante e nessun dato SAR scaricato.

## Stato della ricerca e prossimo confine

A2 supera la prova di registrazione di figure sintetiche; B1 mostra
recupero parziale della frequenza nel forward SAR, ma non supera il
rilevamento completo. Il trasferimento a un moto metrico resta non
verificato, e nessuna nuova prova sulle cavita' e' stata eseguita.

Se si prosegue, il problema da risolvere e' un osservabile coerente con
la modulazione fisica, non un abbassamento della soglia B1 o un'immagine
piu' convincente. La nota sul trasferimento offre una motivazione
analitica per studiarlo; non garantisce che riuscira'. Qualunque nuovo
metodo richiedera' casi distinti e protocollo separato prima dei risultati.
Non e' stato ancora implementato o eseguito in questa consegna.
