**Sposterei il lavoro sulla procedura originale degli autori, con una prova cieca come obiettivo centrale.** Il punto decisivo sarebbe verificare se sa prevedere posizione e geometria di cavità che chi elabora i dati non conosce.

La ritrattazione cambia il peso del paper: le sue conclusioni non possono più essere presentate come sostenute dalla validazione della rivista. Ma l’avviso, confermato anche dal [registro istituzionale di Strathclyde](https://pureportal.strath.ac.uk/en/publications/retracted-synthetic-aperture-radar-doppler-tomography-reveals-det/), non dettaglia gli errori e non costituisce da solo una dimostrazione dell’impossibilità del metodo.

Anche il nostro dossier consente una conclusione circoscritta: abbiamo ritirato gli indizi favorevoli della pseudoinversa e il test interrotto non poteva più raggiungere il criterio globale previsto. Abbiamo motivi solidi per abbandonare quella strada sperimentale, ma non una replica esatta fallita del programma Biondi. Lo documentano la [rettifica del 14 settembre](07_riscontro_codex_20260914/RETTIFICA_E_LIMITI.md) e la [relazione sull’interruzione](08_protocollo_primo_stadio_20260915/INTERRUZIONE_UTENTE/RELAZIONE.md).

Terrei separati tre risultati: **misurare vibrazioni superficiali; localizzare cavità; dimostrare le specifiche strutture profonde sotto Giza**. Il successo sul primo non implica il secondo, e quello sulle camere di Cheope non dimostra i pozzi a 648 metri.

Le proposte seguenti sono ordinate per rapporto orientativo fra forza del risultato e costo. Le cifre sono **stime progettuali delle spese vive, escluse retribuzioni**, ipotizzando collaborazioni scientifiche; non preventivi. Lavoro specialistico, accesso ai dati e autorizzazioni possono dominare il costo effettivo.

| Ordine | Proposta | Tempo orientativo | Spese vive | Quanto può essere decisiva |
|---|---|---|---|---|
| 1 | Riprodurre un caso originale e verificarne la validazione | 1–3 settimane dopo la consegna | €0–5.000 | Alta sulle prove pubblicate |
| 2 | Verificare identificabilità fisica e scala della profondità | 2–4 settimane | €0–3.000 | Potenzialmente decisiva sulla formulazione |
| 3 | Sfida cieca su siti con geometria interna documentata | 1–3 mesi dopo gli accordi | €2.000–20.000 con archivi disponibili | Molto alta sul metodo operativo |
| 4 | SAR e strumenti a terra simultanei | 1–3 mesi | €10.000–50.000 | Alta sulla misura delle vibrazioni |
| 5 | Esperimento con modifica controllata dell’interno | 2–6 mesi | €20.000–100.000 su un impianto esistente | Alta sul collegamento causale |
| 6 | Predizione a Giza e verifica indipendente | Molti mesi–anni | Decine–centinaia di migliaia di euro, o più | Massima sulla specifica struttura |

**1. Recuperare una dimostrazione originale completa, cominciando dalle loro migliori validazioni.**

Chiederei un caso Cheope e un caso Vesuvio tracciabili dall’ingresso SAR alla figura finale. Sul Vesuvio esistono confronti dichiarati sia con sismometri INGV sia con magnetotellurica e localizzazioni sismiche: meritano un controllo quantitativo sugli originali. Il dossier li distingue correttamente in [VESUVIO_LACUNE.md](02_nostri_conti/cheope_calibrazione/ricerca_online_20260914/VESUVIO_LACUNE.md).

Servono prodotti SAR identificati, configurazioni, serie intermedie, risultati numerici e dati indipendenti del confronto. Per INGV fisserei istante UTC, canale, risposta strumentale, filtri e trasformazione prevista fra misura a terra e osservabile radar. Cercare liberamente giorno, ritardo e filtro fino a trovare una correlazione non sarebbe una conferma.

**Se riesce:** la riproduzione della figura dimostra riproducibilità computazionale. Un accordo sincronizzato con strumenti indipendenti aggiunge evidenza fisica; una previsione quantitativa della profondità aggiunge un risultato ulteriore, alla risoluzione effettivamente verificata.

**Se fallisce:** una discrepanza irrimediabile ottenuta con gli stessi dati e la procedura originale colpisce direttamente quella dimostrazione. Se invece manca il materiale, il verdetto è «non verificabile con i materiali disponibili», non «fisicamente impossibile».

In parallelo chiederei alla rivista il dettaglio tecnico condivisibile dell’indagine e agli autori le loro risposte. Serve a capire quali obiezioni siano state realmente accertate, senza attribuire alla ritrattazione le nostre critiche per supposizione.

**2. Verificare se la profondità sia identificabile dai dati effettivamente misurati.**

Affiderei a uno specialista SAR e a uno di inversione elastica un compito ristretto: ricostruire il passaggio

*struttura interna e sorgenti → vibrazione superficiale → segnale radar → tracking → coordinata di profondità.*

La questione non è se Fourier sia lecita, ma quali informazioni consentano di assegnare una profondità unica.

Una verifica economica è già ben individuata: **a osservabile fissato**, cambiare il rapporto frequenza/velocità nel kernel Fourier riscal(a) l’asse di profondità. Bisogna stabilire come quel rapporto sia determinato indipendentemente dalle camere che si vogliono riconoscere, e se nel procedimento originale cambi anche l’estrazione dei dati.

La prova teorica più forte sarebbe trovare due configurazioni interne diverse, entrambe ammesse dalle ipotesi degli autori, che producano osservazioni indistinguibili considerando **tutti i canali e le geometrie realmente utilizzati**. Un controesempio su una sola traccia non basta a bocciare un sistema multicanale.

Aggiungerei pochi controlli sintetici mirati: strutture prive di cavità, cavità a profondità diverse, sorgenti variabili. La generazione dovrebbe partire dalla fisica, con un modello indipendente dall’inversa; generare `Y=A·h` e invertirla con la stessa `A` non risponde alla domanda.

**Se il modello regge:** otteniamo condizioni di funzionamento e previsioni verificabili, non ancora una validazione sperimentale.

**Se emerge una non unicità:** si confuta la pretesa di ricostruzione univoca entro quelle condizioni. Un semplice refuso dimensionale, invece, colpisce la formula stampata e potrebbe essere correggibile.

Non farei dipendere la prova empirica successiva dall’ottenimento di una teoria perfetta: un metodo può mostrare capacità predittiva prima che ogni dettaglio sia spiegato.

**3. Organizzare una sfida cieca: questa sarebbe la mia prova principale.**

Cercherei siti con cavità rilevate e documentazione interna non pubblica: gallerie, cave, manufatti massivi o impianti industriali. La scelta dovrebbe rispettare materiali, profondità, dimensioni e condizioni che Biondi dichiara adatte al metodo.

Un custode indipendente conserverebbe la geometria reale. Gli autori riceverebbero i dati radar e i metadati necessari, poi depositerebbero coordinate, profondità, dimensioni, incertezze e zone dichiarate prive di strutture. Solo dopo si aprirebbero i rilievi.

**Il codice proprietario non impedisce questa prova.** Si può usare un eseguibile congelato sotto controllo indipendente, oppure far depositare agli autori le previsioni, documentando la procedura. La prima soluzione rende più controllabile la ripetizione.

Servono casi di calibrazione separati, casi finali nuovi e negativi verificati entro volumi definiti. Il deserto, le nostre 25 traslazioni e zone semplicemente “senza cavità note” non sono negativi certificati. Anche un sito riconoscibile dal SAR richiede attenzione: nascondere il nome non serve se le planimetrie sotterranee sono pubbliche.

**Se riesce:** è una prova forte della capacità di localizzare strutture nascoste nel dominio testato. Dovrebbe superare anche previsioni banali basate su superficie, contesto o frequenza delle cavità.

**Se fallisce:** con condizioni di ammissibilità fissate prima e numerosità adeguata, confuta la prestazione promessa della procedura originale. L’obiezione «avete implementato male il nostro algoritmo» perde forza.

Per contenere i costi esplorerei subito l’[Open Call scientifica ASI](https://www.asi.it/bandi_e_concorsi/open-call-for-science-data-utilization-of-the-cosmo-skymed-mission-first-and-second-generation-english-version/), che prevede una quota di prodotti COSMO-SkyMed gratuiti per progetti approvati. Questo permetterebbe di cercare dati compatibili con quelli degli autori senza assumere automaticamente l’equivalenza delle nostre Capella.

**4. Misurare contemporaneamente il moto con SAR e strumenti a terra.**

Userei un sito accessibile, con sismometri o vibrometri calibrati presso le superfici effettivamente osservate dal radar. Registrerei sia vibrazioni ambientali sia stimoli controllati, con sequenze nascoste all’analista e condizioni accese/spente.

Un riflettore radar mosso in modo noto sarebbe utile per calibrare, ma servirebbe anche una superficie naturale o muraria: un bersaglio brillante isolato non rappresenta la piramide. Ampiezze e frequenze andrebbero scelte sulla sensibilità rivendicata e sulle misure reali, senza assumere che a Giza ci siano i millimetri imposti nelle nostre simulazioni.

Il confronto dovrebbe rispettare proiezione lungo la linea di vista, finestre temporali e risposta del tracking. Non pretenderei che una serie di shift coincida direttamente con una traccia sismometrica.

**Se riesce:** dimostra che il primo stadio misura moto reale e quantifica sensibilità, errori e falsi allarmi.

**Se fallisce:** contraddice la sensibilità dichiarata nelle condizioni provate, purché strumenti e configurazione abbiano funzionato correttamente.

È una prova importante, ma **non localizza da sola nessuna cavità**.

**5. Cambiare deliberatamente qualcosa all’interno, controllando la superficie.**

Cercherei un’opportunità presso un impianto esistente: una cavità accessibile il cui contenuto possa essere variato, oppure un cantiere dove una galleria venga realizzata sotto una superficie monitorata. Prima dell’intervento, gli autori dovrebbero prevedere quale cambiamento apparirà, dove e con quale incertezza.

Questa prova affronta direttamente la causalità: la ricostruzione risponde a una modifica interna verificata?

Servirebbero rilievi prima/dopo, misure delle vibrazioni, controlli delle condizioni esterne e acquisizioni ripetute. Un riempimento modifica massa e smorzamento, non equivale a trasformare una cavità in roccia piena; un cantiere introduce macchinari e sorgenti nuove. Questi effetti devono entrare nella previsione e nei controlli.

**Se riesce:** mostra un collegamento causale con l’interno. Se recupera anche posizione ed estensione della modifica, l’evidenza è molto più forte di una semplice variazione del segnale.

**Se fallisce:** smentisce la risposta prevista per quella modifica, entro la sensibilità verificata.

La terrei dopo la sfida su archivi perché richiede più organizzazione. Localizzare soltanto uno shaker sepolto resterebbe una prova sulla sorgente vibrante, non sulle cavità passive.

**6. Verificare una previsione precisa a Giza con una squadra indipendente.**

Qui separerei definitivamente Cheope dal sottosuolo profondo.

Le camere note possono servire a calibrare e controllare la ripetibilità, ma sono bersagli troppo conosciuti per una sfida realmente cieca. Per il corridoio nord esistono anche verifiche indipendenti recenti, comprese [misure ERT pubblicate nel 2025](https://www.nature.com/articles/s41598-025-29081-4): recuperare geometrie e dati dai gruppi coinvolti sarebbe più utile di ulteriori confronti grafici.

Per una prova nuova chiederei una previsione depositata **prima della verifica**: volume tridimensionale, coordinate, dimensioni minime e tolleranze. Una squadra diversa sceglierebbe come controllarlo.

**Se riesce:** conferma quella previsione archeologica; più successi indipendenti, con falsi positivi contabilizzati, sostengono il metodo.

**Se fallisce:** smentisce la struttura prevista soltanto se la verifica ha coperto il volume ed era sufficientemente sensibile.

Per i pozzi a 648 metri occorre un progetto specifico. Sismica, gravimetria o metodi elettrici possono produrre vincoli, ma un’anomalia non identifica automaticamente un pozzo. La muografia richiede una geometria adatta e non è una soluzione universale per il terreno sotto i rivelatori. Anche un sondaggio che manca il bersaglio non esclude tutto il volume. È la prova potenzialmente più definitiva sulla rivendicazione, ma la peggiore da cui cominciare per costo.

Perché questi risultati reggano, fisserei poche regole comuni:

- **Prestazioni dichiarate prima:** sensibilità, errore di profondità/localizzazione, risoluzione e falsi positivi per volume esaminato.
- **Numerosità adeguata:** siti e acquisizioni sono le unità sperimentali; pixel interpolati e sottoaperture sovrapposte non sono repliche indipendenti.
- **Procedura congelata:** parametri, georeferenziazione, selezioni e criterio primario depositati presso terzi prima dello svelamento. Le due date già esplorate non diventano nuove con un hash.
- **Esiti completi:** pubblicare anche errori, esclusioni e astensioni. Un risultato impreciso deve poter restare inconcludente; zero falsi allarmi su pochi casi non dimostra affidabilità generale.

A Biondi chiederei, in quest’ordine:

1. **Un caso minimo originale completo:** figura identificata, prodotti SAR e versioni, UTC, metadati, SLC complesse; dati grezzi se disponibili e necessari.
2. **La configurazione eseguibile:** software/versione, comandi, dipendenze, parametri e passaggi manuali; in alternativa un eseguibile congelato verificabile.
3. **Gli intermedi numerici:** sottoaperture, coppie e tempi, punti scelti/scartati, shift prima e dopo le correzioni, vettore `Y`, risultato prima della grafica.
4. **L’operatore realmente utilizzato:** significato di `t`, `2π`, `λ`, frequenza, baseline e simbolo dagger; Fourier, aggiunto o pseudoinversa; griglia e regolarizzazione eventuale.
5. **La determinazione della scala fisica:** quali velocità e frequenze sono misurate, quali assunte o calibrate; cosa cambia nei dati quando cambia la frequenza d’indagine; quale proprietà fisica rappresenta il tomogramma.
6. **La trasformazione in coordinate metriche:** origine, assi, datum, rotazioni, interpolazioni, riscalature e ogni intervento fra array, figure e CAD.
7. **Le validazioni originali:** serie SAR e INGV sincronizzate, canali, filtri, dati magnetotellurici e sismici, geometrie di riferimento e relative incertezze.
8. **La storia delle selezioni:** acquisizioni e parametri tentati, risultati esclusi, camere usate per calibrare, criteri con cui sono state scelte le figure.
9. **Una prestazione falsificabile e il dominio d’impiego:** condizioni nelle quali accetta che il metodo venga giudicato; requisiti minimi dei dati e criteri preventivi di esclusione.
10. **I chiarimenti documentali mancanti:** risposte ai revisori, replica tecnica alla ritrattazione e materiali successivi che correggano o completino il metodo del 2022.

Nel primo mese finanzierei soprattutto i punti 1 e 2 e cercherei contemporaneamente un ente disposto a custodire i rilievi per il punto 3. Metterei un limite al lavoro documentale, evitando un’attesa indefinita degli autori. **Il primo investimento sperimentale consistente lo destinerei alla sfida cieca sulla loro procedura:** è quello che può trasformare più direttamente la controversia in un risultato misurabile.
