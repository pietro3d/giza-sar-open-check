# Risultato sulle camere di Cheope

> Ultimo esito del 5 settembre: completata la serie full-range intera sulle
> due date, con inversore primario senza sottrazione della media e tre
> diagnostici. Re/Regina non riconosciute in modo discriminante e ripetibile.
> GG/Sotterranea inconcludenti per copertura; Big Void soltanto regionale.
> Vedere [relazione finale e limiti](capella_finale/RELAZIONE.md) e
> [sei figure blu-rosso](capella_finale/figure/). Il testo sotto e storico.

> Continuazione successiva dello stesso 5 settembre: e stata provata anche
> la firma scura del modulo indicata nelle fonti e completato il controllo
> SLC a larghezza completa. Il risultato precedente sotto resta storico.
> Vedere [continuazione e nuove figure](CONTINUAZIONE_FIRMA_E_RANGE.md).

5 settembre 2026. Abbiamo fatto un passo reale nel trattamento del segnale,
ma **non abbiamo validato le camere ne trovato gli otto pozzi**. La prova
Capella e stata portata fino al confronto fra due acquisizioni, senza
riaccordare la seconda e senza tornare al rendering 3D.

## Il risultato favorevole

Un punto sintetico con movimento radiale equivalente di 1 mm a 5 Hz attraversa
la nuova catena PFA -> immagini complesse -> tracking dell'ampiezza. La ricerca
libera ritrova 5.00 Hz per entrambi i segni candidati della convenzione radar,
anche con la precisione numerica usata sul reale. Il punto fermo non produce
quel massimo. Le finestre sono lunghe 16.43 s: quindi era troppo forte dire
che una finestra lunga avrebbe necessariamente cancellato la periodicita.

Il risultato riguarda un punto artificiale isolato, senza fondo reale.
L'uscita azimutale e circa 73 micrometri di shift apparente, NON il millimetro
fisico introdotto. Non dimostra che stiamo misurando il moto della roccia
o che da quel moto si ricavi una camera. Dati, figure e limiti sono in
[`capella_punto/RAPPORTO.md`](capella_punto/RAPPORTO.md).

## L'accordatura sui dati veri

Sono state elaborate le Capella del 4 ottobre e 16 settembre 2024: 513 finestre
per acquisizione e segno, 512 coppie, 2501 patch regolari per coppia.
Si conservano shift firmati; il modulo viene preso dopo l'inversione.
Non e la vecchia catena che trasformava direttamente il modulo intermedio.

Il fit usa solo i box nominali di Re e Regina: 9 frequenze, 31 offset globali,
nessuno spostamento indipendente per camera. Due interpretazioni di Kz e
due segni restano separati. Il passo grafico di quota 0.25 m, scelto dalla
banda del modello prima dell'inversione reale, non e risoluzione dimostrata.
I parametri completi sono nel [file di configurazione](../../03_codice/cheope_calibrazione/capella_integrazione/calibration_config.json);
non sono stati cambiati dopo aver visto i risultati.

Il numero riportato sotto e il rapporto fra potenza media ricostruita nel
box e nel guscio circostante. Un valore 1 significa nessuna preferenza media
del box; non e una probabilita, un SNR sismico o una misura della densita.

| Variante | Re, fit 1004 | Regina, fit 1004 | Re, 0916 senza nuovo fit | Regina, 0916 senza nuovo fit |
|---|---:|---:|---:|---:|
| Elevazionale, segno+ |1.363|1.450|0.881|1.126|
| Elevazionale, segno- |1.054|1.299|1.131|1.677|
| Norma baseline, segno+ |1.335|1.443|0.757|1.050|
| Norma baseline, segno- |1.420|1.537|0.915|1.170|

In tutte le varianti, coppie di box traslate producono un punteggio congiunto
maggiore della coppia Re/Regina. Ogni controllo ha ricevuto le stesse prove
e conserva nella seconda scena la PROPRIA accordatura della prima, non quella
dei bersagli veri. Nessuna variante supera lo screening prefissato.
Le zone traslate non sono certificate vuote e questa classifica non e un p-value.

La forma attesa delle cavita non e stata derivata da un modello elastodinamico:
questo e un test dichiarato di preferenza nei volumi noti, non una dimostrazione
che ogni possibile firma di pareti, bordi o deficit di segnale sia stata esclusa.
Le camere sono gia state viste in precedenti esplorazioni: il confronto e
congelato internamente, non retroattivamente cieco.

I valori di HAE scelti dal fit sono 81 m, 81 m, 91 m e 79 m rispettivamente:
**non sono misure della quota del basamento**. Quella quota e il raccordo
geodetico indipendente restano insufficientemente determinati.
La discrepanza geometrica della Regina non e stata corretta per inseguire
un massimo radar. Fonti e coordinate: [`geometria_v2/RAPPORTO.md`](geometria_v2/RAPPORTO.md).

## Perche un picco non basta

