# Il contrasto Fourier sceglie la quota nota?

13 settembre 2026. Confronto completato sui due cubi primari Fourier gia'
calcolati. Frequenza, geometria radar, offset e punti non sono stati adattati.

**In nessuno dei quattro casi la quota nominale e' fra i massimi dell'indice
nel dominio confrontato. Il contrasto medio favorevole precedente resta
esattamente riprodotto, ma non basta a scegliere la quota della cavita'.
Non abbiamo quindi ottenuto una localizzazione fisica dei vuoti.**

Il limite principale della prova e' esplicito: confrontiamo posizioni diverse
del medesimo supporto, non posizioni certificate come pietra piena. Il nucleo
conservativo e l'anello non obbligano una cavita' reale a produrre il massimo
esattamente a zero. La Sotterranea e' inoltre coperta solo per un metro sotto
la quota nominale. Questo esito non confuta ogni metodo SAR o ogni possibile
risposta delle cavita', e non e' una prova della loro assenza.

## Risultati

R e' il rapporto fra modulo medio nell'anello e nel nucleo. La quota nominale
corrisponde a spostamento zero; spostamenti positivi significano piu' in alto,
non piu' in profondita'. Nessuna riga indica una nuova camera individuata.

| Bersaglio | Data 2024 | R alla quota nota | Massimo R | Spostamento del massimo |
| --- | --- | ---: | ---: | ---: |
| Grande Galleria | 4 ottobre | 1.122502 | 1.188842 | +81.25 m, bordo superiore |
| Grande Galleria | 16 settembre | 1.020489 | 1.305274 | +78.50 m |
| Sotterranea, nucleo orientale | 4 ottobre | 1.154124 | 2.400104 | +130.50 m |
| Sotterranea, nucleo orientale | 16 settembre | 1.326564 | 2.066981 | +140.25 m |

Tutti i massimi sulla griglia sono singoli alla tolleranza numerica
preregistrata. La quota nota non e' il massimo su nessuna data, ne' da sola
ne' a pari merito. Non e' stato cambiato il margine dopo il risultato.

Per la Galleria ci sono rispettivamente 23 e 186 quote con R maggiore di R(0),
su 394 quote interrogate. Per la Sotterranea sono 169 e 95, su 635 quote.
Questi conteggi descrivono le curve: non sono probabilita', p-value o prove
indipendenti. La prima data GG ha un rango migliore della seconda; questa
parte favorevole non viene nascosta, ma non e' una localizzazione ripetibile.

Il massimo GG del 4 ottobre e' sull'estremo superiore disponibile. Non e'
dimostrato che quello sia un massimo anche oltre il dominio osservato.
Le altre tre posizioni massimizzanti sono interne ai rispettivi domini.

Le [quattro curve complete](figure/CONFRONTO_QUOTE.png) mostrano tutti i valori,
la quota nominale e tutti i massimi. Stessi limiti degli assi fra le due date
di ogni bersaglio, niente smoothing o ritaglio scelto dopo. Il CSV contiene
[tutti i rapporti e le medie](figure/PROFILI_COMPLETI.csv).

## Che cosa e' rimasto fisso

Si riusano esclusivamente i cubi Fourier primari: 10511.205190671428 Hz,
`los_perpendicular_baseline_norm`, raw, segno -1, offset globale -24 m e
riferimento HAE condizionale 75 m. Nessun download, nuova inversa, tracking,
frequenza, filtro o nuova accordatura. Questa scelta del ramo e' informata
dai risultati precedenti: non si presenta il test come un nuovo holdout cieco.

Si trasportano verticalmente gli stessi vettori di punti gia' usati per R:
60 interni e 3072 nell'anello per GG; 6 interni e 120 nell'anello per SC.
I sei punti SC non sono le 42 occorrenze delle precedenti sonde di forma.
I punti non sono campioni indipendenti ne' una mesh completa delle cavita'.

Est e Nord fisici restano fissi. Ogni nuova quota viene riproiettata nel
riferimento radar completo: non si scorre una colonna radar obliqua chiamandola
verticale fisica. L'offset di calibrazione entra una sola volta e non cambia.

