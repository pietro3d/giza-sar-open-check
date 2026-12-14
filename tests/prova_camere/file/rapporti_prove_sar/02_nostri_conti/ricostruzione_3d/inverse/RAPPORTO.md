# Inversione volumetrica di un esperimento acustico sintetico

Questo modulo riceve le tracce ai ricevitori, la posizione della sorgente,
la velocita del mezzo e i tempi. Non apre il file che descrive la geometria
della cavita. Non usa le coordinate del bersaglio per costruire griglia,
filtri, pesi o tempi di migrazione. I massimi nella tabella sono uscite del
metodo inverso; il confronto con la geometria effettiva e lasciato al controllo
esterno, dopo il salvataggio delle uscite.

## Che cosa viene ricostruito

Ogni voxel candidato definisce il percorso sorgente-voxel-ricevitore e il tempo
`t_picco_sorgente + (d_sorgente + d_ricevitore)/c`. In quel tempo si interpola
la traccia analitica (trasformata di Hilbert) e si sommano coerentemente i ritorni.
Si assume polarizzazione longitudinale lungo il raggio candidato. Con dati
vettoriali si usa il prodotto scalare con quel raggio; per ogni LOS si usa il
peso `q = LOS dot polarizzazione`. Il denominatore e la somma dei quadrati dei
pesi: una correzione geometrica least-squares, identica per segnale e controllo
null. Non e una normalizzazione al massimo dell'immagine.
Le geometrie con sensibilita LOS bassa amplificano il rumore; il confronto con
null appaiati conserva questo effetto. Si escludono i voxel per cui meno del
90% dei ricevitori ha il tempo
previsto dentro la registrazione. Il denominatore usa tutti i ricevitori del
gruppo, senza gonfiare i voxel con copertura parziale.

Il volume e il modulo di questa somma, in m/s equivalenti alla sorgente originale.
Un massimo indica coerenza con un tempo di diffusione. Non identifica da solo
pareti, superfici chiuse, dimensioni esatte o una forma architettonica.
Non viene applicata compensazione empirica di profondita o spreading geometrico.

## Il ponte con la fase radar

La lunghezza d'onda e 0.031228381 m, ricavata dalla portante
nei metadati Capella. Le due direzioni LOS sono simulate simultanee a 40 gradi
dalla verticale e con orientazioni orizzontali opposte. Z cresce verso il basso;
le LOS sono orientate nel verso di aumento del range. Non sono i due passaggi
Capella del dossier, separati da giorni e con eccitazione non controllata.

Per ogni ricevitore si costruiscono due echi coerenti unitari:
`echo = exp(-i*4*pi*u_LOS/lambda)`, uno del mezzo con perturbazione e uno del
riferimento omogeneo. Si aggiungono rumori complessi indipendenti ai due echi.
La fase del prodotto `echo_target * conjugate(echo_reference)` fornisce il moto
differenziale dopo unwrap. Il moto e filtrato con Butterworth ordine
4, applicazione avanti/indietro senza ritardo nominale,
taglio 75 Hz, quindi derivato numericamente nel tempo.
La prova a banda limitata usa 10 Hz.
Non si usa la frequenza osservata della cavita per stimare il segnale.

Questo e un ricevitore di fase ideale: riflettori isolati e persistenti,
geometria nota, assenza di speckle, atmosfera, autofocus e migrazione di range.
Non e una focalizzazione SAR, SPOT o un'inversione PFA. I tempi provengono dal
calcolo acustico, non dagli impulsi Capella reali. Anche la sottrazione perfetta
del mezzo omogeneo e una condizione favorevole non disponibile su Giza.

## Confronti fissati prima del risultato

La griglia copre x/y da -400 a 400 m e z da 40 a 1000 m, passo 16 m.
Le prove includono vettore ideale, LOS singola, LOS doppia, due sottoinsiemi
disgiunti di ricevitori (indici multipli di tre esclusi dal gruppo train),
rumore a 40/80 dB per ritorno, banda limitata e un controllo senza cavita.
Il gruppo holdout non determina filtri, griglia o soglie.
E un controllo spaziale entro lo stesso campo, non una replica fisica indipendente.
L'interfaccia CLI permette di elaborare nuovi dataset con la medesima griglia,
velocita, filtri e regole; il bersaglio non viene fornito all'inversore.

