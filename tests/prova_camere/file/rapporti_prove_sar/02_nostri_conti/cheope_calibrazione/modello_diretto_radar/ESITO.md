# Un Modello Piu Esplicito, Non Ancora Camere Dal Satellite

6 settembre 2026. Nuova strada autorizzata dall'utente: partire dalla
fisica, prevedere il segnale radar e confrontare ipotesi, anziche cercare
colori simili alle immagini di Biondi/Malanga. Le vecchie prove restano
intatte. Nessuna camera o pozzo rilevato in questa fase.

## Il Progresso Concreto

Ora la catena e esplicita: movimento del basamento -> deformazione della
piramide -> movimento della superficie verso il satellite -> fase di
riflettori radar ideali. Il calcolo include sorgente complessa,
smorzamento e linea di vista variabile durante il passaggio. Le equazioni
elastiche sono risolte direttamente, non limitate ai 12/24 modi precedenti.

Sono stati confrontati quattro modelli: piena, solo Re, solo Regina,
entrambe. Le posizioni delle camere sono fornite alle ipotesi: questo e
un test di discriminazione, NON una ricerca alla cieca delle posizioni.
Due geometrie orbitali Capella, due griglie FEM, nove combinazioni di
rigidita/smorzamento per ipotesi e rumore di fase a quattro livelli.

**Il modello riconosce le quattro ipotesi in condizioni simulate ideali,
ma la prima versione era fragile al cambio di griglia. Una correzione
numerica comune migliora nettamente quel confronto. Non sappiamo ancora
se la firma sia accessibile nei dati SAR reali.**

## Prima Prova: L'Errore Della Griglia Pesa Piu Delle Camere

216 risposte armoniche calcolate, tre frequenze 2.0/2.3/2.6 Hz, 768
confronti sintetici. Parametri della sorgente, E e smorzamento scelti
soltanto sui punti train, poi predizione sui punti esclusi. E varia
fra .98 e 1.02 del valore nominale: e uno scenario, non un'incertezza
materiale misurata a Cheope.

Senza rumore, usando la stessa griglia per generare e interpretare il
segnale, tutte le 96 classificazioni sono corrette. E un controllo
favorevole, non una conferma indipendente. Passando da verita fine a
interpretazione medium, tutti i 24 casi di piramide piena finiscono invece
in testa a una delle ipotesi con cavita. Una graduatoria produce sempre
un vincitore: senza validazione questo diventerebbe un falso rilevamento.

Per il modello con entrambe le camere, il residuo da cambio di griglia e
circa 29-30 volte il residuo che separa la piramide piena dalla verita con
camere, dopo il fit dei parametri. Sono mediane appaiate condizionali,
non un limite certificato dell'errore FEM.
[Risultati e definizioni](run_01/RAPPORTO_NUMERICO.md),
[matrici di confusione, SOLO simulazioni](run_01/CONFRONTO_SINTETICO.png).

## Seconda Prova: Correzione Senza Accordare Le Camere

Invece di ritoccare frequenze e filtri, e stata fissata una correzione
uguale per tutte le ipotesi, ricavata solamente dai due modelli PIENI:

    risposta corretta H = fine piena + (medium H - medium piena)

Le risposte fini con camere non entrano nella costruzione del candidato;
servono soltanto come verita simulata nel confronto. Non sono stati
accordati coefficienti per favorire le camere. E pero una prova
successiva, motivata dall'esito precedente, non una conferma cieca.
Il controllo pieno coincide per costruzione col riferimento fine.

Nei casi con entrambe le camere il residuo sui punti esclusi dal fit
si riduce di circa 209-225 volte, mediana dei rapporti appaiati sulle due
geometrie orbitali. Questo migliora un'approssimazione numerica, non
dimostra prestazioni migliori del software privato degli autori.

| Rumore di fase simulato, sigma rad | Ipotesi corretta / 96 | Piena scelta come cavita / 24 |
|---|---:|---:|
| 0 | 96 | 0 |
| 1e-8 | 96 | 0 |
| 1e-6 | 25 | 11 |
| 1e-4 | 24 | 12 |