Il passo e' 0.25 m. I domini sono ricavati dalla sola geometria e comuni
alle due date: da -17 a +81.25 m per GG, 394 quote; da -1 a +157.5 m per SC,
635 quote. Tutti i punti di nucleo e anello sono coperti al 100% a ciascuna
quota interrogata. Non sono state eliminate sonde per allargare il dominio.

Le intersezioni con le maschere note sono registrate per ogni quota, senza
spostare nel mondo le strutture reali e senza cambiare pesi o punti. Sono
maschere conservative e incomplete, non certificazioni di aria o pietra.
La copertura radar non certifica neppure che ogni supporto alternativo sia
interamente dentro il volume della piramide: il test non applica una nuova
mesh del solido o una classificazione dei materiali.

## Sigillo e verifiche

Il [protocollo leggibile](PROTOCOLLO.md) e il codice erano pronti prima dei
nuovi punteggi. Il [sigillo](SIGILLO.json), alle 14:37:22.884080 UTC, registra:

`1e732630bd30ab7c033bc78213c3d8390782ac9ea982f432e032342a3021b325`

E' un controllo locale di identita' e ordine, non una marca temporale di
un'autorita' indipendente. Geometrie e annotazioni sono salvate prima della
prima lettura dei cubi, alle 14:37:54.127396 UTC. L'esecuzione termina alle
14:38:00.267491 UTC con quattro profili completi e riverifica degli input.

R(0) coincide esattamente con il precedente risultato in tutti i quattro
casi: differenza memorizzata zero. Tutte le interpolazioni sono confrontate
con una somma indipendente sugli otto vertici; errore massimo normalizzato
9.7998262094e-17 contro 2e-12 fissato. Sono passati 117 test, di cui 26 nuovi.

L'[audit indipendente](AUDIT_INDIPENDENTE.json) e' concluso: **4.493 controlli
superati, nessuna discrepanza**. Sono state ricalcolate tutte le 2.628.036
interpolazioni, le medie con somma indipendente, tutte le curve, le parita',
i ranghi e i confronti fra le date. Tutti i massimi concordano con il
produttore, compreso quello GG sul bordo.

Errore massimo nel raccordo metrico indipendente: 4.9265e-10 celle, sotto
2e-8. Nell'interpolazione: 6.5332e-17 rispetto al massimo del campo, sotto
2e-12. Nei rapporti: 8.8818e-16, sotto 2e-10. Sono verifiche aritmetiche,
non precisioni fisiche del radar. Le annotazioni di strutture note sono
ricalcolate con le funzioni geometriche congelate comuni: non costituiscono
una nuova certificazione indipendente dei materiali o dell'occupazione.

## Conclusione operativa

Abbiamo risposto alla domanda di questa prova: il rapporto medio non
privilegia la quota nominale come massimo globale nel dominio disponibile.
Questo non trasforma le quote piu' forti in nuove cavita'. Dimostra invece
che usare soltanto il massimo di questo indice per assegnare una quota alle
camere note non ha restituito le posizioni nominali.

Il buon contrasto medio precedente rimane un'osservazione descrittiva, non
una rilevazione. Il suo significato fisico resta da identificare. La forma
non risultava ripetibile nella prova precedente e il nuovo confronto non
fornisce ora una quota corretta selezionata dal massimo.

Le 25 traslazioni storiche non vengono riabilitate come negativi certificati.
Un vuoto ignoto che riducesse il modulo nell'anello ridurrebbe R, a parita'
del resto; non ne conosciamo pero' occupazione e risposta. Non inferiamo
l'assenza di cavita' da questo limite e non aggiungiamo una soglia di
rilevamento dopo aver guardato i valori.

**Non e' validato un metodo per vedere dentro o sotto la piramide. Non sono
dimostrati equivalenza o superiorita' rispetto al software degli autori,
ne' gli otto pozzi a 648 m. Big Void e corridoio nord non sono stati oggetto
di un test dedicato e non viene costruita una nuvola 3D etichettata come aria.**
