# La firma artificiale si conserva nei due rami raw

13 settembre 2026. Rivalutazione conclusa: 16 casi, ricalcolo indipendente.

**Risultato favorevole ma ancora sintetico: con il nuovo riconoscitore,
i due rami senza sottrazione della media conservano l'orientamento della
firma GG su entrambe le griglie, anche dopo l'inversa. Non abbiamo
rilevato una camera reale ne validato la visione sotto la piramide.**

## Cosa abbiamo eseguito

Abbiamo applicato il riconoscitore sigillato in `forma_campionata` ai
campioni artificiali gia archiviati in `risposta_nota`: prima e dopo
inversione, conversione complex64, modulo e interpolazione. Quattro
baseline e dodici esiti post-inversa, senza cambiare banca, frequenze,
offset, inversa o sonde. I valori erano gia stati esaminati con altri
indici: questa e una nuova rivalutazione dichiarata, non un esperimento
integralmente cieco. Il nuovo punteggio e stato congelato prima di leggerlo.

Il segnale di ingresso all'inversa era costruito come A*h con lo stesso
dizionario usato dall'inversione. Non e passato dall'acquisizione fisica
o dal tracking di una scena SAR reale. La firma GG e un tubo gaussiano
infinito lungo l'asse noto, non la geometria finita di un volume d'aria.
Non si trasferiscono qui i 444 successi angolari della prova precedente:
ora abbiamo testato soltanto il caso nominale allineato a Petrie.

[Protocollo](PROTOCOLLO.md), SHA-256:

```text
319fb1b67e334ee0a2469135c795c2ff064f9ef1b6d70f1c3377611ff52a2b39
```

Sigillo locale alle 09:52:07 UTC; primi nuovi punteggi dalle 09:52:32 UTC;
completamento alle 09:52:33 UTC. Sono impronte e cronologia locale, non
una marcatura temporale certificata da terzi. Le 39,960 occorrenze di
sonde, gli assi e le query coincidono esattamente con quelli archiviati.

## Risultato sulla firma GG

Asse atteso: 153.722249 gradi nel piano verticale fissato, modulo 180.
Criterio invariato: tutti i massimi entro 5 gradi, su entrambe le date.

| Stadio o ramo | Massimo 1004 | Massimo 0916 | Allineamento sulle due date |
| --- | ---: | ---: | --- |
| Solo griglia, prima dell'inversa | 155 | 155 | Ottenuto |
| Primario raw, 10511.205 Hz | 155 | 155 | Ottenuto descrittivamente |
| Demean, 6250 Hz | 165 | 160 | Non ottenuto |
| Raw, 6250 Hz | 155 | 155 | Ottenuto descrittivamente |

I due rami raw hanno un errore di 1.277751 gradi su entrambe le griglie.
Il ramo demean ha errori di 11.277751 e 6.277751 gradi. Nessun massimo
e stato spostato o selezionato dopo il risultato.

Questo e un progresso rispetto al vecchio indice, che scartava la firma
gia dopo il campionamento. Nel caso ideale provato, l'inversione non
elimina necessariamente la possibilita di recuperarne l'orientamento.
Non dimostra che la GG reale produca quella firma nel segnale satellitare.

## Cosa succede al campo uniforme

Prima dell'inversa il residuo rispetto al fondo quadratico e
numericamente degenere su entrambe le griglie. Dopo l'inversa il nuovo
indice restituisce una componente positiva in tutti e sei i casi, ma
NESSUNO dei sei si allinea con Petrie entro il margine prefissato.

| Ramo | Asse del costante 1004 / 0916 | Norma residua relativa 1004 / 0916 |
| --- | --- | --- |
| Primario raw | 170 / 145 gradi | 1.38981e-6 / 3.97997e-6 |
| Demean 6250 | 175 / 175 gradi | 0.0193744 / 0.0203002 |
| Raw 6250 | 95 / 10 gradi | 2.47327e-7 / 2.30455e-6 |

La norma e quella del residuo dopo la rimozione dei termini quadratici,
divisa per la norma del campo. Nei raw il residuo e molto piccolo,
compatibile con contributi numerici: non abbiamo dimostrato la sua
causa esclusiva, e sarebbe scorretto chiamarlo una falsa camera. Nel
demean il residuo e invece circa il 2%; la firma GG presenta un residuo
di scala simile. Anche questo e un dato del campo artificiale, non
la causa dimostrata di un contrasto reale.

Il criterio conservativo sul costante non e superato, perche richiedeva
nessuna componente positiva identificabile. Lo lasciamo tale, senza
inventare ora una soglia di ampiezza per salvare i raw. Ma questa soglia
numerica non era una calibrazione di falsi rilevamenti fisici: il suo
mancato superamento non autorizza a ignorare la piccolezza dei residui
raw o a dire che abbiamo trovato sei false Gallerie.

## Verifica e limiti numerici

I controlli originari a 2e-6 restano separati dai nuovi orientamenti.
Dieci dei dodici casi post-inversa non li avevano superati; soltanto
i due casi raw6250 della 1004 li superavano. Quindi nessun ramo ha
superato tali controlli su entrambe le date: la qualificazione congiunta
rimane `null`, con ragione esplicita, non viene convertita in successo.
Quei controlli su nove colonne non delimitano l'errore del nuovo angolo.

Il nuovo calcolo del punteggio e stato invece verificato: 27 test del
codice passati e 404 confronti indipendenti sui 16 casi, senza discrepanze
alle tolleranze dichiarate. L'audit usa QR invece del risolutore SVD,
controlla geometria, hash dei vettori selezionati, tutte le curve,
massimi, pareggi e criteri congiunti. Scarto massimo delle curve circa
2.315e-12. Questo verifica il ricalcolo sui campioni archiviati, non sana
le incertezze dell'inversione che li aveva prodotti.

## Risposta alla domanda sugli autori

Nel dossier ci sono spiegazioni tecniche degli stadi e delle formule:
non e corretto dire che gli autori non abbiano spiegato nulla. Non abbiamo
pero dimostrato l'equivalenza numerica fra il loro software e il nostro,
ne tracciato le loro figure dagli stessi ingressi con tutte le medesime
scelte operative. La prova originaria usa inoltre due SLC Capella, non
le sei scene CSG delle immagini del paper 2022. I limiti sono documentati
nella [relazione finale precedente](../../capella_finale/RELAZIONE.md).

Per questo non possiamo assumere come gia provato che loro misurino
quelle camere e attribuire il nostro insuccesso soltanto a una formula
sfuggita. Ne possiamo dedurre che il loro software sia confutato dal
nostro. Il risultato favorevole di oggi riguarda proprio il controllo
nostro: alcune firme artificiali restano riconoscibili dopo l'inversa.

**Non e una validazione fisica, un'equivalenza col software degli autori
o una verifica dei pozzi a 648 m.** Non abbiamo ancora dimostrato che una
cavita reale produca e distingua quella firma. Big Void e corridoio nord
restano fermi, nessuna nuova camera o nuvola di punti viene dichiarata.

Prima di promuovere il nuovo indice ai dati reali restano da affrontare
la stabilita dell'orientamento rispetto alle differenze di calcolo e
un criterio di rilevamento motivato, distinto dal solo massimo angolare.
Nessuna ricerca libera di filtri o frequenze e autorizzata da questi esiti.

[Figura leggibile](ORIENTAMENTO_E_RESIDUO_LEGGIBILE.png),
[tutti i casi](RIEPILOGO_CASI.csv), [audit](AUDIT_INDIPENDENTE.json).
