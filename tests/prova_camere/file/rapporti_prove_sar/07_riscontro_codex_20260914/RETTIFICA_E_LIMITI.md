# Riscontro dell'audit Claude e rettifica dei nostri risultati

14 settembre 2026. Audit documentale e calcoli su array gia' archiviati.
Nessuna SLC aperta, nessun nuovo tracking radar, nessuna modifica ai protocolli
sigillati o ai file di Claude. Tutte le 17 impronte del suo manifest verificate.

## Rettifica principale: responsabilita' nostra

La critica alla pseudoinversa e' sostanziale e verificata. I nostri JSON
registravano gia' guadagni di rumore enormi e recuperi sintetici inadeguati.
Non avevamo quantificato quanto proprio i modi quasi nulli dominassero i
risultati poi presentati come favorevoli. Avremmo dovuto farlo prima di
attribuire interesse probatorio a deficit e allineamenti.

Ritiro il valore probatorio dei risultati favorevoli ottenuti con quei rami
pinv. Gli array e i rapporti numerici rimangono come storia dell'esperimento,
non come indizi affidabili di camere. Questo comprende i successivi test
di forma che usavano quegli stessi cubi; non serve dimostrare che ogni
singolo contorno sia indipendente da Y per riconoscere l'inadeguatezza della
misura. Non modifichiamo retroattivamente frequenze, offset o cutoff.

La proposta subpixel non e' piu' il prossimo esperimento consigliato:
affinerebbe un componente sintetico senza risolvere la validazione
dell'osservabile reale o del collegamento con la profondita'.

## Verifiche della pseudoinversa

Un lettore indipendente ha ricalcolato le SVD dei sei operatori, con
proiezione della Y archiviata sui modi e pesi inversi. Perimetro: primario,
diagnostico e incrocio raw6250 su entrambe le date, non tutti i candidati
dello screening del 5 settembre.

Base degli ingressi: `02_nostri_conti/cheope_calibrazione/controllo_positivo_20260912`.
Primario/diagnostico: `{date}/measurement/*_operator.npz` e
`{date}/tracking/tracking.npz`. Incrocio: risultati della diagnosi del 12 settembre.
Formula dell'inversa: `03_codice/cheope_calibrazione/capella_finale/inversion.py:103`.

| Ramo | Energia 1004 | Energia 0916 | Contributo dominante |
| --- | ---: | ---: | --- |
| Primario | 99,99715% | 99,97916% | 5 / 4 modi con s/smax sotto 1e-10 |
| Diagnostico demean6250 | 99,99067% | 99,99541% | Solo modo 7 |
| Incrocio raw6250 | 99,98923% | 99,99465% | Solo modo 7 |

Nel raw6250 della prima data il modo dominante non e' sotto 1e-10, ma
il guadagno inverso e' comunque circa 1,48e7. La sostanza della critica
non dipende da quella precisa soglia.

La sintesi di Claude va pero' precisata:

| GG diagnostico | 1004 | 0916 |
| --- | ---: | ---: |
| Solo profilo verticale del modo, senza Y | 1,348339 | 1,349458 |
| Solo modo dominante con coefficienti spaziali estratti da Y | 1,347740 | 1,181206 |
| Cubo completo | 1,352045 | 1,181120 |

La sola forma verticale non riproduce il risultato reale della seconda
data. Per la Sotterranea, core e anello hanno entrambi quota -51,8224 m:
il solo profilo verticale da' R=1, non 1,318659 / 1,392123. I coefficienti
spaziali derivati da Y contano. Questo NON salva quei contrasti come
rilevamenti: sono comunque estratti tramite modi quasi nulli amplificati.

Gli script di Claude non dimostrano direttamente che il solo profilo senza
Y produca esattamente l'asse a 150 gradi o tutte le scelte dello screening.
Inoltre la frase di AUDIT.md sezione 2.1 che attribuisce il massimo della
scansione di quota alla forma a U della pinv e' errata: quella scansione
era Fourier. La sua successiva tabella distingue invece correttamente i rami.

## Y, Fourier e rumore: limite delle conclusioni

Ricalcolati direttamente dalla Y e dai campioni GG archiviati:

| Quantita' | 1004 | 0916 |
| --- | ---: | ---: |
| RMS modulo Y, metri | 0,000712965843 | 0,000884055169 |
| Autocorrelazione reale mediana, lag 1 | -0,09240008 | -0,08156098 |
| Pendenza kz / (2*pi), Hz per metro | 0,053509218 | 0,043789100 |
| R2 di kz rispetto al tempo | 0,999996800 | 0,999998040 |

Correlazione GG fra date: 0,0458790 alla quota nominale; massimo 0,0988638
sulla matrice 394 x 394 di correlazioni su 3132 punti. Questi numeri di
Claude si riproducono. Non dimostrano da soli che Y sia esclusivamente
rumore o che qualsiasi informazione sulle cavita' sia assente.

Nel controllo 02 il nullo e' formato da 200 correlazioni singole, a quota
casuale comune, dopo permutazione iid dei punti. Non e' una distribuzione
del massimo di 394 x 394 confronti; inoltre la permutazione distrugge le
dipendenze spaziali fra campioni interpolati. Il confronto con 0,054
non e' quindi un test calibrato della significativita' di quel massimo.

