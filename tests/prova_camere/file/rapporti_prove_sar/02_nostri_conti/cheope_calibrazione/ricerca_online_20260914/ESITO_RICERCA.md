# Disponibilita online dei materiali per la riproduzione

Aggiornamento successivo nello stesso giorno: recuperate due copie Wayback
della pagina di revisione e i sei URL originali degli allegati, non i PDF.
[Esito e provenienza del recupero](wayback_allegati/README.md).
[Proposta per il passo successivo](PROSSIMO_PASSO.md), non ancora sigillata
o eseguita. Il testo sotto conserva lo stato della prima ricerca.

Ricerca del 14 settembre 2026. Audit documentale, non nuovo esperimento.
Nessun dato SAR scaricato, nessun programma esterno eseguito, nessuna modifica
dei protocolli sigillati o dei risultati precedenti.

## Risposta

Sono stati trovati materiali pubblici utili che non risultavano discussi
nella rilettura locale del 13 settembre: soprattutto codice indipendente,
configurazioni e intermedi numerici su una acquisizione Capella di Giza.
Non e' stato trovato, nelle fonti effettivamente controllate, un caso
originale Biondi-Malanga completo che leghi prodotto SAR, configurazione,
intermedi e coordinate a una loro figura specifica.

Questa non e' una prova di assenza da tutta Internet. La documentazione
consultata lascia pendenze precise, descritte sotto. La disponibilita di
codice di terzi non dimostra ne' l'equivalenza con il programma degli autori
ne' la validita fisica delle rispettive immagini.

## Materiale degli autori e del progetto partner

