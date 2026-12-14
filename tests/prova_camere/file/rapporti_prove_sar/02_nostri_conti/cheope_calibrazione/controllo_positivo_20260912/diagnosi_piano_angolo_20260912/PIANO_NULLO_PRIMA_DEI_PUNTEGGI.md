# Il piano nullo, prima di qualsiasi punteggio nuovo

12 settembre 2026. Audit geometrico pubblicato prima del nuovo ramo raw6250,
della forma e dello scan angolare. Nessuna nuova intensita letta per questo
documento. Root e audit indipendente hanno ricalcolato gli stessi risultati.

## Difetto dell'operatore, non struttura della piramide

Il piano z_inversa=0 e creato dal demean: la colonna di steering a quella
quota e costante e la sottrazione della media la annulla. Con l'offset
ereditato -24 m, corrisponde a z_Petrie=24 m, HAE condizionale 75 m.
Il ramo raw non impone questo piano nullo. E un sospetto prioritario da
controllare, non una possibile camera o una proprieta misurata della pietra.

L'annullamento esatto non dimostra che l'intero modulo ricostruito sia una
funzione monotona della distanza dal piano. Vicinanza geometrica significa
possibile confondimento, non attribuzione causale quantitativa del contrasto.
Questa attribuzione richiede il confronto fra gli operatori, non soltanto
le distanze o un'immagine blu.

## Interni e anelli: entrambe le date

Le distanze sono identiche sulle date 1004 e 0916, perche offset e frame
verticale sono gli stessi. La proiezione laterale radar cambia, la quota
qui confrontata no. Unita: metri; n indica punti di quadratura, NON misure
statisticamente indipendenti.

| Supporto | n | Minimo | Mediana | Media | Massimo |
|---|---:|---:|---:|---:|---:|
| GG interno | 60 | 3.151866 | 12.501842 | 12.501842 | 21.851818 |
| GG anello | 3072 | 0.187257 | 12.228090 | 13.729800 | 38.212143 |
| Sotterranea interno | 6 | 51.822400 | 51.822400 | 51.822400 | 51.822400 |
| Sotterranea anello | 120 | 51.822400 | 51.822400 | 51.822400 | 51.822400 |

GG: nessun punto interno entro 2 m dal piano, contro 250/3072 nell'anello.
La media interna e minore, ma la mediana e maggiore e l'anello si avvicina
molto di piu al piano: le distribuzioni cumulative si incrociano.
F_interno-F_anello va da -0.174869792 a +0.220963542. Non e quindi vero
che gli interni siano sistematicamente piu vicini. Usare soltanto la media
per sostenerlo nasconderebbe la distribuzione effettiva.

Sotterranea: tutti i punti interni e dell'anello sono alla STESSA quota.
Un campo dipendente soltanto da z darebbe rapporto 1. La sola vicinanza
al piano non puo spiegare qui il deficit. Questo non esclude effetti
laterali del demean, dell'inversa o della Y di superficie.

Controfattuali geometrici, NON fit ai dati: su GG, M=abs(z_inversa) darebbe
R=1.098222202; M=z_inversa^2 darebbe R=1.543270351. Su Sotterranea entrambi
danno 1. La distribuzione delle quote puo dunque creare un deficit GG senza
camere, ma questi esempi non spiegano quantitativamente le misure reali.

## Sonde di forma: piano vicino e attraversamenti dichiarati

Ogni gruppo GG comprende 60 segmenti e 180 occorrenze di punti.
Valori uguali sulle due date:

| Gruppo | Distanza minima m | Media m | Segmenti che toccano/attraversano |
|---|---:|---:|---:|
| 4 m asse | 1.380974 | 12.501842 | 0/60 |
| 4 m trasversale orizzontale | 3.151866 | 12.501842 | 0/60 |
| 4 m trasversale obliqua | 0.434768 | 12.506673 | 1/60 |
| 8 m asse | 0.389918 | 12.506174 | 1/60 |
| 8 m trasversale orizzontale | 3.151866 | 12.501842 | 0/60 |
| 8 m trasversale obliqua | **0.071415** | 12.671066 | **9/60** |

Per Sotterranea tutte le sonde normali e tangenziali sono a 51.8224 m;
nessun attraversamento. La forma non usa un nuovo anello: gli anelli del
vecchio deficit sono quelli pubblicati sopra, mentre confronta direzioni
prefissate. Non si confondono i due tipi di riferimento.

Un puro fondo M=g(z) non puo da solo superare il criterio completo GG:
la trasversale orizzontale ha curvatura nulla, e il suo contrasto rispetto
all'asse e non positivo oppure indeterminato. In Sotterranea tutte le
differenze sarebbero nulle. Il piano puo alterare componenti della forma
e combinarsi con struttura laterale, ma non equivale automaticamente a
un test di forma positivo.

## Quanti punti restano e cosa consentono, prima dell'esecuzione

La forma Sotterranea approvata usa **7 centri: 3 est, 2 sud e 2 nord**.
Le sonde hanno 42 occorrenze ma soltanto **35 coordinate distinte**, di cui
7 centri condivisi e 28 estremi. I contributi effettivi alle energie sono
soltanto 2 o 3 per tratto. Le spaziature dei centri (circa 1.43..1.60 m)
sono inferiori ai supporti di tracking, circa 4..5 m nelle coordinate radar.
Non sono misure indipendenti o una risoluzione sul terreno certificata.

La statistica e calcolabile e descrive un confronto locale definito, ma
**questa numerosita non consente una significativita statistica autonoma,
una potenza di rilevamento o il riconoscimento dell'intera camera**.
La numerosita effettiva indipendente non e verificabile senza covarianza
e risposta spaziale pertinenti. Non viene stimata dal numero di voxel.
Questo limite precede il risultato, favorevole o sfavorevole.

## Dati completi e ordine delle operazioni

[GEOMETRIA_PIANO_NULLO.json](GEOMETRIA_PIANO_NULLO.json) contiene le due
date, ogni nucleo/anello, ciascun gruppo fisso, ciascun gruppo dei 72 angoli
proposti, distanze separate per estremo/centro, quantili, conteggi entro
soglie geometriche prefissate, attraversamenti e CDF complete. Gli angoli
opposti rappresentano lo stesso asse e non sono repliche indipendenti.

SHA-256 del file geometrico:
`64110327094ea950ddac332621f773561450e8841711c7c0e374a12d38988212`.
Questa impronta identifica l'audit pubblicato, non sostituisce i sigilli
separati dei successivi punteggi. Il Big Void resta fermo.