Il successo senza rumore comprende 72 casi con cavita e 24 controlli
pieni, questi ultimi non indipendenti dalla costruzione della correzione.
Aumentando il rumore provato si perde la discriminazione. Non abbiamo
misurato quale di questi livelli corrisponda al SAR reale. Non sono
probabilita archeologiche o un tasso generale di falsi allarmi.
[Protocollo della correzione](../../../03_codice/cheope_calibrazione/modello_diretto_radar/correzione/PROTOCOLLO.md),
[risultati completi della correzione](correzione_comune_01/RAPPORTO.md).

## Come Sono Usati I 2.3 E I Circa 110 Hz

Lo studio 2026 riporta picchi H/V concentrati fra 2.0 e 2.6 Hz, media
circa 2.3. Non e una misura di spostamento assoluto, ne la frequenza
identificativa di una camera. Qui quella banda e usata per sollecitazioni
ipotetiche: non abbiamo adattato la rigidita per ottenere un autovalore
a 2.3 Hz, ne simulato quantitativamente le curve H/V sperimentali.

L'indicazione dell'utente su Reid e pertinente: nei materiali reperiti
compare circa **117 Hz**, con resoconti di esperimenti acustici e cimatica.
Non e stata verificata una misura autonoma di Dunn a 110 Hz. Non abbiamo
un trasferimento calibrato da pressione nel coffer a spostamento esterno:
110/117 Hz non diventano parametri meccanici misurati in questa prova.
Fonti primarie e limiti in [FREQUENZE_FONTI.md](FREQUENZE_FONTI.md).

## Cosa Non E Ancora Stato Fatto

La generazione assume riflettori superficiali isolati, risolti e con
guadagno noto. Dai file Capella sono stati usati SOLO metadati geometrici
e RF: nessuna intensita, fase SLC o campione CPHD e stato estratto qui.
La norma della sorgente di 1 micrometro e il rumore sono scenari numerici,
NON misure di Cheope. I tempi sono una griglia sintetica, non nuovi
campioni radar indipendenti estratti dalle acquisizioni.

Restano terreno deformabile, giunti, distribuzione reale dei materiali,
altre strutture interne e sorgenti non uniformi. La correzione delle
griglie non corregge questi errori fisici. La piramide monolitica con
materiale nominale non rappresenta gia la struttura reale di Cheope.
Il primo benchmark non include
Big Void e corridoio: il primo ha vincoli regionali ma non una forma
chiusa nota; per il North Face Corridor manca qui il raccordo esterno
verificato del suo rilievo locale. L'interpretazione di "corridoio" come
NFC e provvisoria, non una sostituzione di bersaglio gia eseguita.
[Inventario geometrico e criteri](TARGET_E_LIMITI.md).

Il prossimo passaggio richiede un osservabile SAR reale confrontabile,
con controllo di rumore, riflettori e contributi sovrapposti, e una prova
di robustezza rispetto al modello fisico. Solo dopo si puo tentare una
localizzazione, invece del confronto fra quattro forme gia note.
Nessuna nuvola di punti o estrapolazione ai pozzi di 648 m e giustificata
da questi risultati. Questa fase numerica e conclusa, non l'intera ricerca.

## Verifica E Riproduzione

17 test del nucleo e dell'iniezione, tre della correzione, piu controlli
indipendenti dell'auditor. Il primo audit verifica 174 hash, 768
graduatorie e 3072 norme delle sorgenti stimate. Tre risposte FEM sono
ricalcolate imponendo il basamento direttamente: errore relativo massimo
sulla deformazione 2.30e-13. Residuo massimo delle 216 soluzioni del
runner 6.02e-14. Le graduatorie non sostituiscono una significativita
statistica di scoperta.
[Audit iniziale](run_01/diagnostics/VERIFICA_INDIPENDENTE.json).

L'audit della correzione controlla 183 hash, le 36 formule su 125388
valori complessi, 384 graduatorie e 1536 norme della sorgente. Sono stati
rigenerati anche 96 errori train/test prefissati, senza rifare il fit:
differenza massima del RMSE 3.68e-17 rad. Sorgenti, tempi e punti esclusi
coincidono con la prova precedente.
[Audit della correzione](correzione_comune_01/diagnostics/VERIFICA_CORREZIONE.json).

Codice e comandi nel
[README](../../../03_codice/cheope_calibrazione/modello_diretto_radar/README.md).
Controlli finali in [VERIFICA_CONSEGNA.json](VERIFICA_CONSEGNA.json).
Le ricevute congelano input, formule, configurazioni e risultati. Nessuna
modifica ai vecchi esperimenti, nessuna cancellazione o compattazione.