Anche il punto artificiale oscillante, senza cavita nel modello che lo genera,
produce massimi nell'asse trasformato dell'inversore. Nel controllo con la
norma della baseline, passare da 12500 a 25000 Hz sposta un massimo da circa -78
a -39 m. Non sono profondita misurate: il punto non ha un geotag di quota
certificato e il controllo usa SCP, tempi nominali e griglia 1 m, diversi da
P0, tempi medi e griglia 0.25 m del confronto reale. Dimostra che un massimo
del nostro inversore non implica, da solo, una struttura interna.
[`Audit del punto`](capella_punto/audit_inversione/RAPPORTO.md).

L'estrazione densa coincide con IFFT dirette della stessa strip entro la
precisione complex64; questo controlla il calcolo accelerato. Allargare
invece la strip 1004 da 1024 a 2048 colonne cambia gli shift delle tre coppie
esaminate del 7.69-11.62% RMS, secondo asse e segno. La somiglianza visiva
delle immagini non certifica la stabilita dei micromovimenti. Il guardcheck
completo delle due date e conservato in `capella_pfa/*_guard2048/`, con
[rapporto dedicato](capella_pfa/RAPPORTO_DENSO_E_GUARDIE.md).
Sulla 0916 le variazioni sono 5.23-6.53%. Sono confronti sulle tre coppie
prefissate, non una dimostrazione di convergenza a strip infinita; non e
stata ripetuta l'intera accordatura con la guardia piu larga.

Ulteriori limiti: finestre sovrapposte al 99.805%, trasferimento del tracker
non uguale a medie lineari, segno vendor condizionale, osservabili complessi
non dimostrati come fasori acustici. La rimozione della media annulla la
colonna di quota zero di A; li non esiste sensibilita per costruzione.
L'inversore elevazionale lascia quasi tutto il segnale non spiegato.
Quello con la norma della baseline ha piu modi numerici, non per questo
un legame dimostrato con la propagazione dentro la piramide.

## La migliore obiezione a nostro sfavore

Un ingegnere dalla parte degli autori puo obiettare: "State provando una
vostra lettura dell'operatore su altre acquisizioni, non il nostro programma;
un inverso acustico non coincide necessariamente con la TomoSAR geometrica".
L'obiezione regge: il piccolo baseline elevazionale e l'insuccesso di questa
variante non escludono ogni possibile inverso acustico. Anche il 2*pi aggiuntivo,
il tempo nell'equazione 22 e la formazione di Y non sono specificati univocamente.
[`Limiti dell'interpretazione`](inversione_pubblica/ADDENDUM_LIMITI_INTERPRETAZIONE.md).

Questo pero non rende valide le loro immagini per esclusione. Per sostenerle
occorre un operatore fisico e numerico verificabile che distingua cavita,
superficie e artefatti, con parametri congelati e bersagli esclusi dal fit.
Sorgenti ambientali o una ipotesi fotone-fonone non forniscono da sole quel legame.

**Conclusione:** e riuscito un controllo favorevole del primo stadio;
non e riuscita una validazione delle camere con le varianti provate.
Non abbiamo riprodotto il programma privato di Biondi e Malanga e non possiamo
presentare questo come la sua confutazione definitiva. Ma non c'e una base
validata per estendere il risultato agli otto pozzi di 648 m sotto Chefren.
La ricerca profonda e rimasta ferma al criterio di arresto, non e stata
riempita di colonne artificiali o presentata come una scoperta.

## Materiali riproducibili

- `capella_integrazione/{1004,0916}/sign_{plus,minus}/`: tracking, cubi complessi,
  tutte le metriche, scelte e controlli, con input e hash dei sorgenti.
- `capella_integrazione/figure/`: sezioni reali del modello in blu-giallo-rosso,
  con riferimenti noti tratteggiati; non immagini di camere autonomamente rilevate.
- `capella_integrazione/figure/lineare/`: gli stessi campi su scala cromatica
  lineare, per leggibilita; scelta grafica successiva, non usata nel fit.
- `capella_integrazione/VERIFICA_FINALE.json`: verifica indipendente di integrita
  e ricalcoli, non certificato fisico. I controlli software e i limiti sono
  documentati anche nel README del corrispondente ramo di codice.

La verifica finale ha controllato 162 file e 306 confronti di hash, inclusi
i due SLC originali, ricalcolato 100 shift reali, 72 profili campione con una
soluzione ridge indipendente, tutte le selezioni e le 1481 frequenze del
controllo puntiforme. Non sono emerse discrepanze aritmetiche. Sono passati
anche i 25 test del ramo di integrazione. Il guardcheck resta un controllo
aggiuntivo separato, non incluso in quei 306 confronti.

[Apri le sezioni blu, variante grafica +](capella_integrazione/figure/lineare/SEZIONE_los_perpendicular_baseline_norm_plus_LINEARE.png).
I rettangoli sono riferimenti noti, non camere individuate dal radar.
