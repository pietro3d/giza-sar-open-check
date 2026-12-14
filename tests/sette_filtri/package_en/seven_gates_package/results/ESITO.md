# Esito | ICEYE X50, banco lungo K=3360, i 7 filtri di Seyfzadeh, e cosa misura l'asse «profondità»

1/12/2026. Protocollo sigillato alle 08:12:43 UTC (`PROTOCOLLO.md`, `SIGILLO.sha256`), addendum A alle 08:48:30 UTC, addendum B alle
09:22:47 UTC. Tabelle complete in `esiti/TABELLE.md`, `TABELLE_A1.md`, `TABELLE_A2.md`, `TABELLE_A2bis.md`. Note di esecuzione in
`NOTE_ESECUZIONE.txt`. Dopo i sigilli il codice è cambiato 3 volte: `filtri.py` riscritto per velocità (270 mappe identiche alla versione
sigillata), `traccia_riflettore.py` corretto nel nome del file di uscita, `prova_A.py` col controllo di A1 spostato a -200 colonne
(dichiarato nell'addendum B prima di eseguire A1; la versione col +200 non è stata conservata). Il lavoro è passato da una revisione avversaria
indipendente: le sue correzioni sono già dentro questo testo.

## Verdetto
1. **Con il banco lungo e i suoi 7 filtri il pozzo non si stacca.** Alla regolazione primaria (W=1990, b/a>0,10, Track 10, P=8, S, modo
   e settore aperti) L1 passa 0 criteri su 7, L2 4 su 7, L3 2 su 7. Su 6.480 combinazioni dei filtri gli esiti POSITIVI sono 0 su 19.440
   per i livelli veri e 0 su 77.760 per i 12 bersagli finti.
2. **La prova vede un'ellisse, se c'è.** Un'oscillazione ellittica piantata nei vettori della linea L2 a 62 m, ampia 0,25 volte lo scarto
   dei vettori (0,10 mm, cioè 0,0016 pixel), passa tutti e 7 i criteri alla regolazione primaria e in 386 combinazioni su 1.080 a W=1990.
   Piantata alle quote vere (controllo della revisione): L2 e L3 passano 7 su 7 a 0,25 con P=8; L1, largo solo 3 posizioni, con P=8 non passa
   nemmeno a 2 volte lo scarto (5 su 7), con P=1 passa a 0,25. Senza segnale piantato i 3 livelli restano negativi anche a P=1.
3. **In questa replica un riflettore fermo, in superficie e di lato, compare come una fascia a una «profondità» apparente.** La scala
   nominale è 0,1003 m di «profondità» per riga di azimut (1,53 m per ogni metro di lato): viene dall'algebra del banco, è stata
   prevista prima e ritrovata su dati veri e con riflettori piantati. Non è un'identità del tracker: la registrazione non è lineare,
   il massimo si sposta di 2-3 m secondo i fianchi e il riquadro grosso, e non dice quanta parte delle mappe vere venga da qui.
4. Celle accese alla regolazione primaria: pozzo L1 18,61%, piana 18,90%, rumore 29,62%, coppie mescolate 17,89%.

## 1. Regolazione primaria
| Livello | D pozzo | D mescolato | D rumore | D piana / piana sud | D metà 1 / metà 2 | posto fra le 24 traslazioni | criteri | esito |
|---|---|---|---|---|---|---|---|---|
| L1 | -0,00049 | -0,00006 | +0,00114 | -0,00022 / -0,00021 | -0,00001 / -0,00004 | 1 su 19 | 0 su 7 | NEGATIVO |
| L2 | +0,00088 | -0,00015 | -0,00041 | -0,00018 / -0,00045 | -0,00016 / -0,00004 | 22 su 24 | 4 su 7 (mancano traslazioni e le 2 metà) | NEGATIVO |
| L3 | +0,00016 | -0,00003 | +0,00028 | -0,00003 / +0,00190 | +0,00035 / +0,00024 | 20 su 24 | 2 su 7 | NEGATIVO |

Datum stradale: tutti e 3 NEGATIVI. Fuoco per-look: tutti e 3 NEGATIVI. Il punteggio più alto di tutta la mappa è 0,0125 sul pozzo,
0,0110 sul rumore, 0,0161 sulla piana sud (R² aggiustato: il fit spiega al massimo l'1-2% della varianza dei vettori).

## 2. Le 6.480 combinazioni
0 POSITIVI ovunque. In 2.721 combinazioni i filtri spengono tutte le celle attorno ai 3 bersagli. Il livello che ci va più vicino è L2:
in 219 combinazioni passa 5 criteri su 7 (batte coppie mescolate, rumore, le 24 traslazioni e le 2 piane) ma non si ripete in nessuna
delle 2 metà spettrali. Il bersaglio finto «L1 + 50 m» fa la stessa cosa in 184 combinazioni. In tutto arrivano a 5 su 7 l'1,2% dei
casi sui livelli veri e lo 0,4% sui finti.

Lo 0 dipende anche dalla severità dei criteri (controllo della revisione): togliendo le 2 verifiche sulle metà spettrali i POSITIVI diventano
237 sui livelli veri (quasi tutti L2) e 295 sui finti, cioè l'1,2% contro lo 0,4%; alla primaria 0 veri e 1 finto, e in nessuna
combinazione passano 2 livelli insieme. La regola fissata prima (2 livelli su 3 alla primaria, oppure tutti e 3 in una combinazione)
fallisce anche così. Varianti dei filtri provate nella revisione (P=2, R² riferito a zero, quota migliore per finestra prima di Track e P,
blocco di partenze comune ai vicini, modello a 2 strati): 0 POSITIVI in tutte.
«22 su 24» vuol dire 22 traslazioni battute su 24.

## 3. Celle accese (W=1990, Track 10, settore tutto, S e modo aperti)
| b/a > | P | pozzo L1 | piana | rumore L1 | mescolato L1 |
|---|---|---|---|---|---|
| 0,10 | 1 | 55,86 | 57,38 | 69,24 | 58,73 |
| 0,10 | 8 | 18,61 | 18,90 | 29,62 | 17,89 |
| 0,20 | 8 | 3,50 | 2,75 | 2,28 | 2,65 |
| 0,30 | 8 | 0,49 | 0,22 | 0,09 | 0,08 |
| 0,40 | 8 | 0,08 | 0,00 | 0,00 | 0,00 |
Pozzo e piana stanno entro 2 punti. Il rumore a b/a>0,10 accende 11-13 punti IN PIÙ del pozzo; da b/a>0,30 in su il pozzo ne
accende qualche decimo in più del rumore.

## 4. Segnale piantato nei vettori (controllo positivo)
| W | A (volte lo scarto) | combinazioni POSITIVE su 1.080 | D alla regolazione primaria | esito |
|---|---|---|---|---|
| 1990 | 0 | 0 | -0,00005 | NEGATIVO |
| 1990 | 0,25 | 386 | +0,04957 | POSITIVO |
| 1990 | 0,5 | 376 | +0,16837 | POSITIVO |
| 1990 | 1 | 388 | +0,43180 | POSITIVO |
| 1990 | 2 | 388 | +0,71174 | POSITIVO |
| 1300 | 0,25 | 696 | +0,05407 | POSITIVO |
Il D del segnale piantato più debole (+0,050) è 56 volte il D più alto dei livelli veri (+0,00088).

## 5. Cosa misura l'asse «profondità» (addendum A e B)
**Il conto.** O è R meno 1 bin da 1 Hz al bordo basso della maschera più 1 bin al bordo alto. Quindi O - R sul riquadro vale
(1/PRF)·[X(b)·exp(2πi·b·n/PRF) - X(a)·exp(2πi·a·n/PRF)], con X(f) trasformata dell'intera colonna di azimut. È un'identità del banco
(nel codice è la riga che costruisce O; l'errore rispetto alla somma diretta è 1,7e-15). Un riflettore a distanza Δn righe dal riquadro
mette nella serie dei vettori una sinusoide con Δn/PRF cicli per coppia, e il fit chiama profondità quella frequenza:
z = s·Δn/(PRF·dt) = 0,1003 m per riga. 150 m di «profondità» sono 98 m di lato.

**A1, dati veri (previsione scritta prima).** Correlazione di Spearman fra il tomogramma (P=1, b/a>0,10) e la luminosità della scena
alle distanze ±Δn nella stessa colonna, al variare del fattore di scala κ (1 = scala del conto):
| | κ=0,8 | 0,9 | **1,0** | 1,1 | 1,2 | controllo (altre colonne) a κ=1 |
|---|---|---|---|---|---|---|
| W=1300 | +0,164 | +0,256 | **+0,321** | +0,256 | +0,191 | +0,025 |
| W=1990 | +0,114 | +0,186 | **+0,246** | +0,187 | +0,132 | +0,026 |
Massimo a κ=1,0 su 5 linee su 5 a W=1990 e su 4 su 5 a W=1300 (la piana a 1,2). Previsione avverata: massimo fra 0,9 e 1,1, sopra
0,2, controllo sotto la metà. Vale anche per la piana (0,15-0,19) e la piana sud (0,29-0,38).

**A2, riflettore piantato a 300 righe (19,7 m di lato). Previsione NON avverata nella forma scritta.** Attesa 1 fascia a 30,1 m, almeno
3 volte il fondo ad ampiezza 10. Osservate 2 fasce, a 26-27 m e a 35-36 m, con un minimo a 30-31 m; rapporto col fondo 1,35 ad ampiezza
10 e 2,1-2,7 ad ampiezza 30; ad ampiezza 3 niente.
Spiegazione proposta dopo aver visto il dato: il peso di un riflettore a distanza d è |sin(π·1773·d/PRF)| e si annulla ogni 59,73
righe (300 = 5,02 x 59,73); le 2 fasce sono lo stesso riflettore visto dai 2 fianchi a ±40 righe, che vengono sottratti.

**A2-bis, controprova con previsioni fissate prima (addendum B).**
| Riflettore | quota attesa | massimo del profilo | rapporto col fondo nella fascia | previsione |
|---|---|---|---|---|
| ampiezza 30 a 330 righe (21,7 m di lato) | 33,10 m | 32,75 m | 6,67 | avverata (entro 2 m, almeno 2 volte) |
| ampiezza 10 a 330 righe | 33,10 m | 32,25 m | 2,78 | avverata (almeno 1,3 volte) |
| ampiezza 30 a 927 righe (60,8 m di lato) | 92,99 m | 95,25 m | 7,33 | rapporto avverato; il massimo è 2,26 m più profondo, fuori dai 2 m previsti |

**Esplorativa, non preregistrata.** Il conto prevede in una scena uniforme una modulazione del profilo medio con periodo 5,99 m. Non
si vede: su 17 serie il picco spettrale non cade mai fra 5,5 e 6,5 m (mediana 10-13 m). Con finestre che risolvono 4,6-5,3 m una
modulazione di 6 m è quasi tutta lisciata, quindi questo controllo non conferma e non smentisce.

## Previsioni, com'è andata
| Previsione | Esito |
|---|---|
| 1. Nessun livello POSITIVO alla regolazione primaria | avverata |
| 2. Compariranno POSITIVI isolati, e i livelli veri non ne avranno più dei finti | a metà: di POSITIVI non ne è comparso nessuno (0 e 0) |
| 3. Celle accese su pozzo, piana e rumore entro 5 punti | NON avverata: il rumore ne accende 11 in più alla primaria; sopra i 5 punti 468 combinazioni su 6.480 |
| A1. Correlazione massima a κ fra 0,9 e 1,1, sopra 0,2 | avverata |
| A2. Fascia a 30,1 m, 3 volte il fondo ad ampiezza 10 | NON avverata (2 fasce a 26-27 e 35-36 m, 1,35 volte) |
| A2-bis. 330 righe | avverata |
| A2-bis. 927 righe | avverata per l'intensità, mancata di 0,26 m per la posizione |

## Cosa NON si può concludere
- Non è il codice di Seyfzadeh. I filtri sono la nostra traduzione delle sue frasi; il conto del punto 5 vale per il banco come lo
  descrive in pubblico (maschere rettangolari, R e O a 1 Hz, bin esatti da 1 Hz). Se la sua trasformata è fatta su un tassello e non
  sulla colonna intera, entrano i riflettori del tassello.
- La correlazione di A1 è 0,25-0,32: la luminosità di lato spiega una parte della mappa, non tutta. Il resto non l'abbiamo attribuito.
- A2 usa una fila continua di riflettori 20-30 dB sopra il fondo, cioè un muro ideale parallelo alla linea. Ad ampiezza 3 (circa 10 dB)
  non si vede niente. Quanto pesi nelle scene vere dipende da quanti allineamenti così ci sono.
- Il segnale piantato del punto 4 entra nei vettori, a valle del tracking: dice che il fit e i criteri vedrebbero un'ellisse, non che
  una vibrazione vera del terreno arrivi ai vettori in quella forma.
- X33 e X13 non sono pubbliche. La scala di profondità (λ=0,0807 m) è la sua.
- La replica differisce dalla sua catena già prima dei filtri: 3 linee in range centrate sui 3 livelli (lui una linea GCF5-GCF6 di 149
  posizioni), fianchi a ±40 righe con 3 posizioni per lato (lui 10 riquadri per lato a 42 righe, poi una correzione regionale), λ uniforme.
- Le 2 metà spettrali sono 2 porzioni della stessa ripresa: chiedere che il segnale si ripeta in tutte e 2 può respingere un segnale che
  cambia con l'angolo.
- Niente di questo dice che sotto Giza non ci siano vuoti. Dice che questo banco, su questa ripresa, non li separa dai controlli, e
  che la sua «profondità» risponde ai riflettori di lato.

## Cosa si può dire in pubblico (formula passata dalla revisione)
Si può dire: su ICEYE X50 la nostra replica del banco rettangolare a 1 Hz non ha distinto i 3 livelli del pozzo di Osiride dai
controlli secondo i criteri fissati, e una fila di riflettori fermi aggiunta di lato ha prodotto fasce a profondità apparenti.
Non si può dire: che tutte le fasce di Seyfzadeh vengano da riflettori di lato, o che il suo metodo fallisca sulle sue riprese.
L'obiezione più forte contro di noi: il tracker massimizza il modulo di una correlazione complessa, e per un punto isolato la posizione
del massimo non dipende dalla coppia; con più punti oscillano i termini incrociati, alle separazioni fra i punti. Regge contro «l'asse
è la distanza dal riquadro», non contro il fatto che il riflettore piantato cambia la mappa alle quote previste.
