# Bozza da approvare: Big Void e corridoio nord

Stato: BOZZA, NON APPROVATA, NON SIGILLATA, NON ESEGUITA.
Preparata il 12 settembre 2026 usando documenti e geometrie, senza aprire
intensita, mappe o punteggi SAR dei nuovi bersagli. Non modifica gli archivi
del 5 settembre. L'estensione GG/Sotterranea e un lavoro distinto.

## Domanda e limiti prima del risultato

La domanda e se il ramo radar primario gia scelto su Re/Regina produca un
deficit regionale del modulo nelle posizioni indicate da misure indipendenti,
con lo stesso criterio sulle acquisizioni del 4 ottobre e 16 settembre 2024.
Il deficit deve essere misurato, non riconosciuto a occhio in un'immagine blu.

Un eventuale successo e un controllo positivo operativo di questa
implementazione e di questa firma. NON dimostra l'equivalenza con il software
di Biondi e Malanga, la causa fisica della firma, una ricostruzione delle
pareti, oppure gli otto pozzi a 648 m sotto Chefren. Queste limitazioni
devono essere scritte anche nella conclusione principale, non in una nota.

Le due date non sono due prove statisticamente indipendenti: condividono
geometria, bersagli e possibili contributi persistenti della superficie.
Le immagini e i confronti regionali del precedente progetto erano gia stati
visti. Il nuovo criterio puo essere fissato prima dei nuovi punteggi, ma
l'intero progetto non diventa retroattivamente un esperimento cieco.

## Elaborazione intoccabile

| Ruolo | Caso | Segno | Baseline | Frequenza Hz | Offset m |
|---|---|---:|---|---:|---:|
| Primario | raw_pinv | -1 | los_perpendicular_baseline_norm | 10511.205190671428 | -24 |
| Diagnostico | demean_pinv | -1 | slant_plane_elevation | 6250 | -24 |

Restano invariati anche definizione complessa di Y, sottoaperture, tracking,
filtri, taper, rcond, proiezione PFA, passo e dominio delle quote. Il
protocollo originale ha H0_ref=75 m, quote -80..140 m a passo 0.25 m,
rcond=1e-12, velocita del modello 6000 m/s e orientamento nord 0 gradi.
L'offset si applica una sola volta: z_inv=z_Petrie-24 m con H0_ref=75 m,
equivalente al riferimento condizionale H0=51 m. Non e una quota rilevata.

L'unica estensione numerica consentita e quella del supporto spaziale
necessario per campionare le geometrie prefissate. Si devono preservare
griglia e ricetta sulle zone sovrapposte, oppure dichiarare e verificare
prima dei punteggi l'eventuale impossibilita tecnica. Non si seleziona una
nuova frequenza, una traslazione, una quota o un ramo vincente.

Il diagnostico viene sempre pubblicato separatamente. Non puo sostituire
il primario se quest'ultimo non supera il criterio. Per il diagnostico si
registra l'intersezione dei supporti con il piano nullo introdotto dalla
sottrazione della media.

## Statistica e anello di riferimento

Si mantiene la firma storica, senza invertirla dopo aver visto le immagini:

```text
C = media di abs(h) sul supporto interno prefissato
S = media di abs(h) sul supporto di riferimento prefissato
R = S / C
```

R>1 significa interno piu scuro del riferimento. "Accendersi" significa
quindi che cresce R, non che cresce il modulo dentro la cavita. Non si
passa a potenza, contrasto di bordo, massimi locali o inversione dei colori.
Si riportano C, S, R e numero/copertura dei campioni, non soltanto R.

La shell non e certificata come pietra piena. Nel modello LOCALE assunto,
se una cavita ignota rende piu scura soltanto la shell, S diminuisce mentre
C resta fisso: R diminuisce e il rilevamento diventa piu difficile. In
questo caso il limite e conservativo per un successo; un mancato contrasto
non dimostra che il bersaglio noto non esista o che nessun metodo possa
vederlo. Non si riapre il test delle 25 traslazioni come prova di assenza.

