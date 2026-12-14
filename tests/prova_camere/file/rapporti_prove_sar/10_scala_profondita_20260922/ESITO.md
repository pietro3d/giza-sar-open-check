# Esito: da dove viene la scala della profondità

Protocollo sigillato PROTOCOLLO.md (sha256 4eb04b01..., 2026-09-22T21:28:15Z, hash inviato per email).
Dettagli: T1_ESITO.md, T2_T3_T4_FONTI.md (catalogo con citazioni letterali, redatto da un agente separato;
i valori chiave sono stati ricontrollati sui PDF originali prima di scrivere questo esito).

## Risultati

**T1.** Il test è registrato come NON SUPERATO al criterio di 1e-9. La causa è solo la pinv non troncata, che amplifica
arrotondamenti di 1e-12. La diagnosi, con fattori esatti, dà errore 0 in 400 casi su 400. L'invarianza è un'identità: con l'operatore
pubblicato, moltiplicare per s la lambda che entra in Kz produce la stessa immagine con l'asse z moltiplicato per s,
per qualunque Y, numero di canali, baseline e inversione.

**T2, verificato sui PDF originali.**
- arXiv 2208.00811 (Cheope): v circa 6000 m/s, f = 12500 Hz «set by us», lambda 0,48 m, delta 3,71 m.
- MDPI Remote Sensing 14, 5231, p. 16 (Cheope, versione pubblicata e poi ritirata): nel testo f = 12,500 Hz e A = 42,000 m,
  ma nel conto «6000/25,000 ≈ 0.24 m» e «2·84,000», delta 0,92 m. Nella stessa pagina convivono due scale che
  differiscono di un fattore 2.
- arXiv 2206.09200 (Vesuvio), p. 7: v circa 3500 km/h (972 m/s), f = 200 Hz «set by us», lambda 4,86 m, delta 36 m.
  Stessa formula, scala 10,1 volte quella di Cheope.
- Libro: f legata a 432 Hz e 4,32 Hz scelti perché «le cose andavano meglio». Malanga a Spoleto: 4000 m/s nel granito, «ammettiamo».

**T3.** Nelle equazioni 1-21 del paper v, f e lambda acustica non entrano nel calcolo di Y. Riserva: il libro
lega f allo scostamento master/slave senza formula; il paper non dice esplicitamente quale lambda stia in Kz
(la sola lambda definita nella sezione è quella acustica, usata per la risoluzione «set to calculate all the
experimental parts»). v non entra mai in Y.

**T4.** In nessuna fonte c'è una taratura di v o f con parametri fissati prima, né una misura di v dai dati.
A favore degli autori: al Vesuvio ci sono confronti visivi con SRTM, magnetotellurica e ipocentri INGV. Però
sono qualitativi, con parametri diversi da Cheope, e le risposte ai revisori non sono state recuperate.

## Conclusione secondo la regola fissata prima

Valgono le tre condizioni del protocollo: T1 è esatto (con la diagnosi dichiarata), in T3 Y non dipende da v, e T4 non trova
nessuna taratura indipendente. Quindi **nel metodo pubblicato la profondità in metri è una scala scelta dall'operatore**.
Le quote dichiarate si moltiplicano per qualunque fattore si scelga per v/f. Gli autori stessi usano valori
diversi, con un fattore 2 fra le due versioni del paper su Cheope e un fattore 10 fra Cheope e Vesuvio, senza una misura che li fissi.
La forma relativa lungo z viene dai dati.

Se in Kz si intende invece la lambda radar, la scala non dipende più da v/f ma da B «ortogonali» presi lungo la
stessa orbita, e la conclusione si sposta su come è definita B, che è anch'essa una scelta di elaborazione e non
una baseline trasversale misurata. Per chiuderla serve la risposta di Biondi (punto 4 e 5 delle domande di Codex).

## Cosa NON dice

Non dice che le strutture non esistano, né che il primo stadio non misuri nulla. Dice che i numeri in metri
lungo la profondità (per esempio i 648 m; le dimensioni orizzontali vengono dalla geometria dell'immagine
e non sono toccate da questo test) non sono misure finché gli autori non mostrano come fissano la scala su un
bersaglio di profondità nota, con i parametri decisi prima di guardare.
