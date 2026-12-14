# Esito Della Prova Fourier

5 settembre 2026. Calcolo completato sulle due acquisizioni Capella.
La sostituzione della pseudoinversa con la focalizzazione Fourier,
sullo stesso segnale complesso, non ha prodotto un riconoscimento
discriminante e ripetibile di Re e Regina. Non e una replica esatta
del software degli autori, ne una prova dell'assenza delle camere o dei pozzi.

## Cosa E Stato Calcolato

La prova applica direttamente:

```text
h[j,p] = sum_i Y[i,p] * exp(-i*Kz[i]*z[j]) / N
N = 512
Y = shift_range_m + i*shift_azimuth_m
```

E una somma Fourier discreta non uniforme, cioe A^H Y/N, senza SVD,
pseudoinversa, ridge, sottrazione della media temporale o modulo anticipato.
La rappresentazione colorata usa abs(h) soltanto dopo il calcolo complesso.
Su una griglia DFT uniforme la somma coincide con FFT/N: questo controllo
e stato eseguito, non assunto. I Kz reali non sono stati ricampionati
arbitrariamente per forzarli dentro una FFT uniforme.

Sono state inoltre calcolate quattro FFT ordinarie della Y, una per ramo,
salvate in `FFT_INDICE.npz`. L'asse e cicli per indice di coppia, non metri
o Hz fisici. La trasformazione inversa restituisce Y con errore relativo
massimo 3.04e-16, prima della memorizzazione complex64. Questo non misura
una profondita. Le coppie di sottoaperture restano fortemente sovrapposte.

Per isolare la differenza dell'inversore abbiamo conservato i quattro
tracking precedenti, due date e due segni PFA; stessa geometria, stessi
Kz, catalogo, frequenze, offset e controlli. Sono completi 88 cubi:
2 date x 2 segni x 2 geometrie x 11 frequenze. Non abbiamo aperto nuove
scene o rifatto il tracking, ne elaborato Umbra in questa prova.

Protocollo congelato prima delle nuove intensita alle 17:20:32 UTC,
SHA256 `d4b9c9d9a196deac3e49a17314e7976786b45a283388d56df7e416dbbabf1640`.
Questi dati erano gia stati esplorati in altri esperimenti: non e una
validazione integralmente cieca. Codice e protocollo precedenti sono intatti.

## Risultato Sulle Camere

Ogni coppia vera o traslata ha potuto scegliere frequenza, offset di quota,
geometria e segno sulla prima data. Sulla seconda sono rimaste tutte le
scelte della prima, senza riaccordatura. Il punteggio e il minore dei due
rapporti fra modulo medio circostante e interno alla camera. Un rapporto
maggiore di 1 significa interno piu scuro; non certifica un vuoto.

| Acquisizione | Rapporto Re | Rapporto Regina | Controlli migliori | Criterio superato |
|---|---:|---:|---:|---|
| 4 ottobre 2024, accordatura | 1.253464 | 1.225780 | 20/24 | No |
| 16 settembre 2024, parametri bloccati | 1.110967 | 0.943481 | 9/24 | No |

Le camere hanno copertura interna e circostante completa. La prima data
non raggiunge il contrasto prefissato 2 e perde contro la maggior parte
delle posizioni spostate. Sulla seconda la Regina e persino piu luminosa,
non piu scura, del suo riferimento circostante. I controlli si sovrappongono
e non sono certificati privi di cavita: 20/24 o 9/24 non sono p-value.

La scelta risultante e f=4.32 Hz, offset=+14 m, segno PFA -1 e geometria
`los_perpendicular_baseline_norm`. Il basamento 89 m HAE e condizionale,
non una misura topografica. Le altre dieci frequenze erano incluse nel
confronto; 4.32 non e stata imposta dopo aver visto le immagini.

Questa scelta ha un limite decisivo nel nostro modello: la risposta a un
punto resta sopra meta potenza sull'intero intervallo z=-80..140 m.
L'intervallo e troncato dalla griglia, quindi non assegniamo una larghezza
esatta. Non e una risposta capace di separare stanze di pochi metri.
Questo riguarda il nostro uso di 4.32 nel Kz, non dimostra che ogni valore
citato nel libro abbia quel medesimo ruolo nell'elaborazione originale.

