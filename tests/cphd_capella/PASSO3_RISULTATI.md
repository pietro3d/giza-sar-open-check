# Passo 3: Cheope, faccia ovest, banda vera. Risultati (10/11/2026)

Secondo sigillo `SIGILLO2.json` (11:49:40Z, risigillato una volta prima di aprire per correggere una citazione).
Registro `derivati/log/passo3_cheope.log` (11:49:46Z), riassunto `PASSO3_ESITO.json`. Senza Codex.

## Esito secondo il sigillo: LIMITE SUPERIORE, nessun moto rilevato

Regione «N tutte» (bordo nord della faccia ovest, 24.102 pixel), lato libero, fondo 10,8 µm:
1. P = 0,735 (soglia 2,164), M = 1,38 (soglia 2,850): no.
2. Eccesso N4 meno N2 = 2,687e-06 rad², errore dalle gemelle 8,982e-06: no.
3. Da 2,09 Hz in su: P = 0,678, M = 1,38: no.
4. Due metà: P = 0,601 (soglia 2,097) e 0,638 (soglia 1,830): no.

Lettura fissata prima: il bordo nord della faccia ovest, a 2,06-2,60 Hz, si muove meno di 60 µm (sinusoide) e meno
di 150 µm (moto a banda stretta) lungo la linea di vista. Vale con la premessa a del sigillo. La soglia sta sopra
1 µm: il limite non dice niente sul loro metodo.

Previsione: giusta (nessun rilevato, P fra 0,6 e 1,6, M sotto 2,85).
La premessa a regge per quel che si vede: nella banda primaria P sul lato libero vale 0,789 (N2), 2,150 (N3),
0,977 (N4), 0,868 (S1), 1,879 (N1). Nessuna regione del verdetto supera le soglie.

## Riportato a parte, non decide niente

- Altre regioni e altro lato nella banda primaria: N1 lato − P 2,776 e M 3,20 (lato non libero, fondo 133 µm).
  S1 lato libero, prima metà: P 5,064 contro soglia 1,445, seconda metà 2,558 contro 1,139, ma sulla ripresa intera
  P 0,868. Non so spiegarlo e non l'ho indagato.