Spettro mediamente piatto e modulo compatibile con Rayleigh sono indizi
di un osservabile dominato da fluttuazioni, non una identificazione
univoca del processo che le genera. Una vibrazione stocastica o una
componente debole possono coesistere con quelle statistiche. Mancata
corrispondenza pixel per pixel fra acquisizioni con vista diversa non e'
necessariamente mancata corrispondenza di una geometria interna.
La conclusione giustificata rimane: nessun segnale utile alle camere e'
stato dimostrato con questa catena; non che ogni segnale fisico sia escluso.

La quasi linearita' di kz e' reale, ma non un'identita' esatta: a z=140 m
il residuo massimo di fase rispetto alla retta e' 1,24659 / 0,77439 rad.
La riscalatura dell'asse al variare di f e' esatta per la somma Fourier a
Y fissata; non lo e' automaticamente per pinv su griglia finita e cutoff,
dove cambiano rango e pesi. Rimane non validato il legame fisico quota-Y.

## B1: la critica al rumore congelato non segue dal codice

`frontend_fisica_20260914/scene.py:124` assegna un valore di rumore a
ciascun bin spettrale. `imaging.py:38` sottrae il settore uscente e aggiunge
quello entrante; `capella_pfa/dense.py` applica la maschera del look.
Il campo e' condiviso sui bin comuni di una singola acquisizione, ma i
look non sono immagini identiche.

Per maschere differenti W1 e W2, la differenza del rumore nei look e'
`IFFT((W1-W2)*n)`: non e' identicamente zero. Rigenerare tutto il rumore
indipendentemente per ciascun look non rappresenterebbe correttamente il
riuso dei medesimi campioni della stessa acquisizione.

Controesempio eseguito sia dal lettore sia da me: fixture gia' presente in
`frontend_fisica_20260914/test_imaging.py`, `SoftwareMetadata`,
`software_specification`, `software_case(moving=False)`, `stream_looks`.
I primi due dei nove look statici non sono identici: differenza relativa
complessa 0,4554725255; differenza relativa dei moduli 0,2859283473.
E' una geometria inventata di test software, NON una misura sui casi
scientifici B1 o sulla piramide.

Quindi gli zero shift non sono garantiti dalla sola persistenza per bin.
Resta valido il limite sostanziale del nostro B1: alto SNR, scena semplice,
forte sovrapposizione e quantizzazione non qualificano il falso allarme
reale o la sensibilita' alle vibrazioni di Giza. Nessun recupero di
frequenza sintetica e' una localizzazione di camera. La banda molto bassa
non e' stata provata, ma non e' dimostrato che sia l'unico regime utile.

## Vesuvio: correzione documentale da passare a Claude

L'audit, sezione 6, riduce le validazioni citate al primo stadio.
Il paper Vesuvio ha anche una sezione 4.3 di confronto tomografico con
magnetotellurica e localizzazioni sismiche. Non abbiamo validato quei
confronti sugli array originali, ma non vanno cancellati dall'inventario.
Dettagli in `02_nostri_conti/cheope_calibrazione/ricerca_online_20260914/VESUVIO_LACUNE.md`.
Neppure si puo' stabilire che allegati o capitoli non ancora letti non
possano contenere una derivazione: il limite riguarda le fonti esaminate.

## Gate a banda divisa: proposta interessante, non ancora decisiva

Non eseguito. Non approvato implicitamente da questa verifica. Prima di
un'esecuzione sostanziale occorre mostrare e approvare un protocollo rivisto.

- La divisione della banda modifica risoluzione e risposta degli scatterer.
  L'indipendenza dello speckle vale sotto ipotesi di scattering distribuito;
  un punto dominante puo' comportarsi diversamente. Non e' automatico che
  il tracking debba recuperare la stessa Y nelle due bande.
- Serve un controllo positivo del gate, con moto noto e sensibilita'
  dichiarata dopo la divisione della banda. Senza potenza verificata, un
  negativo puo' dipendere dal test stesso.
- La soglia 0,13 non e' genericamente tre deviazioni della correlazione
  complessa. Nel caso ideale di 512 campioni gaussiani complessi propri iid,
  centrati, `P(|rho|>0.13)=(1-0.13^2)^510=0.0001678127723`.
  Questo caso ideale NON calibra automaticamente gli shift reali sovrapposti.
- Accoppiamenti fra patch distanti 20 m possono condividere moto o disturbi
  globali, oppure avere SNR differenti. Occorre definire un nullo pertinente,
  aggregazione spaziale, trattamento dei due tracker e casi degeneri.
- Un successo indicherebbe una componente comune, non necessariamente
  una vibrazione e tanto meno una cavita'. Un fallimento puo' motivare
  l'arresto pragmatico di questa catena nel regime di sensibilita' testato,
  non dimostrare che nessuna informazione sia presente nei dati SAR.

Riferimento primario controllato per il comportamento interbanda:
[Derauw, Orban e Barbier, 2010](https://doi.org/10.1080/01431160903329356).
La sua coerenza interferometrica non e' la statistica di tracking proposta:
qui serve a motivare la cautela sulle ipotesi degli scatterer, non a
fornire una validazione gia' fatta del nuovo gate.

## Decisione

Ritirati gli indizi favorevoli pinv e la priorita' della proposta subpixel.
Conservati risultati, protocolli e audit per tracciabilita'. Non e' stata
dimostrata la localizzazione di camere, ne' una replica esatta degli autori.
Nessuna promessa di un altro tentativo risolutivo. Prima di un eventuale
gate occorre correggerne sensibilita', statistica e portata dell'arresto.