Questa direzione del bias e condizionale, non una proprieta dimostrata della
catena SAR. Tracking, contributi coerenti, lobi laterali e inversione possono
far dipendere anche C da strutture esterne. L'operatore complesso seguito
dal modulo non garantisce monotonia rispetto alla presenza di una cavita.
Per esempio, h_core=1 e una perturbazione coerente delta_h_core=-0.5
portano il suo modulo a 0.5: con S=1 il rapporto passa da 1 a 2 senza che
si sia modificato il bersaglio. E un controesempio algebrico alla monotonia
universale, non la prova che questo accada nei dati di Cheope.

Pertanto un risultato positivo resta un contrasto misurato e ripetibile
nonostante il possibile mascheramento LOCALE della shell; non e, per questo
solo motivo, una prova causale della cavita. Un risultato sotto soglia viene
denominato "contrasto positivo non ottenuto; interpretazione fisica
inconcludente", non "cavita assente" o "metodo degli autori confutato".

## Criterio numerico proposto, prima delle mappe

La soglia proposta e R>=2 su ENTRAMBE le date nel ramo primario. Riprende
la soglia euristica di contrasto del protocollo storico, ma NON le condizioni
sui ranghi delle 25 traslazioni. Applicarla ai nuovi bersagli e una proposta
da approvare, non un criterio gia pubblicato da Morishima o Procureur.
Non corrisponde a significativita statistica o probabilita di errore nota.

Si richiedono copertura del supporto interno 100%, copertura del riferimento
almeno 99%, medie finite e strettamente positive. I campioni mancanti restano
mancanti, non sono zeri o valori interpolati fuori dominio. Se una copertura
fallisce, R e null e l'esito e inconcludente per copertura. La decisione non
si ottiene scartando la data sfavorevole o abbassando la soglia.

R>1 su entrambe le date ma R<2 in almeno una viene riportato come deficit
direzionale ripetibile sotto la soglia proposta, non cancellato ne chiamato
superamento. Un successo di un solo bersaglio non equivale al successo
dell'intera serie. Tutti i risultati ammissibili vengono pubblicati.

## Big Void: regione analitica, non volume d'aria

Fonte primaria: Fig. 2g-i finale di Morishima et al. 2017; le quattro fasce
angolari descrivono localizzazioni della stessa anomalia, non quattro camere.
La fonte non fornisce un inviluppo 3D chiuso e statisticamente calibrato.
Il catalogo locale conserva gli intervalli N e z, ma l'intervallo E affidabile
e il raccordo topografico moderno sono nulli.

La proposta e un test REGIONALE BIDIMENSIONALE nel piano N-z, con la
stessa media E prefissata dal precedente confronto. Il termine corretto e
"regione analitica derivata dalle localizzazioni muografiche", non
"volume d'aria dichiarato dalla muografia".

Si definisce U come UNIONE dei quattro rettangoli N-z costruiti dagli
intervalli `conditional_localization_intervals_m` gia archiviati in
`holdout_geometria/targets.json`. Riempire quei rettangoli serve soltanto
a fissare un insieme di interrogazione: NON significa che la fonte misuri
tutti quei punti come aria o dia quei rettangoli come intervalli congiunti
di confidenza. Le sovrapposizioni contano una volta sola. Non si aggiunge
l'inviluppo convesso tra rettangoli e non si seleziona la singola fascia
che produce il rapporto migliore.

I quattro intervalli, arrotondati QUI solo per leggibilita, sono:

| Fascia | N minimo/massimo m | z minimo/massimo m |
|---|---|---|
| 0 | -3.604120 / 10.651772 | 57.964030 / 70.842409 |
| 1 | 7.473321 / 22.671974 | 59.619436 / 73.207274 |
| 2 | 17.372311 / 31.392513 | 57.018084 / 69.423490 |
| 3 | 24.207328 / 37.520459 | 53.470787 / 63.747814 |

L'implementazione futura deve leggere i decimali originali dal catalogo,
non ricopiare questi arrotondamenti. Tolleranze di lettura e sensibilita
grafica +/-1 m sono gia comprese negli intervalli: non si sommano di nuovo
e non vengono ribattezzate incertezze topografiche misurate.

