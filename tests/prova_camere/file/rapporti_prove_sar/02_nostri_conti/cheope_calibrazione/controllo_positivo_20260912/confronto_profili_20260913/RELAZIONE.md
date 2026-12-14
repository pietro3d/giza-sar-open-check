# Due profili sui dati reali: preferenza gaussiana, origine irrisolta

13 settembre 2026. Confronto nuovo completato e verificato indipendentemente.
Nessun parametro radar, inversa, quota o bersaglio modificato. Nessun download.

## Risposta in breve

Il risultato favorevole precedente non cade. Nel diagnostico raw a
6250 Hz, la **gaussiana descrive meglio i dati su entrambe le date**
rispetto al profilo razionale storico, con il confronto fissato prima
dei nuovi punteggi. Il suo massimo resta a 150 gradi su entrambe le date.

Pero **anche il profilo razionale si allinea alla Galleria**: massimo
150 gradi nella scena 1004 e 155 nella 0916, entrambi entro i 5 gradi
dall'asse Petrie atteso, 153.722249 gradi. L'angolo da solo non distingue
i due profili. Il controllo non dimostra che sia tutto fondo, ma non
identifica neppure aria o pareti interne.

Il contributo gaussiano resta quello gia misurato: 0.225082% e 0.055612%
del residuo dopo il fondo quadratico. Nessuna soglia aggiunta per scartarlo,
nessuna interpretazione di queste percentuali come probabilita di cavita.

**Non abbiamo ancora visto fisicamente la Grande Galleria. Il confronto
non valida Biondi-Malanga, non dimostra equivalenza con il loro software
e non dice nulla sui pozzi a 648 metri. Il Big Void resta fermo.**

## Tutti i sei confronti

F indica la quota del residuo dopo Q spiegata dal profilo: non energia
SAR, non certezza e non quota di aria. Ogni profilo puo avere il massimo
a un angolo diverso; entrambe le curve complete sono pubblicate.

| Ramo | Scena | Massimo G | Massimo R | F_G massimo (%) | F_R massimo (%) | Profilo preferito |
|---|---|---:|---:|---:|---:|---|
| Primario raw 10511.205 Hz | 1004 | 5 | 5 | 0.980119 | 0.813077 | Gaussiano |
| Primario raw 10511.205 Hz | 0916 | 145 | 145 | 0.408338 | 0.227474 | Gaussiano |
| Diagnostico demean 6250 Hz | 1004 | 140 | 140 | 0.432148 | 0.110945 | Gaussiano |
| Diagnostico demean 6250 Hz | 0916 | 90 | 85 | 1.004909 | 1.645732 | Razionale |
| Diagnostico raw 6250 Hz | 1004 | 150 | 150 | 0.225082 | 0.204018 | Gaussiano |
| Diagnostico raw 6250 Hz | 0916 | 150 | 155 | 0.055612 | 0.019977 | Gaussiano |

Nel raw6250 la differenza max(F_G)-max(F_R) e 0.0002106394 nella 1004
e 0.0003563501 nella 0916. Sono differenze numeriche positive, ben oltre
la fascia di parita 1e-12 fissata prima, NON una significativita fisica.

Nella scena 0916, anche confrontando i profili allo STESSO angolo di
150 gradi, F_G=0.0005561226 e F_R=0.0001721232. Il vantaggio non viene
costruito confrontando soltanto massimi ad angoli diversi. La tabella
e il JSON mantengono comunque il massimo razionale a 155 gradi.

Il primario preferisce anch'esso la gaussiana sulle due date, ma i suoi
assi restano fuori dal margine Petrie. Preferire un profilo gaussiano
non equivale quindi nemmeno a centrare l'inclinazione attesa in tutti
i rami. Il primario non viene sostituito dal diagnostico favorevole.

[Grafico dei sei casi](CONFRONTO_SEI_CASI.png), stessa scala per tutti,
senza normalizzare ogni curva al proprio massimo.
[Tabella](RIEPILOGO_SEI_CASI.csv) e [curve complete](CURVE_COMPLETE.csv).

## Quanto si somigliano i profili e che cosa manca

