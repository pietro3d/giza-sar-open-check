# Nuovo Controllo Sui Dati Radar Reali

7 settembre 2026. Calcolo completato: 408 casi. Questa fase migliora e mette
alla prova l'estrattore del segnale, NON localizza cavita e NON e una replica
esatta del programma di Biondi e Malanga.

## Risultato In Parole Semplici

Ora recuperiamo un piccolo movimento noto aggiunto artificialmente alle
tracce radar reali gia estratte, se l'eco aggiunto e abbastanza forte. E un
progresso nel controllo del fit, non un'iniezione nei campioni CPHD seguita
dalla riestrazione dell'intera catena. Ma sui segnali originali, senza aggiunte,
nessuno dei dodici casi esaminati supera la verifica predittiva prefissata.
Non abbiamo quindi identificato una vibrazione fisica della piramide da
usare per ricostruire Re, Regina, Big Void, corridoio o pozzi.

Il risultato non significa che la piramide non vibri o che non contenga
camere. Significa che QUESTO osservabile e QUESTO modello non separano ancora
un movimento affidabile dai contributi del ritorno radar reale. L'assenza di
un superamento non e una misura del limite massimo di vibrazione possibile.

## Cosa Abbiamo Effettivamente Fatto

Usati i due CPHD Umbra gia locali: 7 e 8 febbraio 2023, non acquisizioni2026.
Durate valide 1.261982 e 1.173834 secondi: circa 2.90 e 2.70 cicli a2.3Hz.
La frequenza2.3Hz guida lo scenario di prova, ma non e stata imposta al fit:
ricerca tra1.5 e3.5Hz, senza usare coordinate delle camere. I dati non sono
nuovi o interamente ciechi: erano stati esplorati nelle fasi precedenti.

Sei punti scelti dalla sola magnitudine SICD0207: un massimo in ciascuno dei
quattro quadranti della base nominale e due esterni. Gli stessi punti ECEF
sono mantenuti per0208, senza nuova selezione. Sono coordinate sul piano
focale radar, NON riflettori fisici certificati sulla superficie. L'esterno
non viene dichiarato privo di cavita.

Nuovo filtro diretto dei campioni RF complessi, senza l'interpolazione range
che introduceva fase spuria nel vecchio controllo. Differenze geometriche
bistatiche stabili anche per perturbazioni micrometriche. LOW/HIGH sono due
metabande RF disgiunte; FULL e solo la loro combinazione, non un terzo test.
Gruppi disgiunti di64 impulsi, modello mediato sui campioni effettivi.

Frequenza e ampiezza scelte sul primo60% della sola banda LOW; nella HIGH
si adattano soltanto guadagno e deriva complessi del suo train. L'ultimo40%
di entrambe le bande e lasciato fuori dall'accordatura. Tutto e definito in
[PROTOCOLLO.md](run_02/PROTOCOLLO.md) e congelato prima delle nuove estrazioni.

I positivi sono aggiunti alle storie LOW/HIGH DOPO l'estrazione. La loro
generazione condivide il kernel RF del modello di fit: e una verifica di
recupero parametrico nel modello condizionale, non una validazione fisica
indipendente. Per linearita corrisponde all'aggiunta di un eco ideale prima
del filtro soltanto ENTRO le ipotesi geometriche e RF dichiarate. L'audit
dell'estrazione reale e i test con somme RF indipendenti sono controlli
numerici separati; non eliminano questa limitazione e non calibrano sul
campo il radar.

## Numeri Principali

| Prova | Esito |
| --- | --- |
| Punto mobile ideale, 1mm/1um, senza fondo reale | 48/48 recuperati |
| Punto ideale fermo | 0/12 superamenti |
| Uno o due riflettori completamente fermi, con offset | 0/24 superamenti |
| Punto fermo contaminato dal solo vicino mobile | 0/24 superamenti |
| Punto fermo aggiunto allo stesso fondo reale | 0/96 superamenti |
| Segnale originale, senza aggiunte | 0/12 superamenti |
| Punto mobile aggiunto al fondo reale | 97/192 recuperati |

Recupero richiede contemporaneamente frequenza entro0.05Hz, ampiezza entro10%
dal valore noto e superamento dello screen predittivo. Il solo screen passa
in107/192 iniezioni mobili: dieci di queste NON recuperano accuratamente i
parametri. Anche una buona compatibilita non rende automaticamente corretta
l'ampiezza stimata. I casi condividono dati/geometria, non sono prove statistiche
indipendenti e i conteggi non stimano probabilita calibrate di rivelazione
o falso allarme.

| Movimento aggiunto | 0dB | +20dB | +40dB | +60dB |
| --- | --- | --- | --- | --- |
| 1 micrometro | 0/24 | 0/24 | 0/24 | 14/24 |
| 1 millimetro | 11/24 | 24/24 | 24/24 | 24/24 |

Qui i dB confrontano l'ampiezza dell'eco artificiale con la RMS del fondo
FULL per impulso, PRIMA del raggruppamento. +20dB significa un eco dieci
volte piu ampio; +60dB, mille volte. Non sono SNR termico, misura della RCS
o potenza meccanica della piramide. Non abbiamo dimostrato che un riflettore
reale su Cheope offra questi rapporti.