L'anello proposto e 2<d(N,z,U)<=8 m con distanza euclidea in N-z dall'UNIONE,
non un'unione di quattro anelli sovrapposti. Si usa lo stesso supporto E
per U e per l'anello: 20 centri uniformi da -14 a 24 m, ottenuti da
E=-15..25 m a passo 2 m. Questi 40 m NON sono lo spessore del Big Void ne
la sua incertezza E. Non si prende il minimo o il massimo lungo E.

Griglia proposta N,z: centri (2k+1,2j+1) m nel frame Petrie, con k,j interi,
inclusi quando soddisfano il predicato del supporto. Tutti i punti E,N,z
ammissibili pesano uguale. I supporti e l'anello vengono salvati prima dei
risultati. Passo 2 m significa quadratura numerica, non risoluzione radar.
Il rapporto confronta la stessa proiezione regionale sui due insiemi.

Prima del sigillo bisogna verificare geometricamente che nessun campione
usato come riferimento cada fuori dal corpo della piramide; applicare
esclusioni delle strutture note e margini geometrici gia congelati, salvando
anche il numero di punti esclusi. Le esclusioni non certificano la parte
rimanente come piena. Una nuova maschera non puo essere decisa dai colori.

La georeferenziazione resta il raccordo grafico condizionale gia archiviato:
E=7.25678-W_fig, N=-2.63779+N_fig, z=21.19376+z_fig. Non si sposta dopo il
risultato. Anche un superamento sara percio "compatibilita regionale
condizionale ripetibile", non localizzazione topografica certificata.
L'utente deve approvare esplicitamente questo significato del supporto.

## Corridoio nord: prerequisito geometrico ancora mancante

La Tabella 1 di Procureur et al. 2023 fornisce dimensioni e riferimenti
locali. Proposta: usare il fit Nagoya come geometria nominale primaria,
stabilita PRIMA delle intensita, e il fit CEA soltanto come confronto
geometrico separato senza sceglierne poi il migliore. Nagoya riporta
W=2.02 m, H=2.18 m, L=9.06 m, X_sud=0.84 m, Y_ovest=0.03 m,
Z_fondo=0.72 m e pendenza -0.3 gradi. La forma cuboide e un modello
muografico, non una mesh endoscopica delle pareti.

NON e ancora disponibile qui una trasformazione metrica verificata tra
il riferimento del Chevron e il frame Petrie/ECEF. Inoltre la didascalia
della Tabella 1 riferisce lo shift E-O al corridoio discendente, mentre
il modello Nagoya definisce l'origine al centro E-O del Chevron. La
corrispondenza dei riferimenti va documentata, non presunta esatta.

Finche questo raccordo manca, lo stato del test NFC e
`non_eseguibile_geometria_non_registrata`, NON mancato rilevamento.
La frase "circa 20 m da terra" non colma il datum. Un disegno o un
pixel sulla faccia della piramide non sostituiscono automaticamente un
rilievo o una trasformazione con incertezza dichiarata.

Una volta ottenuto il raccordo indipendente, il protocollo da sigillare
dovra contenere matrice/traslazione/datum, segni dei sette parametri,
interpretazione della pendenza, vertici nominali, campionamento del core,
anello 2..8 m fuori dall'involucro completo e maschere. Non vengono qui
inventate coordinate globali per rendere fittiziamente eseguibile la bozza.
La vicinanza alla faccia nord rende obbligatorio escludere l'aria ESTERNA
dal riferimento: non va scambiata per pietra o per cavita ignota interna.
Se la shell interna residua non e utilizzabile, si dichiara il limite;
non si allarga o sposta dopo aver osservato la mappa.

## Cosa significa non vedere il corridoio, deciso prima

Risoluzione e rilevabilita non sono la stessa cosa. Una sezione di circa
2 m inferiore al supporto di tracking di circa 4 m non autorizza da sola
a dichiarare il corridoio invisibile; puo restare una firma aggregata.
D'altro canto campioni o immagini a 0.25 m non risolvono pareti a 0.25 m.

