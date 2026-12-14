# A2: il nuovo misuratore Fourier supera il controllo di registrazione

14 settembre 2026. Relazione successiva all'unica esecuzione del protocollo
A2. Non sostituisce gli esiti precedenti e non modifica i criteri congelati.

## Risultato e significato

**Il passaggio A2 e' riuscito.** La configurazione `fourier_local_v1`
soddisfa tutti e quattro i gruppi principali: 1920 stime su 1920 sono
accettate ed entro le tolleranze stabilite prima dei risultati. Rifiuta
anche tutti i 97 casi costanti o direzionali, nei quali manca informazione
per determinare una traslazione bidimensionale.

I due misuratori precedenti, sulle stesse nuove immagini, soddisfano
rispettivamente zero e due gruppi principali su quattro. Il miglioramento
e' quindi misurato, non ricavato dall'aspetto di una figura.

**Questo risultato riguarda spostamenti fra immagini sintetiche. Non
dimostra ancora una misura di vibrazioni fisiche SAR, camere interne,
Big Void o pozzi a 648 metri.** Non dimostra l'equivalenza con il software
Biondi-Malanga, ne' la superiorita' rispetto a quel software, che qui non
e' stato eseguito. L'esito complessivo sulla lettura dell'interno non
diventa validato per effetto di A2.

## Che cosa e' stato eseguito