Nei dodici casi reali, l'errore normalizzato sul tratto escluso dal fit e
0.862-3.379 nella LOW e0.673-4.195 nella HIGH, contro la soglia prefissata0.2.
Otto casi riguardano i quadranti nominali, quattro i controlli esterni.
Una frequenza numericamente vicina a2.3Hz compare anche senza buona previsione:
SE0207 restituisce2.357Hz, ma errore LOW1.136 e peggioramento sullo statico.
Non va chiamata misura di una risonanza della piramide.

## Come Leggere Le Figure

- [Punti selezionati sul SICD](run_02/figure/SELEZIONE_SICD.png): magnitudine sul piano radar, non una sezione interna.
- [Storie reali e previsione](run_02/figure/STORIE_REALI.png): blu dato LOW, arancione modello; zona verde esclusa dall'accordatura. Si mostra una componente del segnale, non uno spostamento.
- [Recupero delle iniezioni](run_02/figure/RECUPERO_INIEZIONI.png): segnali artificiali aggiunti al fondo, non camere osservate.
- [Tabella dei408 casi](run_02/RISULTATI_LEGGIBILI.csv), [riepilogo completo](run_02/SUMMARY.json).

Nessuna figura e stata scelta perche somigliasse a una camera. Non sono stati
prodotti un nuovo cubo di profondita, una nuvola di punti o un modello3D.

## La Migliore Obiezione A Questo Risultato

Un ingegnere radar favorevole agli autori potrebbe obiettare: state adattando
un solo riflettore a un segnale che contiene ancora molti riflettori, con
coordinate su un piano focale e un modello geometrico semplificato; il nostro
procedimento potrebbe separare meglio quei contributi. E un'obiezione seria.
Queste prove non dimostrano che ogni possibile estrattore fallisca e non
costituiscono la replica esatta della loro catena privata.

Pero non dimostrano neppure che quella separazione sia stata ottenuta dagli
autori, ne che permetta di localizzare camere o pozzi a648m. Per rispondere
positivamente servono un osservabile fisicamente giustificato, una catena
riproducibile e un controllo su un movimento/bersaglio reale indipendente.
Inoltre non abbiamo dimostrato che queste acquisizioni siano proprio quelle
che hanno generato le loro singole figure. Non confondere disponibilita di
dati dello stesso fornitore con identita del prodotto.

## Cosa Rimane Da Fare

Il prossimo problema tecnico e separare il clutter statico distribuito dal
movimento, con un modello congiunto range/azimut e geometria esterna meglio
vincolata, prima di tentare l'inversione elastica. Non e stato eseguito in
questa fase e non e garantito che basti. La semplice suddivisione RF non isola
un riflettore: il filtro RF per impulso seleziona il ritardo/range, ma da solo
non isola l'azimut. Un limite distinto e la piccola distanza tra i centri
LOW/HIGH, circa1.3-1.6%: offre poca leva per verificare la scalatura fisica
della fase con la frequenza RF. Due tipi di scena sintetica statica non
esauriscono tutti i possibili falsi segnali.

Il precedente modello FEM rimane un benchmark sintetico distinto. Nessuna
proprieta meccanica del granito o conversione vibrazione->profondita e stata
calibrata con questo esperimento. La questione delle camere rimane aperta,
ma oggi non abbiamo una loro rilevazione SAR difendibile.

## Verifiche E Risorse

69 test automatici superati prima del congelamento, inclusi segno bistatico,
somma RF esplicita, geometria a60 cifre, isolamento del holdout, iniezioni
additive e serializzazione dei PVP. Rieseguiti anche alla consegna.

[Audit indipendente dell'estrazione](run_02/AUDIT_EXTRACTION.json): tutti i
13.536 PVP e supporti RF verificati, conversione I/Q controllata e72 somme
complesse ricalcolate a partire da sei impulsi CPHD. Scarto massimo2.86e-13
normalizzato alla media del modulo dell'input RF, NON errore di uno
spostamento fisico misurato. Packing PVP senza perdita dei valori.

[Audit indipendente dei risultati](run_02/AUDIT_RESULTS.json): 26.635
controlli,853 hash, tutti i408 casi e108 previsioni ricalcolate, incluse
3.672 somme RF esplicite. Nessuna classificazione discordante. Scarto
massimo della previsione rispetto alla RMS del segnale1.93e-15. Non e
una stima di accuratezza fisica e non e una nuova ottimizzazione nonlineare.
Gli auditor hanno anche3 e6 self-test, distinti dai69 test principali.

Le tre figure sono state ispezionate visivamente. Hash di codice, risultati,
audit e pubblicazione nella ricevuta finale `run_02/VERIFICA_CONSEGNA.json`.

Calcolo principale:107.12 secondi, picco RSS742840KiB (circa725MiB), nessuno
swap riportato da /usr/bin/time. Nessun download, cancellazione o compattazione.
Nuovi file di questa fase: meno di20MB complessivi, non nuovi gigabyte di cubi.

run_01 e una preparazione interrotta per un problema di serializzazione PVP,
prima di qualsiasi nuova estrazione CPHD; e conservata e documentata. Il
risultato scientifico di questa fase e soltanto run_02. Codice e riproduzione:
[README](../../../03_codice/cheope_calibrazione/osservabile_reale/README.md).