- [Paper Cheope, PDF ufficiale](https://mdpi-res.com/d_attachment/remotesensing/remotesensing-14-05231/article_deploy/remotesensing-14-05231.pdf):
  la dichiarazione sui dati e' `Data Availability Statement: Not applicable`.
  Le formule e i metadati parziali non sono inesistenti: vanno conservate
  le rettifiche della [rilettura del 13 settembre](../rilettura_fonti_team_20260913/RELAZIONE.md),
  compresa la definizione complessa degli shift nei riferimenti precedenti.
  Oggi il passaggio sulla disponibilita e' stato ricontrollato tramite
  indicizzazione del PDF ufficiale; l'apertura diretta web del PDF e' fallita.
- [HarmonicSAR, Scientific Papers](https://www.harmonicsar.com/Scientific_Papers.html)
  rinvia ad articoli; [The Great Pyramid](https://www.harmonicsar.com/The_Great_Pyramid.html)
  offre immagini e video. Queste pagine sono state aperte, ma non forniscono
  un pacchetto con input e configurazione della figura.
- [Domanda di brevetto WO2024008365A1](https://patents.google.com/patent/WO2024008365A1/en):
  accessibile; descrive sotto-aperture, spostamenti subpixel e focalizzazione
  Fourier. Non e' una nuova release di codice o una configurazione Giza.
  Non viene qui formulata alcuna conclusione sullo stato giuridico.
- [ArchaeoSAR / Digital Dig](https://archaeologicalrescue.org/archaeosar/),
  pagina del partner datata 2 maggio 2026, dichiara una collaborazione con
  Biondi e una rete di calcolo prevista con accesso controllato. Dati e
  algoritmi centrali rimarrebbero riservati; la pagina annuncia un futuro
  collegamento per il client, non espone oggi un caso riproducibile aperto.
  Riferisce anche la condivisione del software con Howard Zebker sotto NDA:
  e' una dichiarazione del partner, non una conferma indipendente Stanford
  o l'esito di una replica. Prestare calcolo non equivale a poter ispezionare
  e riprodurre autonomamente l'intero procedimento.

## Novita utilizzabile: ResonarSat

[Repository di teoAmico](https://github.com/teoAmico/ResonarSat), indipendente
dagli autori. Commit osservato tramite API pubblica:
`3af02ffb6798c7602575f576fdb7d2d4f0c75e92`.

Il [registro dell'esecuzione su Cheope](https://github.com/teoAmico/ResonarSat/blob/3af02ffb6798c7602575f576fdb7d2d4f0c75e92/runs/giza/2026-07-29-patent-exact-true-khufu/RUN.md)
identifica `CAPELLA_C13_SP_CPHD_HH_20241004001939_20241004002012` e pubblica
comandi e parametri. La cartella contiene CSV degli shift, tomogramma
numerico `.f32`, header, metadati e immagini. L'albero e' stato verificato
dall'agente; il responsabile ha letto registro e metadati.

Data, satellite e intervallo coincidono con l'acquisizione gia' documentata
in `02_nostri_conti/FILE_USATI_con_checksum.md`. Quel manifest storico
identifica il prodotto SLC: coincidenza dell'acquisizione non significa
uguaglianza byte per byte fra SLC, CPHD e relative elaborazioni. Non e'
stata verificata oggi l'identita di un CPHD locale mediante checksum.

I [metadati del tomogramma](https://github.com/teoAmico/ResonarSat/blob/3af02ffb6798c7602575f576fdb7d2d4f0c75e92/runs/giza/2026-07-29-patent-exact-true-khufu/khufu_tomo.f32.meta)
dichiarano velocita 6600 m/s, frequenza 22000 Hz e steering convenzionale
`exp(j*Kz*z)`, esplicitamente non letterale rispetto all'equazione 22.
La scala di profondita dipende dai parametri assunti, non misurati dal
programma. La denominazione della cartella `patent-exact` non certifica
quindi una replica esatta.

Utilita: confrontare stadi numerici e scelte implementative senza attendere
il software privato. Limite: non sono stati rieseguiti i comandi o verificati
i risultati scientifici. Non si adotta la conclusione negativa del registro,
ne' la sua approssimazione del tracking come semplice media dello spostamento.
Il repository conserva inoltre una storia di rettifiche: un eventuale audit
deve leggerla, non selezionare soltanto una precedente conclusione favorevole.

## Altri tentativi indipendenti

- [Jashua Luna, relazione tecnica](https://www.jashualuna.info/Parallel-Tomography)
  e [codice CUDA/C++ e Python](https://github.com/not-JASH/sar-doppler-tomography):
  catena eseguibile, simulazioni e scelte correttive esplicite. La relazione
  limita i prodotti TerraSAR-X reali a prove di ingresso e prestazioni;
  non dichiara una validazione delle strutture interne reali. La pagina
  metodologica e' stata letta, non e' stato verificato tutto il codice.
- [Emmanuel Pio Pastore, biondirepro](https://github.com/emmanuel6474/biondirepro):
  repository pubblico riferito a un audit del Vesuvio. L'albero controllato
  contiene README, licenza, gitignore e uno script, non dataset e array
  originali di Biondi. Il responsabile ha ispezionato parti dello script,
  che include simulazioni, analisi di figure e limiti sulla replica esatta.
  Nessuna esecuzione o accettazione delle sue conclusioni scientifiche.
- [Hassan Foreman, subsurface-sar-tomo](https://github.com/Hassanforeman/subsurface-sar-tomo)
  e [archivio Zenodo](https://zenodo.org/records/21065675): codice indipendente,
  non release degli autori. L'agente ha verificato l'archivio tramite API.
  Il relativo [HANDOFF](https://github.com/Hassanforeman/subsurface-sar-tomo/blob/main/HANDOFF.md)
  distingue il caso Cairo dal sito di Giza. Il titolo di una confutazione
  non prova che sia stata riprodotta la pipeline originaria sulle piramidi.

Questi progetti possono integrare un confronto tecnico futuro. Nessuno
viene usato qui come voto a favore o contro Biondi-Malanga.

## Pendenze documentali reali

1. [Allegati alle risposte ai revisori MDPI](https://www.mdpi.com/2072-4292/14/20/5231/review_report).
   L'indice pubblicamente indicizzato elenca piu' `Author Response.pdf`.
   L'accesso diretto oggi restituisce HTTP 429 via web e 403 via curl.
   Il testo indicizzato delle review e' leggibile, gli allegati non sono
   stati recuperati. Non si puo' affermare che non aggiungano dettagli.
2. [Giza. La citta svelata, editore Spazio Interiore](https://www.spaziointeriore.com/casaeditrice/catalogo/giza-la-citta-svelata/),
   pubblicato il 9 giugno 2026, ISBN 9791281798304. Non e' il precedente
   `Khnum-Khufu` gia' analizzato. La scheda editoriale e' stata verificata
   tramite indicizzazione; il testo integrale non e' stato letto.
   L'[indice pubblico](https://www.macrolibrarsi.it/libri/__giza-la-citta-svelata.php)
   segnala una parte tecnica di Biondi sul SAR. E' una pista pertinente,
   non la prova che contenga i parametri mancanti. Nessun acquisto effettuato.
   La [cartella stampa GruppoMacro](https://www.gruppomacro.com/download_all/giza-la-citta-svelata)
   e' stata controllata dall'agente in memoria: tre JPEG di copertina/quarta,
   non il capitolo tecnico.
3. Alcuni canali social ufficiali non sono accessibili senza blocchi o
   autenticazione. Non si dichiara controllata ogni conferenza o pubblicazione
   recente, ne' contenuti privati o non indicizzati.
4. [Galleria Second Sphinx del partner](https://archaeologicalrescue.org/secondsphinx/),
   datata 26 giugno 2026: l'agente ha contato 54 immagini e ne ha ispezionate
   due. Non costituisce una lettura completa delle slide; eventuali dettagli
   aggiuntivi nelle restanti immagini non sono stati esclusi.

## Cosa manca per il confronto originale

Serve almeno un esempio riferito a una figura specifica: identificativo
del prodotto SAR e versione, parametri effettivi di sotto-aperture e tracking,
intermedio complesso, operatore e scala di profondita, trasformazione nelle
coordinate del risultato e array finale confrontabile. Il codice privato
non e' obbligatorio se una specifica numerica completa e un esempio di
controllo permettono l'implementazione indipendente.

La prossima attivita utile, se autorizzata, sarebbe un audit ristretto degli
intermedi pubblicati da ResonarSat e delle rispettive rettifiche, non un'altra
ricerca a posteriori di frequenze che facciano comparire camere. Il nuovo libro
e gli allegati MDPI restano due possibili fonti originarie da acquisire lecitamente.

Trovare questi materiali non dimostra di poter vedere sotto la pietra;
non trovarne ancora una configurazione originale completa non dimostra
che sia impossibile. Gli esiti A2/B1 e i limiti della nostra replica restano
quelli delle rispettive relazioni, senza reinterpretazioni retroattive.

## Perimetro della ricerca

Responsabile: inventario locale, MDPI/review, HarmonicSAR, ArchaeoSAR,
verifica ResonarSat, relazione Luna, parti del codice Pastore, scheda editoriale.
Due agenti: repository/depositi e siti degli autori/partner/libro.
Ricerca mirata su GitHub, Zenodo, Figshare, OSF, Strathprints e ARPI Pisa,
per nomi degli autori, titolo del paper, dati/codice/parametri e brevetto.
I risultati dei motori sono piste: per i contenuti tecnici sono state
privilegiate le pagine dei rispettivi autori o distributori primari.
Nessuna conclusione di inesistenza universale; nessun nuovo test statistico.