Un solo candidato, congelato prima di generare i nuovi casi: correlazione
Fourier e raffinamento DFT locale a passo 1/256 pixel, con controllo
informativo sui gradienti. Il metodo di raffinamento prende riferimento
da [Guizar-Sicairos, Thurman e Fienup, 2008](https://doi.org/10.1364/OL.33.000156).
Le scelte aggiuntive e tutte le differenze sono nel [protocollo](PROTOCOLLO.md).

Non e' cambiato soltanto il fit del picco: il candidato usa tutta la ROI
128 x 48 e norme globali, mentre il precedente ZNCC usa un template
96 x 16 e normalizzazione dipendente dal lag. Il confronto riguarda
l'intera configurazione, non isola causalmente il beneficio della Fourier.
Non sono state toccate frequenze tomografiche, quote, geometrie o inversa.

Il generatore usa integrali gaussiani analitici e rumore complesso prima
del modulo, non il traslatore Fourier sotto esame. Semi nuovi, scene
200..231: nuove realizzazioni di famiglie gia' note, non un nuovo modello
fisico indipendente. Il candidato non riceve spostamenti veri, classe,
SNR o semi. Nessuna immagine radar reale e' stata aperta per A2.

Totale: 3745 coppie, tre algoritmi per coppia, 11235 righe conservate.
Nessun caso perso o selezionato dopo averne osservato l'errore.

## Numeri principali

Gli errori sono norme vettoriali in pixel. P95 usa la convenzione `higher`
e include tutte le stime grezze, anche quelle eventualmente rifiutate.
Le tolleranze sono 0.01 pixel senza rumore e 0.025 pixel a 40 dB.

| Scena | Rumore | P95 | Errore massimo | Accettate entro tolleranza |
| --- | --- | ---: | ---: | ---: |
| Gaussiana isolata | Nessuno | 0.001441 | 0.001441 | 480/480 |
| Gaussiana isolata | 40 dB | 0.003906 | 0.004089 | 480/480 |
| Gaussiane distribuite | Nessuno | 0.003164 | 0.005524 | 480/480 |
| Gaussiane distribuite | 40 dB | 0.003906 | 0.006784 | 480/480 |

Per ciascuno dei 15 spostamenti in ciascun gruppo: 32/32 accettazioni
corrette, rispetto al minimo prescritto di 29/32. Lo zero e' incluso:
nessuna stima statica accettata supera la tolleranza. Senza rumore,
sulle coppie identiche, lo shift misurato e' esattamente zero.

| Algoritmo | Gruppi principali superati | Casi non informativi accettati |
| --- | ---: | ---: |
| Baseline originaria | 0/4 | 64/97 |
| ZNCC/paraboloide precedente | 2/4 | 17/97 |
| Nuova configurazione Fourier | 4/4 | 0/97 |

Il requisito di zero accettazioni non informative e' nuovo in A2, ma
stabilito prima dei suoi risultati. Non cambia il verdetto storico di A.
Zero su 97 non certifica un tasso universale di falso allarme.

## Prove piu' difficili, da non nascondere

I casi a 20 dB e vicini al bordo erano dichiarati descrittivi, non
criteri con cui promuovere o bocciare A2. Tutti sono conservati.

| Condizione | Scena | N | P95 pixel | Massimo pixel |
| --- | --- | ---: | ---: | ---: |
| Rumore 20 dB | Isolata | 480 | 0.024549 | 0.031250 |
| Rumore 20 dB | Distribuita | 480 | 0.046875 | 0.075318 |
| Bordo, nessun rumore | Isolata | 128 | 0.000781 | 0.000781 |
| Bordo, nessun rumore | Distribuita | 128 | 0.000781 | 0.000781 |
| Bordo, 40 dB | Isolata | 128 | 0.003125 | 0.003984 |
| Bordo, 40 dB | Distribuita | 128 | 0.003984 | 0.005002 |
| Bordo, 20 dB | Isolata | 128 | 0.020086 | 0.023902 |
| Bordo, 20 dB | Distribuita | 128 | 0.039844 | 0.071201 |

Il candidato accetta tutte queste stime. Dunque l'accettazione non
garantisce da sola l'accuratezza del regime principale: con piu' rumore
compaiono errori maggiori, senza necessariamente far scattare il rifiuto.
Non estendiamo il successo principale a condizioni arbitrarie.

## Integrita' e controlli

38 test software superati prima del sigillo, incluso il confronto fra
DFT esplicita e FFT. Il sigillo copre 46 file fra protocollo, specifica,
manifest, ambiente, codice e antecedenti.

- Sigillo: 2026-09-14 07:38:20 UTC.
- Inizio generazione/esecuzione: 07:38:28 UTC.
- Fine: 07:38:58 UTC, 3745/3745 casi completati.
- SHA-256 del sigillo: `d8043e82a30d24d99255db18d847dcbc54a3f3028c2b66be7748b58b6fb77390`.

La [verifica indipendente](VERIFICA_INDIPENDENTE.json), implementata
separatamente con la sola libreria standard, ricalcola errori, statistiche,
criteri, copertura e confronti appaiati: **166348 confronti, zero
discrepanze**. Controlla inoltre la logica delle accettazioni informative,
i 46 hash sigillati, i tre hash di chiusura e la cronologia.
Non rigenera immagini e non ricalcola gradienti o correlazioni: e' un
audit aritmetico, non una seconda esecuzione scientifica. Gli hash e gli
orari locali non sono una marca temporale indipendente.

Dati completi: [STIME.csv](RISULTATI/STIME.csv),
[ESITO.json](RISULTATI/ESITO.json), [FINE.json](RISULTATI/FINE.json).
Tutti gli input congelati restano invariati.

## Passo successivo e limite della conclusione

Ora abbiamo un componente di registrazione che supera questa verifica.
Il prossimo problema e' diverso: un bersaglio che si muove cambia la
fase SAR; non e' detto che produca una semplice traslazione delle immagini
di modulo che il componente misura. Occorre verificare l'intera risposta
prima di trasformare pixel in vibrazioni fisiche.

Ho documentato il [piano B](../frontend_fisica_20260914/PIANO_B.md),
con forward esistente, parti mancanti e condizioni per il prossimo sigillo.
B non e' stato eseguito. Restano esclusi per ora camere e ricostruzioni 3D.
Anche un successo fisico B non dimostrerebbe da solo la localizzazione
dei vuoti: quella richiederebbe una prova separata sulle geometrie note.