## Immagini E Portata Della Prova

- [Sezioni senza contorni](figure/SENZA_RIFERIMENTI.png).
- [Le stesse sezioni con Re e Regina indicate](figure/CON_RIFERIMENTI.png).
- [Valori numerici delle sezioni](figure/SEZIONI.npz).
- [Selezioni e riepilogo del runner](SUMMARY.json).

Sezione E=5 m, scala P99 della prima data mantenuta sulla seconda,
nessun filtro aggiunto. I contorni bianchi sono la geometria nota,
non camere trovate dal radar. Il blu indica modulo basso, non aria.
Entrambe le figure sono state ispezionate dal coordinatore.

Fourier e effettivamente dichiarata da Malanga, Biondi e dal libro.
Questa prova affronta quindi una differenza concreta della nostra catena,
non un parametro che gli autori avrebbero omesso. Tuttavia la Y utilizzata
resta il nostro impacchettamento degli shift: non abbiamo dimostrato che
coincida con i campioni dell'oscillatore Eq.20. Aggiungere ora coseni,
seni e smorzamento arbitrari cambierebbe anche l'ingresso e non isolerebbe
piu l'effetto dell'inversore. Non lo abbiamo fatto.

Restano inoltre il significato del t stampato nel kernel, le convenzioni
di fase, la selezione delle celle a singolo scattering e soprattutto
il collegamento fisico tra la vibrazione superficiale e la cavita.
La nostra mancata rilevazione non chiude queste questioni e non rende
automaticamente falso il loro risultato. Il solo cambio a Fourier,
nelle condizioni dichiarate, non ha pero risolto il problema delle camere.
I pozzi a 648 m non sono stati cercati in questa prova su Cheope.

## Verifiche

I 19 test del codice principale e i 20 test degli auditor sono passati;
log in `TEST_ROOT.txt`, `TEST_AUDIT_ROOT.txt` e `TEST_EVALUATION_AUDIT_ROOT.txt`.
E stato ripetuto anche il comando completo: controlli geometrici
ricalcolati, hash e checkpoint accettati, stessi risultati e nessuna
sovrascrittura dei cubi o delle figure. Il picco RSS del primo run e
329502720 byte, circa 314 MiB; nuovi output circa 1.4 GiB.

Gli audit indipendenti sono completati:

- [Audit numerico](diagnostics/AUDIT_NUMERICO.json): 88 cubi, 1848 valori
  complessi ricalcolati con somme trigonometriche scalari, 48 coefficienti
  delle quattro FFT e 254 hash. Errori massimi normalizzati alla media
  di abs(Y): 3.99e-9 e 2.13e-9, sotto la tolleranza prefissata 2e-6.
- [Audit di selezioni e figure](diagnostics/VERIFICA_EVALUATION.json):
  200 selezioni di ramo, 50 selezioni di famiglia, 48 contrasti ricalcolati
  e 148 hash. Errore assoluto massimo dei contrasti 1.65e-14.
  Controllati 202 punti delle sezioni, compresi i mancanti coerenti:
  massimo errore finito 4.93e-18. P99 completo e scala comune corretti.

Questi audit verificano l'aritmetica e la provenienza, non la fisica
delle cavita. I colori di ogni singolo pixel PNG non sono stati
ricalcolati indipendentemente; sono stati verificati dati, scala e hash,
e le immagini sono state ispezionate. Gli auditor non sono test ciechi
di scoperta archeologica.

`SUMMARY.json` conserva la ricevuta originaria del runner, con il flag
degli audit allora pendenti. Il completamento successivo e registrato in
[`VERIFICA_COMPLETAMENTO.json`](VERIFICA_COMPLETAMENTO.json), senza
riscrivere la storia del calcolo. Il limite di riavvio del solo auditor
delle selezioni e documentato in [`diagnostics/LIMITI.md`](diagnostics/LIMITI.md);
non riguarda il riavvio del runner SAR o i risultati verificati.