- **Un picco stretto vicino a 1,95 Hz**, nella banda esplorativa (`passo3b_esplora.log`, guardato dopo l'apertura):
  «N tutte» lato libero, 1,940 Hz, 3,59 σ, 38,9 µm equivalenti; N2 1,955 Hz, 3,66 σ, 70,2 µm; N4 1,963 Hz, 2,34 σ,
  51,5 µm; N3 e N1 niente a quella frequenza (N3 ha 1,97 σ a 1,989 Hz). Fasi di N2 e N4: 34,7° e 17,1°.
  Prima metà della ripresa 2,76 σ, seconda 0,88 σ. A 2,0000 Hz esatti «N tutte» vale 1,22 σ: non è la riga del
  ritmo del radar, che cambia cadenza ogni 0,5 s esatti (`PASSO1_INTESTAZIONE.md`). A 4,000 e 6,000 Hz niente.
  Nelle finestre di controllo fuori banda il massimo visto sulle strisce è 2,85 σ.
  Tre letture, nessuna provata: (a) un riflettore fermo e brillante circa 75 righe oltre la striscia (la zona chiara
  oltre lo spigolo arriva a +5,66 m, `bordi_ovest.log`); (b) un effetto dello strumento; (c) un moto vero.
  Contro (c): 40 µm a 2 Hz sono molto più delle vibrazioni ambientali che mi aspetto (premessa mia), e il moto non
  cresce con l'altezza (N2 70, N4 51 µm). A favore di guardarci: ElGabry dà 2,0 Hz sulle pietre esterne.
  Si decide col passo 4: nel grezzo del 16/9 la geometria è diversa, un riflettore fermo cambia frequenza, una
  vibrazione no.

## Cosa non dice

Non cerca camere e non misura profondità. Solo la faccia ovest, solo i bordi, una sola ripresa.

## Prova per sottobande sul picco a 1,95 Hz (esplorativa, scritta prima di calcolare, 2026-11-10T12:19:26Z)

Idea. Divido lo spettro in distanza di ogni impulso in due metà (A bassa, B alta) e rifaccio la storia delle strisce
con ognuna. Un riflettore fermo a fianco del pixel dà nella storia una riga la cui frequenza è proporzionale alla
frequenza radio: fra A e B si sposta di circa il 3% (0,06 Hz a 1,95 Hz, conto mio da banda 600 MHz e portante
9,65 GHz, da verificare sullo spettro medio). Una vibrazione vera resta alla stessa frequenza e con la stessa fase
nelle due metà. Le due metà sono viste indipendenti del fondo (macchiettatura diversa): lo verifico sul controllo.

Lettura fissata prima, su «N tutte», lato libero:
- **vibrazione**: picco in A e in B entro 0,02 Hz l'uno dall'altro, differenza di fase entro 60°, e
  Q = Re(V_A·conj(V_B))/(σ_A·σ_B) al picco sopra il 99° percentile di Q nelle bande di controllo;
- **riflettore fermo e brillante**: picchi in A e in B spostati di 0,04-0,08 Hz;
- **caso**: niente di coerente fra A e B.
Collaudo dentro lo stesso giro: bersaglio finto da 100 µm a 3,3 Hz su tutto il corpo, che deve uscire come vibrazione.
Cosa mi aspetto: caso o riflettore fermo. Vibrazione vera: meno di 1 probabilità su 10.
Nello stesso giro, a parte: i picchi dello spettro largo 0,3-31 Hz di «N tutte» e S1 (mai guardato sopra 8 Hz).

### Sottobande: risultati (`log/passo3c_sottobande.log`)

Spettro medio in distanza: occupata quasi tutta la banda di 600 MHz. Rapporto atteso B/A per un riflettore fermo
1,03175 (0,061 Hz a 1,95 Hz; il segno dipende dalla convenzione e non l'ho verificato).
Collaudo (finto da 100 µm a 3,3 Hz): stessa frequenza in A e B entro 0,011 Hz, fase A−B fra −19° e +14° su 6 regioni.
Fondo: coerenza fra A e B alla stessa frequenza 0,07-0,32, quindi le due metà non sono del tutto indipendenti.

Dato vero, lato libero:
- **N2**: picco in A a 1,9664 Hz (3,32 σ) e in B a 1,9436 Hz (3,18 σ). Spostamento B−A −0,023 Hz, fase A−B −46°,
  Q = 6,82 contro un massimo di 3,40 in tutto il controllo.
- **«N tutte»**: A 1,9588 Hz (3,03 σ), B 1,9322 Hz (2,24 σ), spostamento −0,027 Hz, fase −48°, Q = 4,13 contro 2,24.
- N3, N1, S1: niente a quella frequenza. N4: 2,6 σ in A, 1,2-1,5 in B, fase +69/+80°.

Lettura contro le tre voci fissate prima: nessuna torna pulita. Non è «caso»: il picco c'è in tutte e due le metà e
Q supera tutto il controllo. Non è «vibrazione» netta: spostamento 0,023-0,027 Hz (limite 0,02) e fase −46/−48°
contro 0±19° del collaudo. Non è «riflettore fermo» netto: lo spostamento è meno di metà di 0,061 Hz. La precisione
della frequenza a 3 σ è circa 0,02 Hz (stima mia), quindi lo spostamento non separa le due letture. Il picco sta
quasi tutto nella fascia N2: non è un moto di tutta la faccia.

Spettro largo 0,3-31 Hz, tutta la banda: nessun picco sopra 3,3 volte il fondo locale né su «N tutte» (massimo 3,11)
né su S1 (2,85). Fondo di «N tutte»: 38,0 µm sotto 1,5 Hz, 14,8 fra 1,5 e 3,1, 10,7 fra 3,1 e 8, 13,4 fra 8 e 16,
15,6 fra 16 e 31 Hz.

### Prova della durata (esplorativa, scritta prima di calcolare, 2026-11-10T12:28:15Z)

Un riflettore fermo 75 righe (3,2 m) a fianco resta nella stessa cella di distanza del pixel solo per una parte della
ripresa: conto mio, circa 7-8 s su 32,9 (cella 0,25 m, la linea di vista ruota di 0,34 rad in tutto). Darebbe quindi
un pacchetto breve e una riga larga (0,13 Hz o più). Una vibrazione continua dà una riga stretta (circa 0,05 Hz con
Blackman) e la stessa ampiezza e fase in ogni quarto della ripresa. Misuro su N2 e «N tutte»: larghezza a metà altezza
del picco, e ampiezza e fase in 4 quarti; lo stesso sul finto a 3,3 Hz come riferimento di «continuo».
Lettura: larghezza sotto 0,07 Hz e almeno 3 quarti su 4 con fase entro 60° dalla media → continuo;
larghezza sopra 0,10 Hz oppure più di metà dell'energia in un quarto solo → pacchetto.

### Durata: risultati (`log/passo3d_durata.log`)

N2 vero: picco a 1,9532 Hz, 3,67 σ, largo 0,095 Hz; nei 4 quarti ampiezza/rumore 2,25, 2,29, 1,81, 0,89 e fase
+17,6°, +13,3°, +27,9°, −105,4°; quota di energia 0,48, 0,36, 0,14, 0,02.
Riferimento continuo (finto a 3,3 Hz su N2, 4 casi): largo 0,070-0,089 Hz; quota del quarto più forte 0,45-0,74,
dell'ultimo quarto 0,02-0,10. Le mie due soglie erano sbagliate: una riga continua qui è larga 0,06-0,09 Hz, non
0,05, e lo stimatore pesa di più l'inizio della ripresa. Contro il riferimento misurato, N2 vero somiglia al
continuo: fase ferma entro 15° nei primi 3 quarti, larghezza 0,095 contro 0,070-0,089.
«N tutte» vero: 0,087 Hz, fasi +59°, +7°, +31°, −49°. N4 vero: 0,114 Hz, fasi sparse.
Manca il controllo opposto, senza il quale non posso dire «non è un riflettore fermo».

### Controllo col riflettore fermo finto (scritto prima di calcolare, 2026-11-10T12:31:05Z)

Copia ferma delle strisce nord spostata di 75 righe in azimut, proiettata nel grezzo con ampiezza relativa ε
(0,02 e 0,04), sommata al dato vero. Misuro sulla copia le stesse quattro cose: frequenza e lato, larghezza, quarti,
spostamento e fase fra le sottobande. Previsione: riga a circa 1,93 Hz su un lato solo, larga più di 0,10 Hz,
energia concentrata, spostamento fra sottobande di circa 0,06 Hz. Se invece la copia ferma esce stretta, continua e
senza spostamento come una vibrazione, queste prove non separano le due letture e resta solo il passo 4.

### Riflettore fermo finto: risultati (`log/passo3e_fermo.log`)

Copia ferma a +75 righe (verso l'esterno della faccia), vista da sola (differenza con e senza copia, quindi senza rumore):
riga a 1,9415 Hz sul solo lato +, larga 0,116-0,118 Hz; energia nei quarti 0,00 / 0,67 / 0,32 / 0,00;
spostamento fra sottobande B−A da −0,053 a −0,055 Hz; fase A−B da −2° a −9°.
Previsione: giusta su frequenza, lato, larghezza, pacchetto e spostamento (0,053 misurato contro 0,06 previsto).

**Confronto, fascia N2.**

| | vibrazione finta | picco vero | riflettore fermo finto |
|---|---|---|---|
| spostamento B−A | entro ±0,011 Hz | −0,023 Hz | −0,053 Hz |
| larghezza | 0,061-0,093 Hz | 0,095 Hz | 0,116-0,118 Hz |
| quarto più forte e ultimo | 0,45-0,74 e 0,02-0,10 | 0,48 e 0,02 | 0,67 e 0,00 |

Il picco vero sta in mezzo su spostamento e larghezza. I quarti non separano: anche una copia ferma spostata un poco
in distanza avrebbe il pacchetto anticipato, e la fase −46° fra le sottobande torna con uno spostamento di circa
0,02 Hz su un segnale centrato 6 s prima di metà ripresa (conto mio). Dal collaudo, l'errore sullo spostamento a
questo rapporto segnale/rumore è circa 0,009 Hz: −0,023 dista 2,4 errori dalla vibrazione e 3,1 dal riflettore fermo.
Avevo scritto che la prova della durata era passata: non separa, e lo correggo.
**Stato: indeterminato.** Una cosa però si può dire: la riga è stretta (0,095 Hz, cioè 3,7 righe), quindi non è un
oggetto fermo isolato oltre lo spigolo (darebbe una gobba larga quanto la striscia, 2 Hz). O è un moto, o è una
struttura che si ripete a 75 righe di passo.

### Dove nasce il picco (esplorativo, scritto prima di calcolare, 2026-11-10T12:40:52Z)

Contributo di ogni pixel di N2 alla riga a 1,953 Hz, proiettato sulla fase della riga. Se pochi pixel brillanti fanno
quasi tutta la riga, è un oggetto puntiforme (per esempio qualcosa a terra che cade nella stessa cella della faccia,
come un palo che oscilla); se servono migliaia di pixel, è distribuito. Riferimenti: vibrazione finta a 3,3 Hz e
copia ferma. Non ho una previsione.

### Dove nasce il picco: risultati (`log/passo3f_dove.log`)

Non si localizza. Su N2 vero a 1,953 Hz i contributi dei singoli pixel sono quasi tutti rumore: quote positive 6,61,
negative −5,61 (la riga è il piccolo resto di molti contributi a caso). Sul solo fondo a 3,7 Hz: 16,17 e −15,17.
Sui due riferimenti senza rumore (vibrazione finta e copia ferma) i contributi sono sparsi su tutta la striscia
(980 e 689 pixel per metà riga) e seguono la luminosità (correlazione 0,859 e 0,664); sul vero la correlazione è
0,080. Il gruppo più forte (colonna 266, righe 23-29, 3 pixel) vale l'11% della riga; nessun pixel la spiega da solo.
A 3,7 sigma questa prova non ha la forza per distinguere un oggetto puntiforme da un moto distribuito.

### Punto della situazione sul picco a 1,95 Hz (10/11, sera)

Vero in tutte e due le sottobande (Q 6,82 contro 3,40), locale (N2, poco N4, niente N3, N1, S1), stretto (0,095 Hz).
A metà strada fra vibrazione e struttura ferma ripetuta su spostamento fra sottobande e larghezza. Con questa ripresa
non si decide. Serve il passo 4 (grezzo del 16/9/2024): 31,8 s, satellite a nord-ovest (azimut 315,6°, incidenza
44,9°), cadenza che cambia anch'essa ogni 0,5 s esatti. Lì una struttura ferma cambia frequenza o sparisce, una
vibrazione persistente resta a 1,95 Hz.
File esplorativi su D: (`derivati/`): `tile_1004_cheope_sbA/B.npy`, `finto_cheope_ovest_sbA/B.npy`,
`finto_fermo_nord.npy` e `_sbA/B` (538 MB l'uno).

## Verifica prima del passo 4: abbiamo fatto tutto il possibile sulla ripresa del 4/10? (scritto prima di calcolare, 2026-11-10T13:05:29Z)

Due controlli che non avevo fatto, tutti e due sul dato già aperto, esplorativi.

**A. Censimento dei picchi.** Spettro largo 0,3-31 Hz di tutte le 9 regioni sui 2 lati (finora solo «N tutte» e S1).
Domanda: quanti picchi stretti alti come quello di N2 (3,66) ci sono in tutto? Se ce ne sono molti, a frequenze
qualunque, è una classe di strutture ferme e il picco a 1,95 Hz perde interesse. Guardo anche N2 a metà, doppio e
triplo di 1,953 Hz (una struttura che si ripete darebbe armoniche; una vibrazione di 70 µm no).
Attesa col solo rumore: su circa 18.000 punti indipendenti, 0,03 picchi sopra 3,66 (conto mio, exp(−x²) per punto).

**B. Asse dell'angolo di vista.** Un riflettore fermo a fianco dà una riga la cui frequenza segue la velocità con
cui gira la linea di vista, che ai bordi della ripresa è più bassa del 4% circa che al centro (conto mio, cos³ di
0,17 rad). Una vibrazione ha frequenza sua, costante. Rifaccio lo spettro due volte: sul tempo, e sull'angolo di
vista (dove un riflettore fermo dà una riga pura). R = altezza del picco sull'angolo diviso altezza sul tempo.
Riferimenti nello stesso giro, sommati al dato vero a 2,44 Hz dove N2 è pulita: vibrazione finta da 70 µm (20 fasi)
e copia ferma a +95 righe (20 fasi). Lettura: se gli intervalli 10-90% di R dei due riferimenti non si toccano e il
vero cade dentro uno solo, quella è la lettura; se si toccano, la prova non separa. Mi aspetto che separi poco
(R circa 1,0 per il fermo e 0,8 per la vibrazione), perché il pacchetto del fermo sta a metà ripresa dove la
differenza è minima.

**C. Zona piccola o striscia intera** (aggiunto 2026-11-10T13:08:28Z, prima di calcolare). La mappa per pixel del 3f
non aveva forza. Qui divido la striscia nord in 8, 16 e 32 pezzi lungo lo spigolo, ognuno coi suoi pesi e il suo
fondo. Se la riga nasce in una zona piccola, in quel pezzo sale molto (con 1/8 dei pixel circa 2,8 volte, conto
mio: stessa ampiezza, fondo più alto di radice di 8, ma la riga non è più diluita dagli altri 7 pezzi) e negli altri
sparisce. Se è distribuita, ogni pezzo ha circa 3,66 diviso radice di 8 = 1,3. Riferimenti: vibrazione finta di
tutto il corpo e 3 frequenze di solo fondo. Lettura: «zona piccola» se un pezzo supera 5 e supera di almeno 1,5
il massimo visto sul solo fondo; «distribuita» se nessun pezzo supera il massimo del solo fondo.
Serve anche per sapere a che quota sta, e quale punto del terreno cade nella stessa cella (un oggetto a terra che
oscilla, per esempio un palo, darebbe una riga vera ma non sarebbe la piramide).

**Geometria del 16/9, controllata sulle intestazioni dei due grezzi.** 4/10: satellite ad azimut 231,6°, incidenza
38,6°, ore 00:20 UTC. 16/9: azimut 315,6°, incidenza 44,9°, ore 21:57 UTC. Coseno fra la normale di ogni faccia e la
direzione del satellite: 4/10 ovest 0,867, sud 0,787, nord 0,179, est 0,099; 16/9 nord 0,834, ovest 0,826, est 0,049,
sud 0,041. Il 16/9 lo spigolo nord-ovest sta fra due facce illuminate: non è un bordo fra chiaro e scuro, e lì il
mio stimatore lavora col fondo del «lato non libero» (78-96 µm su una fascia, misurato il 4/10), contro 18-22.
Una vibrazione locale di 70 µm varrebbe meno di 1 volta il fondo. **Il passo 4 non può decidere sul picco di N2.**
Avevo scritto il contrario senza guardare la geometria del 16/9.

### A e B: risultati (`log/passo3g_ultime.log`)

**B, angolo di vista: non separa.** Col rumore vero, 20 fasi: vibrazione R 0,963-1,017 (10-90%), copia ferma
0,990-1,013. Gli intervalli si toccano. Vero: N2 0,968, «N tutte» 1,002. Me l'aspettavo debole, ed è nulla.

**A, censimento.** Su 18 spettri da 0,3 a 31 Hz, altezza sul fondo LOCALE: 9 picchi sopra 3,0, 3 sopra 3,3
(3,52 S1 lato + a 24,9 Hz; 3,46 S3 lato − a 5,24 Hz; 3,37 S3 lato + a 17,5 Hz), nessuno sopra 3,6.
Col solo rumore me ne aspettavo 0,3 sopra 3,3 (conto mio): la coda è più pesante, picchi da 3,4-3,5 capitano.
N2 lato libero a 1,953 Hz vale **1,70** sul fondo locale, contro 3,66 sul fondo delle bande di controllo.
Armoniche di N2: 1,59 a 0,977 Hz, 1,10 a 3,906, 0,34 a 5,859: niente.
Questo apre una lettura che non avevo considerato: intorno a 1,95 Hz il fondo è più alto che fra 3,1 e 7,9 Hz, e il
«picco» era alto solo perché lo misuravo contro il fondo sbagliato. Motivo fisico possibile: 1,95 Hz corrisponde a
76 righe, e la striscia è larga 78. Sotto 2,0 Hz il compagno di ogni pixel cade ancora dentro la parte brillante.
Ma la finestra del fondo locale (1 Hz per parte) prende anche la zona sotto 1,5 Hz, dove il fondo è 3,5 volte più
alto, e può esagerare. Va misurata la forma del fondo (scritto 2026-11-10T13:11:29Z, prima di calcolarla):
efficace e massimo di |V|/σ(controllo) a fette di 0,1 Hz fra 0,5 e 3,5 Hz, strisce nord e sud, lato libero.
Lettura: se le fette fra 1,5 e 1,9 Hz hanno un efficace sopra 1,5 e massimi sopra 3, il picco a 1,95 è l'inizio
della salita del fondo e la pista si chiude; se stanno intorno a 1 e sotto 2,5, il picco resta isolato.

### Forma del fondo e zone: risultati (`log/passo3i_fondo.log`, `log/passo3h_zone.log`)

**Fondo (3i).** Sul lato libero il fondo, in unità del fondo di controllo, sale andando sotto 2,0 Hz. N2: fra 2,0 e
3,0 Hz efficace 0,45-1,42; a 1,8 Hz 1,18 (massimo 2,09); a 1,7 Hz 1,80 (2,27); a 1,6 Hz 2,45 (3,43); a 1,5 Hz 1,59
(3,02); fra 1,0 e 1,3 Hz 2,9-4,2; sotto 1 Hz circa 5. «N tutte» uguale (3,06 e 3,15 a 1,5-1,6 Hz). Sul lato non
libero resta intorno a 1 ovunque. Motivo: la striscia è larga 78 righe (2,0 Hz); sotto, il compagno di ogni pixel
cade dentro la striscia stessa, che è brillante. Le strisce erano state disegnate per scarti di 78 righe o più
(paragrafo 16), cioè per la banda primaria: sotto 2,0 Hz il fondo di controllo non vale, e io ho misurato il picco
a 1,95 Hz proprio contro quello. Lettura fissata prima: 3 fette su 4 fra 1,5 e 1,9 Hz hanno efficace sopra 1,5 e 2
su 4 massimi sopra 3. Il picco (3,66) non è isolato: è il più alto di una famiglia di picchi da 3,0-3,4.

**Zone (3h).** Però la riga non è sparsa. In 32 pezzi: 4,97 nel pezzo delle colonne 336-344 (quota 43,7 m, 268 µm
equivalenti) e 3,48 in quello accanto (345-353, 40,4 m); gli altri 30 sotto 2,7. Sul solo fondo, 96 valori: massimo
2,15. In 8 pezzi 3,99, in 16 pezzi 3,85. Lettura fissata prima: «zona piccola» chiedeva più di 5: 4,97, al limite.
Sta in circa 18 colonne, cioè 4,5 m in distanza, a 40-44 m di quota sullo spigolo nord-ovest.

### Ipotesi dell'oggetto a terra (scritta prima di calcolare, 2026-11-10T13:15:17Z)

Ipotesi mia. Un oggetto verticale alto circa 6 m vicino al lato ovest (un palo, un lampione, un traliccio) occupa
4,7 m in distanza (6 × cos 38,6°) e nel radar cade nella stessa cella della faccia: un punto a quota h sulla faccia
ha la stessa distanza e lo stesso Doppler di un punto a terra spostato di h × 1,25 verso il satellite. Per h = 42 m
il punto a terra, conto mio da rifare col codice, sta circa 8 m a ovest della base e 50 m a nord dell'asse
est-ovest. Un palo che oscilla a 1,95 Hz di qualche decimo di millimetro sarebbe una vibrazione vera, ma non della
piramide. Prova: (1) trovo col codice il punto a terra che cade sulle colonne 336-353; (2) metto a fuoco il terreno
lì intorno a quote 0, 2, 4, 6, 8 m e cerco un bersaglio compatto e brillante; (3) se c'è, faccio la sua storia coi
suoi pesi. Un oggetto isolato su fondo scuro ha tutti e due i lati liberi: una vibrazione vera dà due righe, a
+1,95 e a −1,95 Hz, con le fasi che sommate fanno 180°; un compagno fermo dà una riga sola.
Lettura: «oggetto a terra che vibra» se c'è un bersaglio almeno 10 volte la mediana, e la sua storia ha le due
righe sopra 4 con somma delle fasi entro 40° da 180°. Se il bersaglio non c'è, l'ipotesi cade.

### Oggetto a terra: risultati (`log/passo3j_terra.log`)

Il punto a terra che cade sulla zona calda sta a ENU (−123,4; +45,8) m: 8 m a ovest della base, 46 m a nord
dell'asse (il conto a mano dava −123; +50). Messo a fuoco il terreno lì intorno (24 × 16 m) a 0, 2, 4, 6, 8 m:
massimo 166-200 volte la mediana a tutte le quote, ma non è un bersaglio solo: i 5 massimi stanno fra 164 e 200, e
la media vale 4,8 volte la mediana. Sono i punti brillanti della faccia stessa, che cade nelle stesse celle.
La messa a fuoco non distingue la quota (larghezza 0,06-0,09 m a tutte). La storia del punto più brillante non ha le
due righe: lato + 1,56, lato − 1,16 a 1,89 Hz; sul riquadro di 335 punti lato + 3,44 a 1,913 Hz, lato − 1,06,
somma delle fasi −83°. **L'ipotesi dell'oggetto a terra che vibra non è sostenuta.** La prova era debole per
costruzione: cercavo «il più brillante», ma lì i punti brillanti sono tanti e quello scelto sta a 5 m e a 6,6 m
dal centro della zona calda.

### Il fondo giusto per la prova a zone (scritto prima di calcolare, 2026-11-10T13:19:06Z)

Nella prova a zone ho confrontato il 4,97 con il fondo a 3,7, 4,9 e 6,7 Hz, dove il compagno cade fuori dalla
striscia. Ma a 1,93 Hz il compagno cade dentro. Il confronto giusto è con gli altri scarti dentro la striscia: per
gli stessi 32 pezzi, il massimo di |V|/σ(controllo) nelle fette 1,5-1,6, 1,6-1,7, 1,7-1,8, 1,8-1,9 Hz.
Lettura: se fra quei 128 valori ce ne sono più di 3 sopra 4,5, il 4,97 è uno di loro e la pista è chiusa.
Se nessuno supera 4, il pezzo delle colonne 336-344 resta anomalo.

### Il fondo giusto per la prova a zone: risultati (`log/passo3k_fondo_zone.log`)

Mediana dei 32 pezzi, massimo per fetta: 1,2-1,7 fra 2,0 e 2,6 Hz; 1,52 a 1,9; 1,68 a 1,8; 1,77 a 1,7; 2,00 a 1,6;
2,24 a 1,5; 2,4-3,3 fra 1,0 e 1,4 Hz. Massimo dei 32 pezzi: 2,2-3,5 fra 2,0 e 2,6 Hz; 4,97 a 1,9; 3,66 a 1,8; 4,45 a
1,7; 4,95 a 1,6; 4,72 a 1,5; 5,7-8,2 sotto 1,5 Hz. Nelle fette 1,5-1,9 Hz, 128 valori: 3 sopra 4,5 (4,95, 4,72,
4,69), 4 sopra 4. Lettura fissata prima: chiedeva «più di 3» sopra 4,5, sono 3 esatti. Al limite, ma il 4,97 non è
solo: a 1,5-1,6 Hz ci sono valori uguali in altri pezzi.
Il dato che decide è un altro e non l'avevo previsto: **lo stesso pezzo 336-344 è alto a tutti gli scarti dentro la
striscia** (3,34 a 1,5 Hz, 4,69 a 1,6, 3,15 a 1,7, 3,44 a 1,8, 4,97 a 1,9) **e torna normale sopra 2,0 Hz** (0,89,
1,18, 1,47). Il pezzo accanto, 345-353, uguale (4,45 a 1,7, 3,60 a 1,8, 3,48 a 1,9, poi 2,8 e meno). Una vibrazione
a 1,95 Hz non alza anche 1,5-1,8 Hz. Una zona con riflettori fermi e brillanti sì, a tutti gli scarti fino alla
larghezza della striscia, e poi basta.

## Conclusione della verifica (10/11/2026)

**Il picco a 1,95 Hz è struttura ferma, non una vibrazione.** Tre cose lo dicono insieme:
1. sta a 76 righe, cioè proprio dove finisce la striscia (78 righe): sotto 2,0 Hz ogni pixel ha il compagno dentro
   la striscia stessa, e il fondo sale (misurato, 3i);
2. la zona da cui viene (colonne 336-353, 40-44 m di quota) è alta a tutti gli scarti fra 1,5 e 1,9 Hz e normale
   sopra 2,0 (3k);
3. fra le due metà di frequenza si sposta nel verso del riflettore fermo (−0,023 Hz contro −0,053 del fermo finto
   e 0 ± 0,011 della vibrazione finta, 3c e 3e).
Errore mio: l'ho misurato contro il fondo delle bande di controllo (3,1-7,9 Hz), che sotto 2,0 Hz non vale. Le
strisce le avevo disegnate io per scarti di 78 righe o più (paragrafo 16) e non l'ho applicato leggendo il picco.
La banda esplorativa del protocollo sotto 2,0 Hz, con queste strisce, non è misurabile.

**Il passo 4 sul 16/9 non era il passo giusto.** Lì lo spigolo nord-ovest sta fra due facce illuminate e la
sensibilità scende di circa 4 volte. E il protocollo lo chiede solo dopo un «rilevato», che non c'è stato.

**Cosa resta valido.** Esito sigillato: sul bordo nord della faccia ovest, a 2,06-2,60 Hz, nessun moto sopra 60 µm
(sinusoide) o 150 µm (banda stretta). Fra 2,0 e 31 Hz nessun picco in nessuna striscia.

**Cosa si può ancora fare coi dati aperti, e quanto vale** (stime mie, non misure): altri bordi della stessa ripresa
(spigolo sud-est della faccia sud), Chefren e Micerino, i bordi buoni del 16/9 (spigoli sud-ovest e nord-est).
Mettendo tutto insieme la soglia scenderebbe da 60 a 30-40 µm. Non cambia l'ordine di grandezza.

**Cosa non sappiamo, ed è la cosa che decide:** di quanto si muove davvero la piramide. ElGabry et al. 2026 hanno
registrato 15 minuti in 37 punti con un accelerometro (OYO McSEIS-MT NEO, 2,0 V/g, 0,1-200 Hz) ma pubblicano solo i
rapporti H/V; i dati sono «a richiesta agli autori». L'ampiezza assoluta a 2,0-2,6 Hz sulle pietre esterne è nei
loro file. Con quel numero si sa se un satellite può vederla oppure no.