| Caso | Massimo x,y,z (m) | Score massimo (m/s) | Rapporto con riferimento comune |
| --- | --- | ---: | ---: |
| vector_ideal | (48, -48, 616) | 4.67348e-11 | 0.9938 |
| single_los_ideal | (32, -48, 616) | 4.67496e-11 | 0.9941 |
| dual_los_ideal | (48, -48, 616) | 4.70272e-11 | 1 |
| dual_los_train | (48, -48, 616) | 4.72036e-11 | 1.004 |
| dual_los_holdout | (48, -48, 616) | 4.66746e-11 | 0.9925 |
| dual_los_noise40 | (208, 304, 40) | 0.00115776 | 2.462e+07 |
| dual_los_noise80 | (208, 304, 40) | 1.15689e-05 | 2.46e+05 |
| dual_los_lowpass10hz | (48, -64, 616) | 2.58249e-12 | 0.05491 |
| dual_los_gain1000_noise40 | (208, 304, 40) | 1.15776e-06 | 2.462e+04 |
| null_ideal | (0, 0, 40) | 6.90522e-27 | 1.468e-16 |
| null_noise40 | (144, 16, 56) | 0.00127247 | 2.706e+07 |
| null_noise80 | (144, 16, 56) | 1.27501e-05 | 2.711e+05 |
| null_gain1000_noise40 | (144, 16, 56) | 1.27247e-06 | 2.706e+04 |
| dual_los_gain1e6_noise40 | (208, 304, 40) | 1.15778e-09 | 24.62 |
| null_gain1e6_noise40 | (144, 16, 56) | 1.27239e-09 | 27.06 |
| dual_los_gain1e8_noise40 | (48, -32, 616) | 4.93426e-11 | 1.049 |
| null_gain1e8_noise40 | (128, 16, 72) | 1.38597e-11 | 0.2947 |

Il riferimento comune per tutte le visualizzazioni e `dual_los_ideal`.
I null conservano la propria ampiezza assoluta. Una mappa di rumore che supera
quel riferimento resta visibile come fallimento, senza una riscalatura autonoma.

## Ampiezza e rumore

Le ampiezze del forward vengono conservate. La prova favorevole con sorgente
moltiplicata per 1000 e indicata nel nome e nei
metadati. Dopo la misura il suo score viene diviso per quel fattore noto, per
confrontarlo nelle unita della sorgente originale. Cio migliora condizionalmente
il rapporto segnale/rumore: non e una misura del moto effettivo di Giza.
Lo sweep aggiuntivo prefissato usa fattori [1000000.0, 100000000.0]
sempre con SNR 40 dB e null appaiati. Nel modello lineare l'energia richiesta
scala con il quadrato del fattore: gain 1e8 significa energia 1e16 volte maggiore.
Queste sorgenti non sono dichiarate realistiche. Si registra anche l'eventuale
superamento di pi nel passo temporale di fase: in tal caso la lettura tramite
unwrap puo diventare ambigua, anche se un massimo colorato continua ad apparire.

Lo SNR e riferito all'eco complesso unitario prima della differenza di fase,
non al segnale acustico o al satellite sul terreno. Il rumore equivalente di
spostamento per piccoli errori di fase e `lambda/(4*pi*sqrt(SNR))` per il
rapporto di due echi con uguale SNR indipendente. Le diagnostiche registrano
ampiezza immessa, errore, fase massima e intervallo di campionamento.

Il mezzo forward ha c=6000 m/s e
rho=2700 kg/m3; la sorgente nota ha
frequenza 30 Hz. Il piano dei
ricevitori e interno a un continuo acustico, non una superficie libera.
Mancano onde S, conversioni, fratture, attenuazione reale e terreno eterogeneo.
Una localizzazione riuscita dimostra una possibilita entro queste condizioni;
non convalida le immagini o i parametri geofisici attribuiti a Giza.

## Riproduzione e file

Eseguire `python tests.py`, poi `python run_inverse.py` con il venv del dossier.
`volumi.npz` contiene assi x/y/z e volumi [Z,Y,X]; `metriche.json` riporta massimi
e diagnostiche; `manifest.json` descrive etichette/unita/riferimento;
`hashes.json` registra input e uscite. Il codice apre solo i nomi NPZ dichiarati,
i metadati radar e la propria configurazione.