Le correlazioni firmate dei template, dopo campionamento e rimozione di
Q, sono 0.984510 per G150/R150 nella scena 1004 e 0.948452 per G150/R155
nella 0916. Sono somiglianze fra MODELLI, non una correlazione fra immagine
e cavita vera. Le matrici complete 36x36 sono salvate nelle due banche NPZ.
Non sono state trasformate in p-value o soglie di rilevamento.

Entrambi i profili sono lisci, infiniti lungo l'asse e gia centrati sulla
geometria nota della GG. La gaussiana non e un modello fisico di aria e
il razionale non e un modello fisico certificato di roccia piena. Il suo
ruolo e verificare la sensibilita alla forma del profilo scelto, senza
inventare un negativo geologico o riaprire le 25 traslazioni.

La differenza di larghezza e stata dichiarata PRIMA dei nuovi fit.
Con le scale ereditate 1.1/4.4 m, i ricalcoli danno:

| Direzione trasversale | FWHM gaussiana (m) | FWHM razionale (m) |
|---|---:|---:|
| Orizzontale | 1.831620145 | 2.2 |
| Obliqua | 7.326480578 | 8.8 |

Il rapporto e 1/sqrt(ln(2))=1.201122409. Si e mantenuto il razionale
storico esatto, non si e cercata una larghezza migliore. Il confronto
non separa quindi forma e larghezza a FWHM identica. La curvatura
centrale e invece comune; costante e termine quadratico q sono assorbiti
dalla Q campionata, mentre i termini successivi differiscono.

I dati e il risultato gaussiano erano gia stati esaminati. Questa e
una rianalisi dichiarata sullo stesso campione usato per i fit, non una
nuova conferma cieca. Due date con la stessa geometria e impostazione
non forniscono automaticamente probabilita statisticamente indipendenti.

## Integrita e verifica

[Protocollo integrale](PROTOCOLLO.md), [specifica](PROTOCOLLO.json) e
[sigillo](SIGILLO.json) precedono tutti i nuovi punteggi razionali.

SHA-256 della specifica:

`ab8cf2e271caa7a780cccbd98458771dcaf0986f8e88ed83a1cdbf9bf1d49bb1`

Sigillo: 2026-09-13 13:38:57.465749 UTC. Avvio: 13:39:22.315423 UTC.
Entrambe le banche e le correlazioni geometriche erano salvate alle
13:39:23.651243 UTC, prima di caricare i vettori delle osservazioni.
Completamento: 13:39:24.579508 UTC.

86 test superati prima dell'esecuzione, di cui 20 nuovi. Sono state
riusate tutte le 39.960 occorrenze di sonde per caso, con i duplicati
e i pesi originali. I sei fit gaussiani coincidono con quelli precedenti;
nessun allineamento favorevole e stato cancellato o riscritto.

L'[audit indipendente](AUDIT_INDIPENDENTE.json) supera 419 controlli:
formula razionale ricalcolata come 2+q/(1+q), otto vertici, entrambe le
banche, 12 fit QR, coefficienti, correlazioni e tutte le decisioni.
Scarti massimi: curve 3.19e-16 assoluto; coefficienti 2.23e-14 relativo
al riferimento indipendente; correlazioni 1.42e-14 assoluto;
interpolazione razionale 1.78e-15 assoluto. Sotto le soglie prefissate.
Nessuna divergenza di massimi, allineamenti o preferenze numeriche.

L'audit eredita i vertici nativi dalla banca gia controllata; non ha
rifatto la georeferenziazione PFA. Sono stati letti soltanto i vettori
reali archiviati, non cubi nuovi, SLC, Y o inverse. La verifica e
aritmetica, non una certificazione del modello di propagazione.

## Stato operativo

Il confronto prefissato e concluso. La gaussiana mantiene una preferenza
numerica ripetuta nel ramo favorevole, ma l'attribuzione a una cavita
resta irrisolta. Aggiungere altri profili fino a ottenere il vincitore
desiderato non risolverebbe quel problema.

Non sono stati interrogati Big Void, corridoio nord, Sotterranea o pozzi.
Il raccordo metrico del corridoio nord resta mancante. Nessuna nuvola 3D
di cavita rilevate viene prodotta da questi punteggi.