Prima delle intensita NFC occorre registrare, sulle due date e senza
accordatura, una diagnostica della risposta spaziale dell'operatore
ereditato. Deve distinguere il supporto laterale del tracking, la PSF
dell'inversione e la trasformazione nel frame E,N,z; la sola matrice
A_dagger*A verticale non certifica una PSF 3D del procedimento completo.
Il test sintetico puo validare un operatore nel proprio modello, non
calibrare la risposta fisica di una cavita reale.

Per l'eventuale diagnostica sintetica, si devono salvare prima dei dati
SAR le posizioni di prova dedotte dalla geometria, l'ingresso, il dominio,
i livelli di rumore eventualmente assunti, il codice e le condizioni di
arresto. Si riportano PSF e lobi laterali senza scegliere la sezione piu
favorevole. Una larghezza FWHM dell'intensita della PSF puo essere usata
come descrittore convenzionale, non come confine fisico assoluto.

Le etichette consentite, fissate prima del punteggio reale, sono:

- `geometria_non_registrata`: nessun test locale interpretabile, nessuna
  conclusione sulla rilevabilita.
- `copertura_insufficiente`: geometria registrata ma supporti non coperti;
  nessun rapporto sostituito con zero.
- `dettaglio_trasversale_non_risolto_nel_modello`: una PSF completa verificata
  ha FWHM trasversale maggiore della dimensione nominale corrispondente;
  non si promette la separazione delle pareti e NON si deduce automaticamente
  che un contrasto aggregato sia impossibile.
- `risoluzione_non_caratterizzata`: non e disponibile una PSF pertinente
  e verificata; il semplice valore 4 m non diventa una PSF 3D misurata.
- `contrasto_positivo_ottenuto`: geometria/copertura ammissibili e criterio
  R>=2 superato sulle due date dal primario; registrare a parte la risoluzione.
- `contrasto_non_ottenuto_sensibilita_fisica_indeterminata`: il criterio
  non e superato e manca una calibrazione indipendente cavita->Y con rumore
  e accoppiamento pertinenti. Il dato non distingue metodo insufficiente,
  firma troppo debole, mascheramento della shell o limiti di risoluzione.

Le etichette di risoluzione e di contrasto sono campi separati, non alternative
che consentano di nascondere un rapporto sfavorevole. Una classificazione
forte "avrebbe dovuto rilevarlo ma non lo rileva" richiederebbe una misura
indipendente della sensibilita fisica, non una simulazione creata dalla
stessa matrice dell'inversa. Questa calibrazione non e nei documenti letti.
Non verra inventata una soglia assoluta in metri per aggirare il problema.

## Approvazione, sigillo e pubblicazione

Questa bozza non autorizza ancora l'esecuzione Big Void/NFC. Per il Big
Void occorre approvare supporto analitico, significato condizionale, anello
e soglia; per NFC occorre anche risolvere i prerequisiti geometrici e
completare la diagnostica proposta senza usare intensita del bersaglio.

Prima dei nuovi risultati si deve salvare un pacchetto separato contenente
protocollo definitivo, geometrie e punti, maschere, parametri, codice,
identificatori e hash degli ingressi. Si calcola SHA-256 di ogni file e
del manifest; si comunica all'utente l'impronta prima dell'esecuzione.
SHA-256 verifica l'identita dei byte: da solo non e un timestamp esterno
ne dimostra che nessuno abbia visto dati precedenti. Ordine delle operazioni
e log devono restare verificabili. Qualsiasi correzione richiede errata
versionata prima di esaminare punteggi nuovi, mai sostituzione silenziosa.

L'esito finale deve mostrare per bersaglio, ramo e data coperture, C, S, R,
decisione operativa e limiti. Un risultato favorevole viene dichiarato
favorevole con lo stesso criterio; uno sfavorevole viene pubblicato senza
trasformarlo in negazione delle cavita o confutazione del software privato.
