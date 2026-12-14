# Bersagli noti e limiti geometrici del modello diretto

6 settembre 2026. Inventario delle fonti gia locali, senza aprire o elaborare
nuovi dati radar. Questa nota non e una ricerca bibliografica esaustiva degli
aggiornamenti successivi alle fonti archiviate e non dichiara nuove cavita.

## Perimetro

Interpretiamo provvisoriamente il "corridoio" richiesto come **North Face
Corridor (NFC)**, dietro lo Chevron della faccia nord. La Grande Galleria e
un bersaglio diverso. Questa assunzione serve all'inventario, non autorizza
a sostituire silenziosamente un bersaglio nell'eventuale test quantitativo.

Il primo benchmark della nuova fase riguarda la risposta armonica dei
modelli Re/Regina gia costruiti. La geometria di una camera inserita nella
mesh e un ingresso noto: visualizzarla o calcolarne le vibrazioni non e
ritrovarla nel SAR. Nessuna nuvola di punti di cavita viene prodotta qui.

## Geometrie disponibili

| Bersaglio | Vincoli utilizzabili | Cosa non e acquisito |
|---|---|---|
| Re | Geometria nominale di pareti, pavimento e soffitto da Petrie; mesh gia disponibile | Raccordo topografico moderno completo e modello reale di giunti, camere di scarico e materiali circostanti |
| Regina | Sagoma nominale con tetto a capanna e riferimenti da Petrie; mesh gia disponibile | Riconciliazione della discrepanza di 0.21590 m tra riferimenti storici; pavimento irregolare e contorno moderno completo |
| Big Void | Lunghezza minima 30 m; localizzazioni muografiche sopra la Grande Galleria | Contorno chiuso, sezione metrica completa, orientamento unico, volume e raccordo topografico verificato |
| NFC | Dimensioni, posizione e inclinazione di un cuboide equivalente nel riferimento locale Chevron | Raccordo metrico verificato Chevron-Petrie-ECEF, quota ellissoidale dello Chevron e mesh reale del corridoio |

I riferimenti Re/Regina e le incertezze sono in
[geometria_v2/RAPPORTO.md](../geometria_v2/RAPPORTO.md) e
[targets.json](../geometria_v2/targets.json). Le sagome effettivamente usate
nel modello elastico sono in
[elasticita_cavita/GEOMETRIA.json](../elasticita_cavita/GEOMETRIA.json).
Sono approssimazioni geometriche dichiarate, non nuovi rilievi.

### Big Void: regione, non stanza dalla forma nota

La fonte primaria del 2017 descrive una o piu strutture sopra la Grande
Galleria, lunghe almeno 30 m, lasciando aperte forme orizzontali o inclinate.
La Fig. 2g-i pubblica quattro triangolazioni per fasce angolari: non sono
quattro cavita indipendenti, ne gli estremi di un volume di aria.
[Morishima et al., Nature 2017](https://doi.org/10.1038/nature24647).

La digitizzazione gia archiviata applica un raccordo **grafico condizionale**
alla figura pubblicata. Fornisce quattro riferimenti approssimativi vicino
all'asse della Grande Galleria: N circa 3.5, 15, 24.5 e 31 m; quote circa
64, 66, 63 e 58.5 m sul pavimento storico esterno. I decimali e le tolleranze
di digitizzazione sono in [holdout_geometria/targets.json](../holdout_geometria/targets.json),
insieme ai pixel originali e ai campi nulli per volume, mesh e raccordo
topografico. Non occorre ridigitizzare o scegliere una diversa sagoma
guardando i risultati SAR.

Si possono simulare famiglie geometriche dichiaratamente ipotetiche per
uno studio di sensibilita. Non si puo chiamare una di queste la vera mesh
del Big Void, ne usare la stessa regione per accordare la profondita e
successivamente validarla. Per ora il confronto legittimo resta regionale,
con la stessa procedura applicata anche a regioni alternative.

### NFC: geometria locale piu precisa, raccordo ancora aperto

La Tabella 1 del lavoro 2023 riporta due analisi indipendenti. Le loro
incertezze sono riportate come pubblicate, senza convertirle arbitrariamente
in intervalli al 95% o mediare parametri con sistematiche non note.

| Parametro | Nagoya | CEA |
|---|---:|---:|
| Larghezza, m | 2.02 +/- 0.06 | 1.87 +/- 0.11 |
| Altezza, m | 2.18 +/- 0.17 | 1.86 +/- 0.12 |
| Lunghezza, m | 9.06 +/- 0.07 | 9.23 +/- 0.48 |
| Distanza estremita nord dal riferimento, m | 0.84 +/- 0.05 | 0.45 +/- 0.22 |
| Fondo sopra riferimento locale, m | 0.72 +/- 0.13 | 1.34 +/- 0.53 |

Il riferimento verticale e l'incrocio inferiore delle travi dello Chevron,
non il pavimento della piramide. I circa 20 m sul suolo non sono una quota
HAE. Tabella 1 usa X positivo verso sud, mentre la Fig. 3 usa x verso nord.
La nota della tabella riferisce lo shift E/O al corridoio discendente;
i Methods definiscono l'origine al centro E/O dello Chevron e il testo
descrive gli assi come coincidenti. Questa relazione non deve diventare
un raccordo esterno misurato al centimetro senza il rilievo originale.
[Procureur et al., Nature Communications 2023, Tabella 1 e Methods](https://www.nature.com/articles/s41467-023-36351-0).

La fonte descrive un modello 3D acquisito da Cairo University, HIP ed
Emissive, contenente Chevron e corridoi, convertito anche in GDML per le
simulazioni. Il modello di riferimento quindi esiste presso gli autori;
non abbiamo acquisito qui il relativo file, il suo datum e la trasformazione
al nostro frame. Il cuboide muografico e una parametrizzazione equivalente,
non il rilievo esatto di pareti e copertura. Non e corretto affermare che
le dimensioni del NFC manchino del tutto.

I testi primari riletti sono
[nfc_2023.txt](../holdout_geometria/fonti/nfc_2023.txt), pagine 3 e 11,
e [bigvoid_arxiv_v2.txt](../holdout_geometria/fonti/bigvoid_arxiv_v2.txt),
testo e Fig. 2; quest'ultimo e il manoscritto degli autori, non la versione
editoriale finale. La digitizzazione Big Void usa invece la
[figura finale dell'editore archiviata](../holdout_geometria/fonti/bigvoid_nature_fig2.jpg).
La provenienza completa e in
[holdout_geometria/RAPPORTO.md](../holdout_geometria/RAPPORTO.md).

## Separare simulazione, discriminazione e localizzazione

1. **Sensibilita numerica attuale.** Confrontare la risposta osservabile di
   piramidi con e senza Re/Regina, variando materiale, eccitazione e
   smorzamento entro scenari espliciti. Un residuo diverso da zero non
   dimostra che il satellite lo misuri o che una camera sia localizzabile.
2. **Discriminazione su misure reali.** Prima del fit fissare osservabile,
   rumore, parametri ammessi, controlli e metrica. Confrontare i modelli con
   e senza camere dando alle alternative la stessa liberta sui parametri
   incerti. Prevedere i campioni esclusi dal fit; non giudicare soltanto
   la somiglianza di immagini. Camere in posizione nota sono un confronto
   di ipotesi localizzate, non una ricerca cieca della posizione.
3. **Localizzazione.** Se la discriminazione regge, effettuare una ricerca
   su posizioni candidate prefissate e controlli geometrici comparabili,
   senza maschere che impongano la posizione vera. Correggere per il numero
   di posizioni/configurazioni provate e riportare anche i falsi positivi.
   Nei test sintetici separare mesh e scenari di generazione da quelli di
   ricostruzione, evitando un successo dovuto alla stessa discretizzazione.

Il NFC e un candidato a controllo spaziale successivo a Re/Regina, **dopo**
il raccordo esterno e dopo una previsione della sensibilita al suo volume.
Va confrontato anche con un modello delle sole strutture esterne dello
Chevron: forte scattering esterno non equivale a rilevamento del corridoio.
Le dimensioni trasversali di circa 2 m sono inoltre inferiori al supporto
di circa 4 m del vecchio tracking; quel limite non va trasferito senza
calcolo alla nuova catena, ma non puo essere ignorato nel riuso dei dati.

Il Big Void rimane un controllo regionale secondario: non sostituisce una
prova metrica su geometria nota. La Grande Galleria puo essere un controllo
ulteriore con geometria nominale, ma il core conservativo gia archiviato
non e una mesh dell'intera galleria. Non lo si deve svuotare nella piramide
come se tutti gli spazi circostanti fossero pieni.

Entrambe le date Capella sono gia state esplorate nelle fasi precedenti.
Escluderne una da un nuovo fit e utile, ma non rende retroattivamente cieca
la ricerca. Una conferma forte richiede un protocollo congelato seguito
da dati realmente non usati per scegliere il metodo; sottoaperture
sovrapposte della stessa acquisizione non sono repliche indipendenti.

## Decisioni conservate

- Non aggiungere ora una mesh certa del Big Void o del NFC inventando i
  parametri mancanti; eventuali scenari devono essere chiamati scenari.
- Conservare separati i risultati del forward, il confronto con misure SAR
  e l'eventuale localizzazione. La prima figura non anticipa la terza prova.
- Non estrapolare un possibile successo su camere interne ai pozzi di
  648 m: cambiano dominio fisico, materiale, sorgenti e verifica necessaria.
- Prima di una nuvola di punti ricostruita, servono informazione spaziale
  identificabile nei dati, incertezza e risoluzione misurate sul test.

Verifica di questa nota: confronto delle misure NFC con la Tabella 1
nel testo primario archiviato e dei vincoli Big Void con il manoscritto
degli autori e il catalogo della figura finale; nessun nuovo numero
geometrico stimato, nessun test radar eseguito da questo sottolavoro.
