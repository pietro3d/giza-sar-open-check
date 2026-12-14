# Passo 2, prima parte: la catena dal grezzo all'immagine è giusta? (9-10/11/2026)

Scritto il 10/11/2026 alle 01:40, prima di calcolare qualunque spettro e prima del secondo sigillo. Senza Codex.
Ogni numero viene da un log in `/mnt/d/giza_sar_dati/capella/derivati/log/` (nome fra parentesi), riletto prima di
scriverlo. Dove c'è scritto «conto mio» o «ipotesi mia» la cosa non sta in nessuna fonte aperta.

**Cheope non è stata toccata.** Il tassello `tile_1004_cheope.npy` esiste (è il grezzo ritagliato, non uno spettro), ma
tutte le misure qui sotto sono su terreno e necropoli. Nessuno spettro nel tempo lento è stato calcolato, su niente.

## 1. Cosa è stato costruito

- **Tasselli** (`tiles.py`): per ogni impulso lettura coniugata, `AmpSF`, correzione del moto sul centro del tassello,
  trasformata lungo la frequenza, ritaglio di 2.048 celle di distanza (0,249827 m l'una). Nel tempo lento media pesata
  con una finestra di Hann di 4 ms, uscita a 1.000 Hz, 32.865 campioni, gli 8 impulsi vuoti a peso zero, tempo vero
  (baricentro) salvato per ogni campione. 9 tasselli: cheope, nordovest, sudest, pianoro_ovest, cim_ovest, cim_est,
  chefren, micerino, srp.
- **Retroproiezione** (`bp.py`): ogni punto dell'immagine somma i campioni lenti al proprio ritardo, con la fase alla
  portante del centro banda (9.599.989.711,93 Hz, λ 0,0312284 m). Tre correzioni a richiesta: `t`, `c`, `q` (sotto).
- **Confronto con la SLC di Capella** (`slcgeo.py`, `leggi_slc.py`): solo come controllo di posizione, mai per la fase.

## 2. Deviazioni dal protocollo sigillato (dichiarate qui, prima di qualunque spettro)

1. Il protocollo dice «impulso per impulso». I tasselli sommano circa 10 impulsi per campione (da 10.196,6 Hz a
   1.000 Hz). Conto mio: 0,6168 Hz di Doppler per metro in azimut, quindi ±810 m senza ambiguità, perdita di 0,9 dB a
   ±160 m dal centro del tassello, repliche a -43 dB. Le bande del protocollo (fino a 8 Hz) stanno molto sotto i 500 Hz.
2. Il termine empirico `q` (paragrafo 6) non era previsto.
3. Due file esterni pubblici, scaricati su D: il modello di quota Copernicus GLO-30 di Giza
   (`/mnt/d/giza_sar_dati/dem_copernicus/cop30_N29_E031.tif`, 45 MB, bucket aperto `copernicus-dem-30m`) e il geoide
   EGM2008 (`/mnt/d/giza_sar_dati/geoide_proj/us_nga_egm08_25.tif`, 80 MB, `cdn.proj.org`). Servono solo a dare la quota
   del terreno alle finestre di controllo. Scaricate anche testa e coda del prodotto SICD della stessa ripresa, per
   leggerne l'XML (`sicd_1004_coda/sicd_1004.xml`).
4. `cim_ovest` e `cim_est` sono necropoli (monumenti bassi), fuori dalla definizione sigillata di terreno. Qui servono
   solo a controllare il fuoco. Non entrano nella statistica del passo 3.
5. La finestra attorno al punto di riferimento (`srp`) non si può usare per il fuoco: il modello di quota lì dà
   90,48 m contro 83,87 del file di Capella, con rilievo di ±10 m (`passo2q_dem.log`), e sta circa 120 m a sud del
   centro di Chefren (ipotesi mia: ci cade sopra il ribaltamento della piramide).

## 3. Convenzioni e posizione

- Segno: nel file `SGN` vale +1. Leggendo coniugato, la mia immagine combacia con la SLC coniugata (coerenza 0,226) e
  non con la SLC com'è (0,034) (`passo2i_confronto.log`).
- Senza correzioni la mia immagine sta 12,98 colonne (3,243 m lungo la linea di vista) più in là della SLC, con
  correlazione delle intensità 0,924 (`passo2g_scarto.log`). Il file lo spiega quasi tutto: ritardo troposferico
  dichiarato 5,5807 m andata e ritorno, costante su tutti gli impulsi, più una costante di 0,45 m. (5,5807 + 0,90)/2
  = 3,240 m = 12,97 colonne (`passo2o_riferimento.log`).
- Con `t` e `c` lo scarto residuo in colonne sulle 3 finestre di terreno è +1,10, +0,80, +1,35 contro 1,80 attese
  dalla sola costante di 0,45 m (`incrociato_2r.log`). Restano 0,1-0,25 m in distanza non spiegati. **Aperto.**

## 4. Le tre correzioni

**`c`, accoppiamento fra distanza e Doppler dell'impulso.** Le immagini fatte coi primi 3 s e con gli ultimi 3 s della
ripresa non cadevano nello stesso posto in distanza: +0,82...+1,06 m al suolo su 6 tasselli (`deriva_*_0.log`). Conto
mio dal valore `aFRR1` del file (2,08585e-12, costante) per la velocità radiale (da -877 a +892 m/s): +0,887 m. Con la
correzione lo scarto scende a -0,05...+0,19 m (`deriva_*_0_c.log`).

**La portante è giusta.** Un errore dello 0,52% sulla portante darebbe -1,78 m a nordovest, -1,11 m sul pianoro,
+1,65 m a sudest: misurati -0,05, +0,01, +0,06. Controllo positivo: spostando di proposito la portante di ∓50 MHz lo
scarto previsto è ±1,787 m, quello misurato +1,764 e -1,762 (`deriva_nordovest_-50e6.log`, `_50e6.log`).

**`t`, troposfera che cambia con l'elevazione.** Capella toglie un ritardo costante; il satellite però guarda il sito
da 50,5° a 51,4° di elevazione e il ritardo vero cambia lungo la ripresa. Modello: ritardo zenitale 2,1813 m diviso
il seno dell'elevazione. Previsto 82,6 f², misurato fra la mia immagine e la SLC 82,25-82,49 f², residuo 0,043 rad
(`passo2j_troposfera.log`, `passo2i_confronto.log`). f è la frequenza d'azimut in cicli per riga della SLC.
La differenza fra le mie immagini con `c` e con `tc`, dallo spettro incrociato su 3 finestre: 152,3, 155,6 e 153,0
contro 152,2-153,4 previsti (`incrociato_2r.log`, `passo2n_parabole.log`).

**Quota.** Conto mio dalla geometria (`passo2p_quota.log`): un punto a quota h sopra il piano su cui si mette a fuoco
si sposta di 1,2536·h in distanza al suolo, prende una parabola di 3,010 f² per metro e una deriva in azimut fra
inizio e fine di 0,0290 m per metro. Verifica coi dati: deriva misurata su 5 tasselli contro la loro quota nel modello
Copernicus, pendenza 0,0268 ± 0,0029 m per metro (`passo2q_dem.log`).

## 5. Lo 0,52% di scala in azimut fra la mia immagine e la SLC

Sulla finestra `srp` la mia immagine e la SLC si allontanano di 5,208 righe ogni 1.000 (`passo2k_blocchi.log`). Sulle
finestre di terreno lo scarto in righe è +52...+54 a 10.484 righe dal centro della SLC, +68...+71 a 11.906, -15...-16 a
-3.518 (`incrociato_2r.log`): fra 0,43% e 0,60%. Non viene dalla mia catena (portante verificata sopra, e la scala di
una retroproiezione la fissano le posizioni del satellite). Dall'XML del prodotto SICD: algoritmo PFA, nessuna
autofocalizzazione, piano obliquo, pesatura uniforme. **Aperto**: non so perché la griglia della SLC non sia metrica
al mezzo per cento. Ricordo, senza aver aperto una fonte, che il PFA deforma la geometria lontano dal centro scena.
Il testo della specifica CPHD su `aFRR1` e `TDTropoSRP` non l'ho letto e non lo cito.
Conseguenza pratica: le posizioni si prendono dalla geometria vera (retroproiezione), non dai pixel della SLC.

## 6. Il termine empirico `q`

Con `t` e `c` alla mia immagine restava una parabola di fase lungo l'apertura, uguale su 3 finestre di terreno diverse
per quota e posizione: nitidezza massima togliendo -28,8, -26,6 e -28,0 f² (entropia -30,8, -25,7, -34,0)
(`nitidezza_2r.log`). Vale 5,1-5,2 rad ai bordi dell'apertura, cioè 12,8 mm di percorso su 32,87 s. **Non so da dove
viene.** Equivalenti, conti miei: 9,6 m di quota comune, oppure 1,14 m di distanza costante, oppure 4,9 mm/s di velocità
lungo l'orbita. L'ho tolta così com'è misurata (`K_RES = -29` in `bp.py`).

Verifica dopo la correzione (10/11, 01:12-01:30):

| Finestra | nitidezza, momento quarto | nitidezza, entropia | mia meno SLC, prima | dopo |
|---|---|---|---|---|
| necropoli ovest | -6,2 | -3,0 | -48,6 | -19,9 |
| pianoro ovest | +2,4 | +3,4 | -206,4 | -177,6 |
| necropoli est | +0,8 | -4,8 | +44,2 | +73,2 |

(`nitidezza_2r_tcq.log`, `incrociato_2r_tcq.log`; per la necropoli est valgono le strisce, la finestra intera ha coerenza
0,05.) La nitidezza ora ha il massimo a zero entro 6 f², e lo spettro incrociato si è spostato di 28,7, 28,8 e 29,0.

**La seconda misura non torna del tutto.** La deriva in azimut fra inizio e fine, alle quote del modello Copernicus:

| Tassello | con `tc` | con `tcq` |
|---|---|---|
| necropoli est | -0,353 m | -0,079 m |
| necropoli ovest | -0,363 m | -0,088 m |
| pianoro ovest | -0,446 m | -0,168 m |
| nordovest | | -0,149 m |
| sudest | | -0,181 m |

(`deriva_*_dem_tc.log`, `deriva_*_dem_tcq.log`.) La correzione sposta di +0,274...+0,278 m, come previsto (0,283). Ma
resta una deriva media di -0,13 m, che letta come parabola vale -14 f² e letta come quota vale 4,6 m. Le due misure
(nitidezza e deriva) differiscono quindi di circa 0,1 m di deriva. Non so quale delle due abbia ragione: l'accuratezza
verticale del modello Copernicus non l'ho aperta. **Aperto.** Tengo -29, che è il valore dove l'immagine è più nitida.

Perché non tocca la prova: è un termine lento (una parabola su 32,87 s, sotto 0,1 Hz) e comune a tutta la scena. La
prova guarda la differenza piramide meno terreno fra 2,0 e 2,6 Hz.

## 7. Cosa si è visto della SLC di Capella (misura mia su 3 finestre, lettura mia)

La SLC è più nitida se le si toglie una parabola di +14 f² sulla necropoli ovest (1,64 m sopra il centro scena), +174
sul pianoro (28,44 m sopra), fra -82 e -128 sulla necropoli est (14,54 m sotto, misura rumorosa) (`nitidezza_2r.log`).
Cioè la SLC è a fuoco su un piano, e quello che sta sopra o sotto è sfocato in azimut, tanto più quanto più è lontano
dal piano. Sulle 3 finestre la pendenza va da 6 a 9 f² per metro; il mio conto per una retroproiezione dà 3,01. La
differenza non l'ho spiegata, e 3 finestre non bastano a separare l'effetto della quota da quello della posizione.

Conseguenza, lettura mia: le facce di Cheope salgono di 138 m. Sul piano, a quella quota il mio conto dà 415 f² e una
sbavatura in azimut di 4 m fra inizio e fine della ripresa (`passo2p_quota.log`), contro righe da 0,042 m. Nella SLC la
parte alta della piramide non è a fuoco. Col grezzo ogni punto si mette a fuoco alla sua quota vera: è il vantaggio che
il 12/10 non avevamo.

## 8. Cosa manca prima del secondo sigillo

1. Immagini delle facce di Cheope e del terreno a piena apertura, ognuna alla sua quota, e controllo della posizione
   assoluta contro la geometria sigillata l'11/10. Sono immagini di intensità: non mostrano lo spettro nel tempo lento.
2. Scelta dei punti e delle regioni dalla geometria.
3. Messa a punto dello stimatore coi bersagli finti del protocollo, soglia, secondo sigillo.

Fino al secondo sigillo sulla piramide vera non si calcola niente fra 1,7 e 2,9 Hz.

## 9. Come il radar vede le facce, e i limiti che ne vengono (10/11, scritto prima di toccare Cheope)

Da soli tempi e posizioni degli impulsi e dalla geometria sigillata l'11/10, senza un campione del segnale
(`passo2s_geometria.py` e `geometria_facce.log`; `passo2s_validita.py` e `validita_facce.log`).

Il satellite sta a sud-ovest: azimut 245,82° all'inizio, 231,60° a metà, 217,37° alla fine, incidenza 38,62° a metà.
Con la regola sigillata (incidenza locale fino a 60°) le facce illuminate sono due.

| Faccia | Incidenza locale (inizio, metà, fine) | Illuminata | Area nell'immagine per unità di area in pianta |
|---|---|---|---|
| ovest | 21,08° 29,86° 38,71° | sì | 0,1554 |
| sud | 47,04° 38,04° 29,04° | sì | 0,0065 |
| nord | 74,25° 79,76° 85,49° | no | 1,2417 |
| est | 88,87° 84,37° 80,06° | no | 1,4036 |

Tutte e quattro sono rovesciate: la cima cade più vicina al radar della base.

**Faccia ovest.** Si vede, schiacciata: a riga costante tutta la faccia sta in 87 colonne. Una colonna vale 2,26 m di
faccia (1,60 m di quota), una riga 0,217 m. Limiti:
- nello stesso pixel della faccia cade anche il terreno fra 0 e 27,3 m a ovest dello spigolo di base, e in parte la
  faccia nord, che il radar prende di striscio;
- la curvatura dell'apertura separa lungo la normale al piano obliquo con una larghezza di 16,0 m a metà potenza
  (-10,1 dB a 20 m). Verso l'interno della faccia fa 1,54 m. Il nucleo a gradoni sta qualche metro dentro i piani di
  Petrie, quindi l'immagine si fa su più piani paralleli spostati verso l'interno.

**Faccia sud.** Contiene la normale al piano obliquo entro 0,23°: nell'immagine diventa una linea. Tutti i punti di una
striscia che sale in diagonale sulla faccia cadono nello stesso pixel, e li separa solo la curvatura dell'apertura: sulla
griglia (riga, quota) la risposta scende di 3 dB su 10,0 m di quota, vale -7,0 dB a 10 m e ancora -11,7 dB a 30 m. Le
fasce di altezza del protocollo sono alte 34,6 m: **sulla faccia sud le fasce si mescolano.** La faccia sud si riporta
quindi separata dalla ovest, e il criterio «cresce con la fascia di altezza» si legge sulla ovest. Come conta la sud si
fissa al secondo sigillo, prima di qualunque spettro.

**Il tassello regge.** Per angoli, spigoli e cima la media di 4 ms perde al massimo 0,90 dB (angoli nord-ovest e
sud-est), e le celle di distanza vanno da -456 a +148 su ±1.000 disponibili.

**Cosa si calcola adesso su Cheope** (`passo2s_facce.py`, correzioni `tcq` come sul terreno): solo immagini a piena
apertura, cioè la somma su tutti i 32,87 s, la parte ferma di ogni punto. Ovest sui pixel della SLC portati sul piano
della faccia; sud sulla griglia (riga, quota). Piani di Petrie e piani paralleli più interni. Servono a tre cose:
controllare la posizione assoluta contro la geometria sigillata, misurare quanto la faccia sta sopra il terreno che le
cade addosso, scegliere i punti brillanti e la profondità a cui stanno.

**Cosa non si guarda prima del secondo sigillo.** Un punto che vibra a frequenza f lascia nell'immagine due copie
deboli spostate in azimut di f diviso 0,590-0,617 Hz per metro (misurato qui sugli angoli della base): per 1,7-2,9 Hz
fra 2,8 e 4,9 m, cioè fra 65 e 117 righe. Sulle immagini di Cheope non si calcolano correlazioni lungo le righe a quegli
scarti e non si esaminano i lobi dei punti brillanti oltre ±50 righe. Nessuno spettro nel tempo lento di punti della
piramide. La scelta dei punti e della profondità usa solo l'intensità.

## 10. Prime immagini delle facce (10/11) e cosa si calcola adesso

Piani di Petrie, rientro 0, correzioni `tcq` (`facce_ovest_r0.log`, `facce_sud_r0.log`, `vedi_ovest_r0.log`,
`vedi_sud_r0.log`, figure in `derivati/fig/faccia_ovest_r0.png` e `faccia_sud_r0.png`). Solo intensità.

**Ovest.** 196.218 punti dentro il contorno di Petrie. Intensità media 4,018e4 contro 3.691-4.703 delle tre finestre di
terreno: +9,3…+10,4 dB (mediane +9,7…+10,9). Fasce di altezza, rispetto alla media della faccia: -0,50, +0,70, -0,10,
-0,18 dB dal basso; la metà sud è più chiara della nord di 0,7-1,35 dB in ogni fascia. Margini: -2,88 dB oltre lo spigolo
nord-ovest, -10,19 oltre il sud-ovest, -5,60 sotto la base, -5,36 sopra il tronco.
- Base: il profilo sale da -8,0 dB (z del piano -3,2 m) a circa -3 dB fra +3,2 e +11,2 m, poi fa un gradino e arriva a
  0 dB a +14,4 m.
- Spigolo sud-ovest: una cresta chiara fra 2,5 e 0,5 m dentro lo spigolo di Petrie (+9,1, +7,2, +5,1, +0,9…+3,6 dB dalla
  fascia bassa all'alta), poi il crollo a -3,4…-11,8 dB mezzo metro fuori.
- Spigolo nord-ovest: nessun bordo netto, una discesa lenta che comincia sullo spigolo di Petrie (-4,5…-5,9 dB a 4,5 m
  fuori).
- Punti brillanti: 2.336 massimi locali. Dei primi 400: 147, 156, 73, 24 per fascia dal basso. Contrasto mediano
  11-13 dB; oltre 15 dB: 17, 2, 3, 0; nessuno oltre 20 dB. I più forti stanno lungo lo spigolo sud-ovest.

**Sud.** 165.312 punti, media 1,442e5: +14,9…+15,9 dB sul terreno (tutta la faccia cade su una linea). Fasce: -2,22,
+0,51, +1,65, +1,67 dB; la metà est della fascia bassa sta a -4,87. Spigolo sud-ovest: discesa lenta, da +2…+4 dB a
15-20 m dentro fino a -3,6 (fascia bassa)…-16,6 dB (fascia alta) a 4,5 m fuori. Spigolo sud-est: nessun bordo.

**Lettura mia, da verificare coi conti qui sotto.**
- Chi riflette non sta sul piano di Petrie ma più dentro (il rivestimento non c'è più). Un punto a profondità d sotto il
  piano ovest compare, sulla griglia del piano di Petrie, spostato di 10,36·d lungo la normale al piano obliquo
  (conto: 15,54 m per 1,5 m di rientro, verificato sulla griglia). Il gradino a +13…+14 m nel profilo della base e la
  cresta dentro lo spigolo sud-ovest non si leggono come posizioni finché non si conosce d.
- Il margine di 4 m sotto la base era troppo stretto per vedere dove finisce la faccia.
- L'immagine sud a rientro 0 è una fetta dove la pietra non c'è: quello che si vede è la coda di chi sta più dentro.
- Per la prova di vibrazione la profondità esatta conta poco: un errore lungo la normale lascia sulla storia del punto
  una parabola lenta (sotto 0,1 Hz), lontana dalla banda. Conta invece sapere se un punto brillante sta sulla faccia o
  sul terreno che cade nello stesso pixel, e a che quota: questo lo dice il fuoco.

**Cosa si calcola adesso** (`passo2s_facce.py`, modalità nuove `ovestL` e `suoloL`; solo immagini a piena apertura, solo
intensità, restano tutti i divieti del paragrafo 9):
1. Ovest, stessi 448.900 pixel per ogni piano (margini: 15 m oltre gli spigoli, 64 m sotto la base, fin sopra
   l'apice), rientro da -0,75 a +4,5 m a passi di 0,75 (8 piani; la profondità di fuoco è 1,54 m). Per ogni pixel
   l'intensità in funzione del rientro dà la profondità di chi riflette.
2. Gli stessi pixel messi a fuoco sul piano orizzontale del pavimento (quota 0 della geometria sigillata, 75,0 m
   sull'ellissoide): quanto c'è di terreno in ogni pixel della faccia.
3. Sud, griglia (riga, quota) con passo 5 m in quota (la risoluzione è 10 m), rientro da -1,0 a +5,0 m a passi di 0,2
   (31 piani; una colonna vale 0,197 m di rientro, conto mio dalla linea di vista a metà ripresa).
4. Righello: distanza in righe fra gli spigoli nord-ovest e sud-ovest nella mia immagine e nella SLC di Capella, contro
   i 230,35 m di Petrie. È la prova per lo 0,52% del paragrafo 5.

Condizioni del tassello sulle griglie larghe (calcolate, solo geometria): celle di distanza da -519 a +205 su ±1.000;
perdita della media di 4 ms al massimo 1,46 dB all'estremo del margine nord, 0,87 dB dentro il contorno di Petrie.

## 11. Cosa hanno dato le pile, e come si misura adesso (10/11, scritto prima di costruire lo stimatore)

Solo intensità di immagini a piena apertura. Nessuno dei divieti del paragrafo 9 è stato toccato.

**Ovest, 8 piani più il pavimento** (`pila_ovest.log`, figura `fig/pila_ovest.png`).
- La premessa del punto 1 del paragrafo 10 era sbagliata, ed era mia. L'intensità media della zona centrale è la stessa
  su tutti i piani: da +9,48 a +9,51 dB sul terreno (media delle 3 finestre 4.218), +9,50 a fuoco sul pavimento. Una
  superficie fatta di granuli, sfocata, resta una superficie di granuli con la stessa media. Il rientro di massimo per
  pixel non dice niente (mediana fra +1,54 e +2,03 m, dal 19 al 35% dei pixel al bordo della pila) e il rapporto fra
  faccia e pavimento sta fra +0,04 e +0,23 dB. La profondità si legge solo dai bordi.
- Punti brillanti: 2.108 massimi locali, contrasto mediano +5,9 dB, 62 oltre 10 dB, nessuno oltre 15 dB. Sulla faccia
  ovest non c'è un riflettore puntiforme dominante: sono picchi di granuli.

**Ovest, bordi e statistica, mia immagine contro la SLC** (`bordi_ovest.log`, figura `fig/bordi_ovest.png`).
- Zona centrale, 93.762 pixel: faccia +10,01 dB sul terreno, ombra oltre la base -3,22, faccia su ombra +13,24 dB.
  Nella SLC +10,19, -2,90, +13,09. Le due immagini danno gli stessi livelli entro 0,3 dB.
- Granuli sulla faccia: media su mediana 1,599 (granuli puri 1,443), momento quarto 2,338 (2), oltre 5 volte la media
  1,398% (0,67%). Correlazione dell'intensità lungo le righe 0,173 a 1 riga, 0,053 a 12, zero da 32 in poi; lungo le
  colonne 0,064 a 1 colonna.
- Spigolo sud-ovest: cresta di +8,2 dB a 0,88 m dentro lo spigolo di Petrie, larga da -1,78 a -0,40 m a -3 dB; fuori
  -13,2 dB. Salto di circa 21 dB in meno di 2 m. Nella SLC +6,7 dB a -1,12 m, larga da -2,89 a -0,21.
- Spigolo nord-ovest: -3 dB a +3,23 m, -6 dB a +5,66, fondo -13,05 dB. Nella SLC -3 dB a +13,02 e fondo -4,68.
- Base: -9, -6, -3, -1 dB a z = -2,2, +0,8, +9,8, +13,9 m. Nella SLC a +3,0, +6,6, +15,1, +19,3.
  **Aperto**: il ripiano a circa -3 dB fra z = +2 e +12 m non l'ho spiegato.

**Il righello dello 0,52%** (`passo2u_righello.py`, `righello_2u.log`, sola geometria). Spostando ogni riga dello
0,5208% della sua distanza dal centro scena, sul piano di Petrie viene: base +2,2…+5,1 m (al centro +3,6), spigolo
nord-ovest +6,1…+9,2 m, sud-ovest -0,5…-0,6 m. Misurato fra SLC e mia immagine: base +5,2…+5,8, nord-ovest +8,0…+10,1
(sulla SLC quel bordo non ha un fondo scuro, la soglia è mal definita), sud-ovest -0,2…-1,2. Verso giusto, e fra il 60
e l'85% della misura su base e nord-ovest. Il resto, 1,5-2,5 m, non l'ho spiegato; nella SLC la parte alta è sfocata
(paragrafo 7). Resta la conseguenza del paragrafo 5: le posizioni si prendono dalla retroproiezione.

**Sud, 31 piani** (`pila_sud.log`, figura `fig/pila_sud.png`; 49.816 punti comuni a tutti i piani).
- Massimo **+19,07 dB sul terreno a d = +0,60 m** dentro il piano di Petrie, largo 1,10 m a -3 dB (da +0,08 a +1,18;
  un punto solo sarebbe largo 0,17 m). A d = -1,0 m +5,1 dB, a +3,0 +3,9, a +5,0 +1,3.
- Per quota il massimo va da +17,47 dB (z 2,5 m) a +20,20 (z 82,5), con d fra 0,47 e 0,70 m. Per blocchi di 11 m lungo
  la linea d sta fra +0,29 e +0,89 (un blocco al margine est a +2,94, con soli +4,8 dB).
- Metà ovest larga 1,01-1,47 m, metà est 0,77-0,84 (fascia alta est 1,29).
- Granuli al massimo: media su mediana 1,611, nessun pixel oltre 20 volte la media. Anche qui granuli, non punti.
- **Aperto**: a d = -1 m il livello sale con la quota (+0,6 dB a z 2,5, +11,5 a z 102,5) e nella metà ovest alta restano
  +9,7 dB a d = +3 m. Lettura mia, non verificata: è la faccia ovest che cade negli stessi pixel vicino allo spigolo.

**Cosa NON dice d = +0,60 m.** Non è uno spessore di rivestimento. Vale se il pavimento sta a 75,0 m sull'ellissoide,
che nel dossier è uno scenario dichiarato e non una misura (`GEOMETRIA_E_PROTOCOLLO.md`), se il centro è quello di Dash
e Paulson 2018 e se la distanza assoluta della mia catena è giusta. Un pavimento più basso di 1 m sposta d di +0,618 m,
un centro più a nord di 1 m lo sposta di -0,786 m (`lobi_2u.log`, punto 3).

**Dove cadono le copie di un punto che vibra** (`passo2u_lobi.py`, `lobi_2u.log`: solo tempi e posizioni degli impulsi).
Lo spostamento vale 0,02511-0,02598 Hz per riga (media 0,02568): 66,2 righe a 1,7 Hz, 77,9 a 2,0, 89,5 a 2,3, 101,2 a
2,6, 112,9 a 2,9, poi 128,5 a 3,3, 183,0 a 4,7 e 284,2 a 7,3 Hz, con una sbavatura da 2,3 a 9,8 righe perché il passo
cambia lungo la ripresa. Sulla faccia sud una riga a colonna costante vale 25,972 mm di d: le copie della linea a
d = 0,6 m cadono a 0,6 ± 1,72 m (1,7 Hz), ± 2,93 (2,9 Hz), ± 3,34 (3,3 Hz), ± 4,75 (4,7 Hz), ± 7,38 (7,3 Hz).

**Dichiarazione.** La pila sud copre d da -1 a +5 m. Fra +2,3 e +3,5 m contiene quindi il punto dove cadrebbero le
copie in banda della linea sud, e io ne ho guardato l'intensità media prima di saperlo (il conto dei lobi è venuto
dopo). Lì il livello è 15 dB sotto il massimo. Una copia vale in potenza (2π·a/λ)², con a l'ampiezza: per arrivare a
-15 dB servono circa 0,9 mm. Quello sguardo quindi non può aver scoperto niente alla scala del micron, ma l'ho avuto e
lo scrivo. Da qui in poi su quei piani non si calcola altro prima del secondo sigillo.

**Cosa cambia per la misura** (lettura mia, ipotesi finché non la misuro sui bersagli finti).
- Le facce sono granuli senza punti dominanti. La «fase comune» del protocollo non si può prendere dalla storia di
  singoli punti nel tempo lento. Sotto-aperture corte non servono: su una superficie di granuli due sguardi diversi
  hanno granuli indipendenti.
- Un moto comune β·sin(2πft + ψ) di una regione aggiunge all'immagine due copie della regione stessa, di ampiezza β/2,
  spostate di ± le righe scritte sopra. Su granuli uniformi la copia cade su granuli uguali e non si distingue. Si
  distingue solo dove l'immagine ha un contrasto forte in azimut: la linea sud (15 dB sopra il punto dove cadono le
  copie) e lo spigolo sud-ovest della faccia ovest (21 dB). Poco il bordo nord-ovest e la base.
- Stimatore: per ogni frequenza e ogni regione si costruisce dall'immagine la sagoma della copia (la regione spostata
  e sbavata come vuole la geometria) e si proietta l'immagine sulla sagoma, per i due lati. I due lati devono dare lo
  stesso moto (uno è il coniugato dell'altro col segno cambiato). La stessa cosa sul terreno, e si sottrae. È la misura
  sigillata (fase comune della piramide meno quella del terreno) scritta nell'immagine invece che nel tempo lento:
  **deviazione dichiarata**, la sesta.
- Previsione, conto mio: con 15 dB di contrasto e circa 25.000 celle indipendenti sulla linea sud (stima mia) il rumore
  sulla copia è 10^(-15/20)/√25.000 = 1,1e-3, cioè 5,6 µm a 1 sigma su un lato e 4 µm sui due. La soglia «19 volte su 20» uscirà
  fra 10 e 20 µm. Se è così sta sopra 1 µm, e per il protocollo «il limite non dice niente sul loro metodo, e si
  scrive così». Lo decide la misura sui bersagli finti, non questo conto.

**Cosa si calcola adesso, prima del secondo sigillo.**
1. ~~L'operatore diretto (da una scena al grezzo), aggiunto di `retroproietta`, per iniettare bersagli finti nel
   grezzo.~~ **Corretto il 10/11, paragrafo 12, prima di calcolare:** per il moto comune di una regione l'operatore
   diretto non serve, basta la retroproiezione con pesi complessi sugli impulsi. Resta solo per il punto singolo.
   Bersagli: punto singolo e moto comune di una regione, sinusoide e rumore a banda stretta (Q 5, 10, 20), da 100 a
   0,03 µm.
2. Taratura sul terreno alle frequenze in banda (2,0, 2,3, 2,6 Hz) e a quelle di controllo.
3. Sulla piramide bersagli finti solo a 3,3, 4,7 e 7,3 Hz, come da protocollo. Per questo servono piani della faccia
   sud fino a d = 0,6 ± 7,4 m e sulla ovest le correlazioni lungo le righe a 128,5, 183,0 e 284,2 righe (con la
   sbavatura: 124-133, 177-189, 274-294). **Restano vietati sulla piramide gli scarti fra 62 e 119 righe** e, sulla
   sud, ogni uso dei piani a meno di 3,1 m dal massimo che non sia la sagoma stessa.
4. Regioni dalla geometria (paragrafo 9), soglie, criteri: tutto nel secondo sigillo, poi il passo 3.

## 12. Le funzioni nuove e lo stimatore (10/11, scritto prima di calcolare lo stimatore sul terreno)

**Perché non serve l'operatore diretto.** Un moto comune β·sin(2πf₀t + ψ) moltiplica ogni impulso della regione per
exp(iβ·sin(...)), cioè 1 + (β/2)·e^(iψ)·e^(2πi f₀ t) - (β/2)·e^(-iψ)·e^(-2πi f₀ t) al primo ordine. La retroproiezione è
lineare negli impulsi: le due copie sono la stessa retroproiezione fatta con pesi complessi e^(±2πi f₀ t). Per un moto
comune di tutta la finestra il bersaglio finto si mette impulso per impulso nel grezzo, esatto, senza modello.

**Aggiunte a `bp.py`** (`retroproietta` non è stata toccata): `_contributi` (il contributo di ogni impulso a ogni punto),
`retroproietta_pesi` (pesi complessi per impulso), `retroproietta_serie` (somme a blocchi di 16 impulsi, 16,000 ms,
2.054 blocchi: la storia di ogni punto nel tempo lento; **mai sulla piramide prima del secondo sigillo**).
Prova su 1.500 punti di terreno della necropoli ovest (`passo2v_prova_serie.py`, `prova_serie_2v.log`):
1. pesi uniformi contro `retroproietta`: scarto 0;
2. somma dei blocchi contro `retroproietta`: 3,86e-3, tutto dell'unico impulso di coda scartato (contro i primi 32.864
   impulsi lo scarto è 8,3e-7);
3. immagine spostata a 3,3 Hz, dalla serie a blocchi contro i pesi esatti: guadagno 0,9953 (atteso 0,9954), fase -0,16
   gradi, residuo 7,9%. Conto mio sul residuo: è il dente di sega dei pesi dentro il blocco, 2π·f·T/√12 = 9,6% a 3,3 Hz
   se il terreno spostato di multipli di 62,5 Hz ha la stessa potenza. In potenza è meno dell'1% del fondo;
4. l'immagine spostata a 3,3 Hz ha la potenza dell'immagine (+0,60 dB) e non le somiglia (correlazione 0,019, per caso
   0,026): su granuli uniformi la copia cade su altri granuli e non si vede. È la previsione del paragrafo 11.

**Lo stimatore.** Regione = punti p con pesi g(p) ≥ 0. I(p) immagine a piena apertura, s_b(p) blocco b della serie.
- Storia comune: v_b = Σ g·conj(I)·s_b / Σ g·|I|². È la somma delle storie dei punti pesate con l'immagine, cioè la
  «fase comune» della regione nel tempo lento (PROTOCOLLO.md, riga 38). Somma su b: 1.
- Spettro: V(f) = Σ_b v_b·e^(-2πi f (t_b - t medio)). È identico alla proiezione dell'immagine sull'immagine spostata
  W_f (prova 3). La sesta deviazione del paragrafo 11 è quindi solo una riscrittura: la misura è quella sigillata.
- Risposta attesa a un moto comune di tutta la finestra (conto mio, da verificare qui sotto):
  V(+f₀) = +(β/2)·e^(iψ)·(1 - r₊), V(-f₀) = -(β/2)·e^(-iψ)·(1 - r₋), con r± = Σ g·|W_±f₀|² / Σ g·|I|², la potenza che la
  regione ha dove cadono le sue copie. Se si muove solo la regione e il vicino sta fermo, il fattore è 1. Pesi uniformi
  su granuli uniformi: r = 1, risposta zero. Stima a due lati: β·e^(iψ) = V(+f₀)/(1 - r₊) - conj(V(-f₀))/(1 - r₋).
- Ampiezza lungo la linea di vista: a = β·λ/(4π), 1 µm = 4,024e-4 rad.

**Conseguenza per il terreno del protocollo.** La roccia del pianoro è granuli uniformi: con pesi uniformi non dà
nessun riferimento. Il riferimento si può prendere solo dal contrasto dei granuli stessi (pesi che seguono
l'intensità) o da oggetti con un bordo in azimut. Lo misuro adesso.

**Cosa calcolo adesso, solo terreno** (`passo2v_serie.py`): finestre di 1.200 righe per 128 colonne sul pianoro ovest
(roccia, il terreno del protocollo) e sulla necropoli ovest (monumenti bassi, serve solo perché ha contrasto).
1. Fondo: |V(f)| in banda (2,0-2,6 Hz, sul terreno è permesso) e nelle bande di controllo, con pesi uniformi, pixel
   sopra 3 volte la media, pesi uguali all'intensità.
2. Bersaglio finto a moto comune, iniettato nel grezzo impulso per impulso a 2,3 Hz, 100 µm: la risposta misurata
   contro (β/2)(1 - r±), in ampiezza e fase.

## 13. Lo stimatore sul terreno: cosa ha dato (10/11)

Log: `derivati/log/terreno_2v_piao.log` e `terreno_2v_cimo.log`. Finestre di 1.200 righe per 128 colonne, 153.600 punti.
`piao` = pianoro ovest, roccia, il terreno del protocollo, a 1.023 m dal centro di Cheope. `cimo` = necropoli ovest, a
315 m: sta fuori dalla definizione sigillata di terreno, serve solo perché ha oggetti veri con un bordo.

**Fondo** (valore efficace di |V| per passo di frequenza, 0,03043 Hz; fra parentesi il previsto da granuli indipendenti):

| finestra | pesi | banda 2,0-2,6 | 3,1-3,9 | 4,1-5,9 | 6,1-7,9 | r a ±2,3 Hz |
|---|---|---|---|---|---|---|
| piao | uniformi | 2,973e-3 (2,569e-3) | 3,167e-3 | 2,759e-3 | 2,946e-3 | 1,0096 / 1,0010 |
| piao | sopra 3 volte la media | 5,968e-3 (5,242e-3) | 6,145e-3 | 5,249e-3 | 5,539e-3 | 0,2272 / 0,2291 |
| piao | intensità | 4,795e-3 (3,921e-3) | 4,756e-3 | 4,393e-3 | 4,414e-3 | 0,4183 / 0,4183 |
| cimo | uniformi | 2,737e-3 (2,576e-3) | 3,093e-3 | 2,839e-3 | 2,784e-3 | 1,0372 / 0,9535 |
| cimo | sopra 3 volte la media | 4,347e-3 (3,757e-3) | 4,191e-3 | 3,875e-3 | 3,796e-3 | 0,1921 / 0,1808 |
| cimo | intensità | 5,214e-3 (4,153e-3) | 4,497e-3 | 4,847e-3 | 4,403e-3 | 0,2334 / 0,2170 |

Il fondo è piatto: la banda sta entro il 18% dalle bande di controllo e fra 1,06 e 1,26 volte il previsto. Sul terreno
non c'è nessuna riga fra 2,0 e 2,6 Hz.

**Bersaglio finto**: moto comune di tutta la finestra, 100 µm lungo la linea di vista (β 0,04024 rad), 2,3 Hz, fase
40 gradi, messo nel grezzo impulso per impulso. Risposta misurata divisa per (β/2)(1 - r), a +f₀ / -f₀:

| finestra | pesi | fissati prima dell'iniezione | ricalcolati sull'immagine col bersaglio |
|---|---|---|---|
| piao | sopra 3 volte la media | 1,007 / 1,000 | 0,248 / 0,283 |
| piao | intensità | 1,007 / 1,004 | 0,284 / 0,279 |
| cimo | sopra 3 volte la media | 0,997 / 0,997 | 0,666 / 0,660 |
| cimo | intensità | 0,990 / 0,998 | 0,686 / 0,722 |

Con pesi uniformi la risposta è quasi nulla come previsto (piao: 2,264e-4 contro β/2 = 2,012e-2, cioè l'1,1%).

1. **La formula (β/2)(1 - r) è giusta, entro l'1%, se i pesi non dipendono dal moto.** Fase entro 0,6 gradi.
2. **Se i pesi vengono dalla stessa immagine, la risposta cala.** Conto mio: l'immagine col bersaglio contiene le copie
   al primo ordine in β, e i pesi se le portano dietro. Per pesi uguali all'intensità il termine in più vale
   -(β/2)·e^(iψ)·Σ|I|²|W|², quindi la risposta diventa (β/2)(1 - 2r). Verifica sui 4 numeri: misurato 0,165 / 0,162
   (piao) e 0,526 / 0,565 (cimo) di β/2, contro 1 - 2r = 0,163 / 0,163 e 0,533 / 0,566.
3. **Su granuli uniformi la risposta è zero con qualunque peso preso dall'intensità.** Conto mio: con intensità
   esponenziale, E[g'(x)·x] = E[g·x] - E[g], cioè il termine in più annulla esattamente quello buono. Granuli mossi
   tutti insieme restano granuli. Quello che resta sul pianoro (0,19 / 0,22 di β/2 con la soglia) viene dalla
   tessitura della roccia; sulla necropoli (0,54) dagli oggetti veri.

**Conseguenze.**
- Nel dato vero i pesi «fissati prima» non esistono: l'unica immagine che c'è contiene già il moto, se c'è. Quindi
  regioni e pesi solo dalla geometria, come dice il protocollo, e la sensibilità si misura coi bersagli finti nel
  grezzo, mai con la formula.
- Rumore in ampiezza per passo di frequenza, 1 sigma, su una finestra di queste dimensioni, cioè 2·|V| efficace diviso
  per la risposta misurata: piao 155 µm (soglia) e 144 µm (intensità); cimo 40 e 49 µm. Coi pesi fissi sarebbero
  38, 41, 27 e 34 µm: è il limite inferiore, non raggiungibile nel dato vero con pesi presi dall'immagine.
  La linearità è verificata qui sotto.
- **Punto aperto 4.** La roccia del pianoro, che è il terreno del protocollo, è un riferimento debole: circa 150 µm
  per passo su 153.600 punti. Per togliere quello che è comune a tutta la scena serve un riferimento con contrasto vero
  (oggetti con un bordo in azimut), oppure finestre molto più grandi. Cambiare il terreno sarebbe una settima
  deviazione: non la faccio adesso, la scrivo prima se serve.
- Sulla piramide la sensibilità viene solo da dove le copie cadono su qualcosa di più buio: linea della faccia sud,
  spigolo sud-ovest, bordi della faccia ovest (paragrafo 11). Si misura lì, coi bersagli finti a 3,3, 4,7 e 7,3 Hz.

**Cosa viene dopo, sempre prima del secondo sigillo**: linearità (10, 30, 100, 300 µm sul terreno), bersaglio su una
regione sola con maschera geometrica, rumore a banda stretta (Q 5, 10, 20), bersaglio a punto singolo, statistica 19 su
20, poi la piramide solo fuori banda.

**Linearità** (10, 30, 100, 300 µm, stessa frequenza e fase; log `terreno_2v_{piao,cimo}_a{10,30,300}.log`).
Risposta divisa per (β/2)(1 - r), a +f₀ / -f₀:

| finestra | pesi | 10 µm | 30 µm | 100 µm | 300 µm |
|---|---|---|---|---|---|
| piao | fissi, sopra 3 volte | 1,007 / 1,000 | 1,007 / 1,000 | 1,007 / 1,000 | 1,008 / 1,000 |
| piao | fissi, intensità | 1,007 / 1,004 | 1,007 / 1,004 | 1,007 / 1,004 | 1,006 / 1,003 |
| cimo | fissi, sopra 3 volte | 0,997 / 0,997 | 0,997 / 0,997 | 0,997 / 0,997 | 0,997 / 0,997 |
| cimo | fissi, intensità | 0,990 / 0,998 | 0,990 / 0,998 | 0,990 / 0,998 | 0,990 / 0,998 |
| piao | ricalcolati, intensità | 0,284 / 0,280 | 0,284 / 0,280 | 0,284 / 0,279 | 0,281 / 0,274 |
| cimo | ricalcolati, intensità | 0,687 / 0,723 | 0,687 / 0,723 | 0,686 / 0,722 | 0,681 / 0,718 |
| piao | ricalcolati, sopra 3 volte | 0,297 / 0,281 | 0,140 / 0,273 | 0,248 / 0,283 | 0,259 / 0,256 |
| cimo | ricalcolati, sopra 3 volte | 0,600 / 0,589 | 0,663 / 0,647 | 0,666 / 0,660 | 0,659 / 0,666 |

Coi pesi fissi e coi pesi uguali all'intensità la risposta è lineare da 10 a 300 µm (entro l'1% fino a 100, il 2-3% a
300). Con la soglia ricalcolata no: a 30 µm sul pianoro esce 0,140 con fasi fino a 38 gradi fuori. Lettura mia: i
pixel che passano la soglia cambiano a salti, e ogni salto pesa quanto un pixel intero. La soglia sull'immagine non si
usa. Resta la regola: pesi dalla geometria.

## 14. L'operatore diretto, e com'è fatta davvero una copia (10/11, scritto prima dei bersagli su una regione sola)

Solo terreno: finestra `piao`, pianoro ovest. Nessun punto della piramide.

**Perché adesso serve.** Il paragrafo 12 l'aveva tolto per il moto comune di tutta la finestra. Per muovere una regione
sola lasciando fermo il vicino, e per il punto singolo, serve il contributo al grezzo di quella regione da sola: ci
vuole l'operatore che va dalla scena al grezzo.

**Aggiunte a `bp.py`** (`retroproietta`, `_contributi`, `retroproietta_pesi`, `retroproietta_serie` non toccate; a
`Tassello` è stato aggiunto `dati=`, per leggere un altro grezzo con la stessa geometria):
- `celle_necessarie`: le celle di distanza che la retroproiezione usa per un insieme di punti, con lo stesso conto;
- `proietta`: l'aggiunto esatto di `retroproietta`, senza la divisione per il numero di impulsi. **Non si usa su punti
  della piramide prima di averlo dichiarato qui.**

Script: `passo2w_aggiunto.py` e `passo2w_diretto.py`, che rifiuta i tasselli cheope, chefren, micerino e srp e le
finestre a meno di 250 m dal centro di Cheope.

**Prova dell'aggiunto** (`aggiunto_2w.log`; 2.000 punti di terreno a caso, 48 impulsi, correzioni `tcq`). ⟨v, B y⟩ e
⟨Bᴴ v, y⟩ differiscono di 7,31e-8 quando i due lati usano le stesse celle. Con celle diverse (le 208 dell'apertura
intera da un lato, 178-206 dall'altro) 5,21e-3: è la finestra di celle dentro l'interpolazione a zeri, una proprietà
della retroproiezione che c'era già (margine 24). Da qui in poi stesse celle dai due lati.

**Punto fermo di ampiezza 1** al centro di `piao` (`diretto_2w_punto.log`). Guadagno k = 63,4169, fase -0,003 gradi.
Massimo sul punto. Larghezza a -3 dB 1,04 righe (0,0440 m) per 0,88 colonne (0,2201 m); passi della griglia 0,04214 e
0,24983 m. Lobi lungo le righe: -16,0 dB fra 2 e 5 righe, -28,6 fra 6 e 20, -40,6 fra 21 e 50, -56,6 fra 51 e 130,
-71,7 fra 131 e 400. Energia entro ±2 righe e ±2 colonne 93,67%, oltre ±50 righe 0,199%.

**Punto che oscilla**: β 0,5 rad, 2,3 Hz, ψ 40 gradi (`diretto_2w_punto.log`, `diretto_2w_copie.log`).
- Spostamento atteso dalla geometria: 39,77, 38,46 e 39,79 righe per Hz a inizio, metà e fine ripresa, cioè 88,5-91,6
  righe a 2,3 Hz (media 89,5, come sulla piramide al paragrafo 11).
- Sul punto resta 0,9385 = J0(β).
- Le due copie stanno a +87 e -87 righe sulla colonna del punto, ma valgono 0,0586 e 0,0592 e non J1(β) = 0,2423: un
  quarto. Sono larghe 4,48 e 4,41 righe invece di 1,04. Fasi -16,9 e -163,0 gradi (attese 40 e 140): 57 gradi di
  scarto che non ho spiegato e che non entrano nello stimatore.
- L'energia c'è tutta: fra 60 e 120 righe, su tutte le colonne, 0,0577 e 0,0594 dell'energia del punto fermo contro
  J1² = 0,0587. È sparsa su 5 colonne, da -2 a +2, col 17-20% ciascuna, baricentro a ±88-89 righe su ogni colonna.
- Perché (conto mio, torna coi numeri). La copia è l'eco del punto vero letta come se venisse da 88 righe più in là.
  Lungo la ripresa la distanza del punto vero e quella del pixel dove cade la copia si separano di λ/2 per ogni ciclo
  della vibrazione: 75,6 cicli in 32,864 s fanno 1,180 m, 4,72 celle, ±2,36. Ogni colonna raccoglie circa un quinto
  della ripresa: per questo 5 colonne e righe 4,2-4,3 volte più larghe.
- Alle altre frequenze (stesso conto, f·T·λ/4 diviso per la cella): ±2,05 celle a 2,0 Hz, ±2,67 a 2,6, ±3,39 a 3,3,
  ±4,83 a 4,7, ±7,50 a 7,3.

**Conseguenze** (lettura mia).
- Lo stimatore del paragrafo 12 non ne risente: W_f si calcola dal grezzo coi pesi e^(2πi f t) sul pixel vero, quindi
  contiene già questa sbavatura. Lo conferma il paragrafo 13 (risposta entro l'1%).
- Nel paragrafo 11 la «sagoma della copia» era sbavata solo lungo le righe. Va sbavata anche in distanza. La
  dichiarazione sui 0,9 mm resta valida ed è prudente: la copia di una linea è più bassa di quanto contavo, non più alta.
- Un punto solo che vibra dentro una regione ferma pesa nella storia comune quanto la sua parte dell'energia della
  regione. Va misurato, e bisogna dichiarare prima quanto è brillante il punto finto.

**Una regione intera** (`diretto_2w_regione.log`). Immagine I della finestra `piao` (153.600 punti), poi `proietta(I/k)`,
poi di nuovo `retroproietta`. Torna l'immagine moltiplicata per 1,1824 (all'interno 1,1833 e 1,1837), fase 0,00 gradi,
correlazione 0,99921 (0,99937 e 0,99933), residuo 3,99% (3,55% e 3,65%). Il fattore è la somma dei valori del punto
sulla griglia divisa per k, 1,180: la griglia è più fitta della risoluzione. Quindi `proietta(I·1_R/k)/1,1824` sta al
posto del contributo al grezzo della regione R, col 4% di residuo. La sua energia è 3,428e11 contro 6,979e12 del grezzo
vero nelle stesse celle (930-1140): il 4,9%. Lettura mia: il resto è terreno fuori finestra alle stesse distanze, più
il rumore.

**Cosa mi aspetto da una regione che si muove da sola** (conto mio, ipotesi finché non la misuro). Pesi geometrici g,
regione R in moto, vicino fermo. Al primo ordine in β la risposta a +f₀ è (β/2)·e^(iψ)·(a - ρ) più un termine incrociato
a media nulla, con a = Σ g·conj(I)·I_R / Σ g·|I|² (la parte dell'energia pesata che sta in R) e ρ la parte dell'energia
della copia di R che ricade sotto i pesi. Con pesi uniformi su R e granuli uniformi: a = 1, ρ = 1 - Δ/L, risposta
(β/2)·Δ/L, con Δ lo spostamento della copia e L la lunghezza di R lungo le righe. L'informazione sta solo ai due bordi
in azimut, e dove c'è contrasto. Lo stesso conto in frequenza: 1.200 righe occupano 30,8 Hz di Doppler, spostarle di
2,3 Hz ne porta fuori il 7,5%. La risposta cresce con la frequenza.

**Il problema che ne viene per la taratura sulla piramide.** I bersagli finti permessi sulla piramide (3,3, 4,7,
7,3 Hz) spostano le copie di 128, 183 e 284 righe; in banda sarebbero 78-101. Se la risposta dipende da Δ, e il fondo
dipende da dove cade la copia, la soglia misurata fuori banda non è quella in banda. Il protocollo non si cambia.
Sul terreno, dove tutte e due sono permesse, misuro la stessa regione a 2,0, 2,3, 2,6 e a 3,3, 4,7, 7,3 Hz e guardo se
la legge in Δ regge. I bersagli a 3,3, 4,7 e 7,3 Hz sul terreno sono un'aggiunta mia: il protocollo non li prevede e
non li vieta. Come si riporta in banda la soglia della piramide si decide nel secondo sigillo, su quei numeri.

**Cosa calcolo adesso, solo terreno** (`passo2x_regione.py`, finestra `piao`, 1.200 righe per 128 colonne).
1. Tre fasce decise qui, dalla geometria della finestra: A = righe 0-399, B = 400-799, C = 800-1.199, tutte le
   colonne. Per ognuna il grezzo finto Y = `proietta(I·1/k)`/1,1824 e la sua serie a blocchi.
2. Regioni in moto: B (400 righe), A+B (800), A+B+C (1.200), col resto fermo. 100 µm, ψ 40 gradi, alle 6 frequenze.
3. Pesi uniformi sulla regione in moto e su tutta la finestra. Risposta misurata contro (β/2)(a - ρ) e contro Δ/L.
   Fondo |V| con gli stessi pesi, quindi il rumore in micron per passo di frequenza.
4. Il bersaglio si mette sui blocchi di 16 impulsi (perdita attesa, conto mio: 0,2% a 2,3 Hz, 2,2% a 7,3). Una volta
   sola lo metto impulso per impulso nel grezzo sommato (B, 2,3 Hz) e confronto.
5. Dopo: rumore a banda stretta, punto singolo, ampiezze da 100 a 0,03 µm, statistica 19 su 20.

## 15. Una regione che si muove da sola: cosa ha dato (10/11)

Solo terreno: finestra `piao`. Nessun punto della piramide. `PROTOCOLLO.md` riletto per intero, impronta
`c3521b3417abf573` invariata. Script `passo2x_regione.py` (prende finestra e guardia da `passo2w_diretto.py`), modi
`prepara`, `misura`, `impulsi`. Log: `regione_2x_prepara.log`, `regione_2x_misura_v2.log` (sostituisce
`regione_2x_misura.log`: 54 righe e 9 intestazioni identiche, 4 colonne in più), `regione_2x_impulsi.log`,
`regione_2x_impulsi_ABC_7p3.log`, `regione_2x_previsione_7p3.txt`.

**Fatto in più o diverso da quanto scritto al paragrafo 14.**
1. Pesi: avevo scritto «sulla regione in moto e su tutta la finestra», 5 coppie. Ho calcolato tutte le 9 coppie
   regione in moto / pesi. Le 4 in più: B con pesi A+B, A+B con pesi B, tutto con pesi B, tutto con pesi A+B.
2. Il confronto impulso per impulso l'ho fatto 2 volte invece di 1: B a 2,3 Hz, poi A+B+C a 7,3 Hz con la previsione
   scritta prima (file delle 03:16:06Z, log delle 03:18:02Z).
3. Il punto 4 del paragrafo 14 era sbagliato. Avevo scritto che mettere il bersaglio sui blocchi di 16 impulsi costava
   lo 0,2% a 2,3 Hz e il 2,2% a 7,3. Misurato: la risposta vera, impulso per impulso, è 0,9825-0,9836 di quella sui
   blocchi a 2,3 Hz (B) e 0,865-0,872 a 7,3 Hz (A+B+C). La scorciatoia sui blocchi dà una risposta troppo alta.
4. Il bersaglio a 2,0 Hz sta su una frequenza che il protocollo esclude dalla statistica (entro 0,06 Hz da 2,000). La
   risposta è misurata a 2,0 Hz, il fondo è quello del resto della banda 2,0-2,6.

**Le tre fasce** (`prepara`). Serie vera: 2.054 blocchi da 16 impulsi, 153.600 punti. Per ogni fascia il grezzo finto
`proietta(I·1/k)`/1,1824 e la sua serie. Dentro la fascia: guadagno 0,9987 / 0,9985 / 0,9985, correlazione 0,99886 /
0,99885 / 0,99889, residuo 4,78 / 4,79 / 4,72%. Energia dell'immagine finta fuori dalla fascia: 0,06 / 0,12 / 0,06%.
Somma delle tre contro I: guadagno 1,0000, correlazione 0,99921, residuo 3,99%.

**Il primo ordine regge.** Bersaglio 100 µm (β 0,04024 rad), ψ 40 gradi. La risposta misurata sui blocchi e il conto
(β/2)·(a − ρ) più il termine incrociato differiscono al più dello 0,08% dove la risposta supera 0,06, e fino
all'1,3% fra 0,02 e 0,06. Sotto 0,02 lo scarto sale fino al 4,3%: lì non c'è segnale da confrontare. La fase della
risposta sta entro 1,7 gradi da ψ dove la risposta supera 0,06 (lo scarto è il termine incrociato, lettura mia).

**Blocchi contro impulsi** (`impulsi`). Conto mio, poi provato: sui blocchi il termine diretto resta a e la copia
perde sinc²; impulso per impulso il diretto vale sinc·a e la copia perde sinc. Quindi
vera = sinc·a − (a − risposta sui blocchi)/sinc, con sinc = 0,9983 / 0,9978 / 0,9972 / 0,9954 / 0,9907 / 0,9777 alle
6 frequenze. Prove: B a 2,3 Hz, 6 valori (3 pesi, 2 lati), tutti entro 0,0001 (0,2191/0,2330 misurato, 0,2191/0,2329
dal conto). A+B+C a 7,3 Hz, previsione scritta prima: 0,2473 / 0,2609 e 0,3662; misurato 0,2474 / 0,2610 e 0,3663.
Torna anche dove la risposta è piccola: tutto in moto, pesi su A+B, lato +, sui blocchi +0,0386, vero −0,0055, dal
conto −0,0056; pesi su B, lato +, sui blocchi −0,0112, vero −0,0564, dal conto −0,0566.
Da qui in poi «risposta» è quella vera, divisa per β/2.

**Regione in moto = pesi, vicino fermo.** Spostamento medio della copia Δ: 77,8 / 89,5 / 101,1 / 128,4 / 182,8 /
284,0 righe. Legge dei bordi: 1 − (1 − Δ/L)(1 − h/128), con h lo scarto medio in distanza del paragrafo 14.
Due valori per casella: lato +f₀ e lato −f₀.

| Hz | B, 400 righe | A+B, 800 righe | A+B+C, 1.200 righe |
|---|---|---|---|
| 2,0 | 0,1847 / 0,2070 | 0,0955 / 0,1080 | 0,0654 / 0,0722 |
| 2,3 | 0,2191 / 0,2329 | 0,1103 / 0,1203 | 0,0752 / 0,0807 |
| 2,6 | 0,2461 / 0,2680 | 0,1235 / 0,1381 | 0,0841 / 0,0931 |
| 3,3 | 0,3156 / 0,3267 | 0,1608 / 0,1721 | 0,1100 / 0,1161 |
| 4,7 | 0,4467 / 0,4780 | 0,2332 / 0,2458 | 0,1569 / 0,1706 |
| 7,3 | 0,6869 / 0,7078 | 0,3634 / 0,3641 | 0,2473 / 0,2609 |

La media dei due lati sta sotto sinc × legge dei bordi di 0,1-2,4% (B), 0,5-3,7% (A+B), fra +0,3 e −6,0% (A+B+C).
Il lato −f₀ è sempre il più alto, di 0,1-6,1% sulla media. La legge in Δ regge da 2,0 a 7,3 Hz: fra 2,3 e 7,3 Hz la
risposta di B cresce di 3,09 volte, Δ di 3,17.

**Fondo e rumore.** Fondo |V₀| efficace nella banda 2,0-2,6 Hz, senza bersaglio: 4,524e-3 (pesi B), 4,086e-3 (A+B),
2,973e-3 (A+B+C). Moltiplicato per la radice del numero di punti: 1,02 / 1,31 / 1,17. Nelle bande di controllo:
5,686e-3 / 4,866e-3 / 5,173e-3 (B), 3,805e-3 / 3,227e-3 / 3,687e-3 (A+B), 3,167e-3 / 2,759e-3 / 2,946e-3 (A+B+C).
Rumore = ampiezza del moto la cui risposta uguaglia il fondo efficace di un passo di frequenza (1 sigma, µm):

| Hz | B | A+B | A+B+C |
|---|---|---|---|
| 2,0 | 108,6 | 188,1 | 204,8 |
| 2,3 | 96,5 | 168,8 | 183,2 |
| 2,6 | 83,9 | 147,1 | 158,6 |
| 3,3 | 86,5 | 109,9 | 135,6 |
| 4,7 | 50,6 | 65,3 | 80,4 |
| 7,3 | 36,3 | 50,3 | 56,1 |

A 2,3 Hz un moto di 100 µm vale 1,04 volte il fondo su B, 0,59 su A+B, 0,55 su A+B+C. Non è ancora la statistica
19 su 20.

**Quando si muove anche il vicino, o i pesi sono più larghi della regione** (2,3 Hz, lato + / lato −, rumore in µm).
- B in moto, pesi A+B: 0,0067 / 0,1156, rumore 175,7. Pesi A+B+C: 0,0045 / 0,0041, rumore 3.306,8.
- A+B in moto, pesi B: 0,2171 / 0,0045, rumore 103,6. Pesi A+B+C: 0,0718 / 0,0067, rumore 206,0.
- Tutto in moto, pesi B: 0,0234 / 0,0041, rumore 960,1. Pesi A+B: 0,0078 / 0,1210, rumore 167,8.

**Lettura mia.**
- La risposta è l'energia della regione in moto sotto i pesi, meno l'energia delle copie che ricadono sotto i pesi. Se
  sotto i pesi e a Δ righe di distanza si muove tutto allo stesso modo, le copie che escono sono rimpiazzate da quelle
  che entrano: pesi su B con tutto in moto, 0,02. Lo stimatore vede la differenza di moto fra punti distanti Δ righe
  in azimut (3,3-4,3 m in banda), non il moto.
- Su granuli uniformi il segnale sta solo ai due bordi in azimut del corpo che si muove, uno per lato dello spettro.
  Una regione mossa da sola risponde 10 volte più della stessa regione dentro un corpo che si muove tutto (0,22 contro
  0,02): un bersaglio finto messo solo sotto i pesi sopravvaluta la sensibilità.
- Il fondo sta fra 1,02 e 1,31 volte 1/√N: è il limite dei granuli. La risposta va come Δ/L, quindi regioni corte in
  azimut e larghe in distanza. Non l'ho misurato oltre questi 3 casi (rumore 1,75 e 1,90 volte quello di B, contro
  1,41 e 1,73 dalla sola radice).
- La risposta cresce con la frequenza: a 7,3 Hz è 3 volte quella a 2,3. Una soglia misurata fuori banda non è quella
  in banda.
- Il protocollo aveva previsto una soglia fra 0,01 e 0,2 mm. Su 400 righe per 128 colonne di roccia 1 sigma vale
  0,1 mm a 2,3 Hz.

**Per la piramide** (ipotesi mie, si decidono nel secondo sigillo, niente di calcolato).
- Il bersaglio finto «moto comune di una regione» va messo su tutto il corpo che si suppone in moto, cioè tutte le
  facce illuminate, non sulla sola fascia pesata.
- Se la piramide si muove tutta insieme, la risposta di una fascia dipende dal contrasto fra la fascia e quello che
  sta Δ righe più in là. In banda sono gli scarti fra 62 e 119 righe, vietati prima del sigillo. Fuori banda (128,
  183, 284 righe) si misura coi bersagli finti. Come si riporta in banda resta il punto aperto del paragrafo 14.

**Cosa calcolo adesso, solo terreno** (stessa finestra, serie già su disco).
1. Striscia di bordo: tutto in moto, pesi uniformi sulle prime e sulle ultime 90 righe della finestra (il terreno
   fuori finestra è fermo). Larghezza decisa qui, da Δ a 2,3 Hz. Mi aspetto risposta vicina a 1 su un lato solo e
   rumore sotto quello di B. È un'aggiunta mia.
2. Statistica 19 su 20: prima scrivo qui il criterio di «ritrovato», poi lo misuro.
3. Poi rumore a banda stretta (Q 5, 10, 20), punto singolo, scala da 100 a 0,03 µm, metà vicina e lontana.

## 16. La striscia di bordo, e come si conta «ritrovato» (10/11, il criterio è scritto prima di misurarlo)

Solo terreno, finestra `piao`. Script `passo2y_bordo.py`: non legge campioni del grezzo, usa le serie del paragrafo 15.
Previsione scritta prima in `bordo_2y_previsione.txt` (03:27:55Z), risultato in `bordo_2y.log`.

**Striscia di bordo.** In moto tutta la finestra (1.200 righe), fuori finestra fermo. Pesi uniformi su 90 righe per 128
colonne (11.520 punti). Risposta vera divisa per β/2, lato libero / lato opposto, e rumore a 1 sigma per passo:

| Hz | prime 90 righe | rumore µm | ultime 90 righe | rumore µm |
|---|---|---|---|---|
| 2,0 | 0,8456 / 0,0911 | 65,6 | 0,8391 / 0,0295 | 68,6 |
| 2,3 | 0,9657 / 0,1025 | 57,5 | 0,9790 / 0,0700 | 58,8 |
| 2,6 | 1,0019 / 0,1200 | 55,4 | 0,9877 / 0,0832 | 58,3 |
| 3,3 | 0,9953 / 0,1502 | 55,2 | 1,0074 / 0,1261 | 51,8 |
| 4,7 | 0,9874 / 0,1479 | 53,5 | 0,9772 / 0,0724 | 51,0 |
| 7,3 | 0,9684 / 0,1710 | 60,8 | 0,9746 / 0,0624 | 55,3 |

Il lato libero è −f₀ per le prime righe e +f₀ per le ultime. Fondo in banda 1,117e-2 e 1,158e-2 (1,20 e 1,24 volte
1/√N); nelle bande di controllo 1,105e-2 / 1,063e-2 / 1,185e-2 e 1,050e-2 / 1,002e-2 / 1,085e-2. Le due strisce
insieme (23.040 punti): 0,4668 / 0,4210 a 2,3 Hz, fondo 7,272e-3, rumore 77,4 µm.

**Contro la previsione.** Lato libero: previsto 0,86-0,87 a 2,0 Hz e 0,995 a 2,3; misurato 0,84-0,85 e 0,966-0,979.
Fondo previsto 9,3e-3 - 1,2e-2, misurato dentro. Rumore a 2,3 Hz previsto 46-61 µm, misurato 57,5 e 58,8 (B: 96,5).
Lato opposto: previsto sotto 0,05, **sbagliato** per le prime righe (0,09-0,17, di segno opposto) e per le ultime a
2,3-4,7 Hz (0,07-0,13). Lettura mia, da verificare col profilo d'intensità: la striscia è meno brillante delle righe
accanto (3.224 contro 3.643 di media sulla finestra), entra più energia di quanta ne esce.

**Cosa cambia** (lettura mia).
- Con una striscia larga quanto Δ o meno, sul bordo in azimut del corpo in moto, la risposta del lato libero vale 1
  da 2,3 a 7,3 Hz (0,97-1,01) e non dipende da quello che sta Δ righe più in là. Una soglia misurata a 3,3, 4,7 e
  7,3 Hz si porta in banda senza guardare gli scarti vietati, se il fondo delle bande di controllo vale quello in
  banda. Sul terreno vale entro il 6% (prime) e il 13% (ultime). A 2,0 Hz con 90 righe la risposta scende a 0,84:
  per tenerla a 1 su tutta la banda la striscia va larga 78 righe o meno.
- Il rumore della striscia non dipende dalla frequenza (51-69 µm): cala solo aumentando le colonne.
- Ipotesi per il secondo sigillo, niente di calcolato: sulla piramide le regioni sarebbero strisce di 78 righe o meno
  sui bordi in azimut delle facce illuminate, fascia per fascia, ognuna col suo lato dello spettro, tutto dalla
  geometria. Sarebbe una deviazione dalle «4 fasce di altezza» intere e va dichiarata lì.

**Come conto «ritrovato» per la sinusoide** (criterio di lavoro, sul terreno; quello definitivo si congela nel secondo
sigillo). Deciso qui, prima di misurare.
1. Regioni: 13 strisce di 90 righe una accanto all'altra (righe 0-89, 90-179, ..., 1.080-1.169), pesi uniformi.
2. Spettro V(f) della storia comune su una griglia 4 volte più fitta del passo naturale 1/T, sui due lati.
   σ = valore efficace di |V| nelle tre bande di controllo, striscia per striscia e lato per lato.
3. Statistica: il massimo di |V|/σ sulla banda primaria 2,06-2,60 Hz (2,00-2,06 è esclusa dal protocollo).
4. Soglia k99: il 99° percentile dello stesso massimo su finestre larghe 0,54 Hz fatte scorrere dentro le bande di
   controllo, senza bersaglio, su tutte le 13 strisce e i due lati insieme. Lo confronto col valore atteso per un
   fondo gaussiano, fra 2,7 e 2,9 (conto mio).
5. Falsi allarmi in banda, senza bersaglio: quante delle 26 coppie striscia/lato superano k99. Attese 0,26.
6. Bersaglio: tutta la finestra in moto, messo sui blocchi (sul lato libero della striscia di bordo la scorciatoia
   sbaglia dello 0,2%). Si guardano le due strisce di bordo, ognuna sul suo lato libero. 20 fasi ψ da 0 a 342 gradi
   a passi di 18, a 2,3 e 2,6 Hz. Il 2,0 Hz, che cade su una frequenza esclusa, lo riporto a parte guardando la
   finestra 1,94-2,06.
7. «Ritrovato» = il massimo in banda supera k99 e cade entro un passo naturale da f₀.
8. Ampiezze: 100, 30, 10, 3, 1, 0,3, 0,1, 0,03 µm come dice il protocollo. Aggiungo 1.000 e 300 µm per trovare dove
   sta la soglia se 100 non bastano: aggiunta mia. Soglia = l'ampiezza più piccola ritrovata almeno 19 volte su 20.
Mi aspetto (conto mio): soglia attorno a 3,9 volte il rumore a 1 sigma, cioè circa 220 µm; 100 µm ritrovati meno di
1 volta su 4. Su 128 colonne di roccia il protocollo direbbe «non valutabile». La piramide ha altre regioni e altro
contrasto, e si misura lì, fuori banda.

## 17. La sinusoide ritrovata 19 volte su 20, sul terreno (10/11)

Solo terreno, finestra `piao`. Nessun punto della piramide. Script `passo2z_ritrovato.py`, `passo2z_coppie.py` e
`passo2z_insiemi.py`: non leggono campioni del grezzo. I primi due usano le serie a blocchi del paragrafo 15, il terzo
solo i tempi dei blocchi. Previsione scritta prima in `ritrovato_2z_previsione.txt` (03:35:46Z). Log:
`ritrovato_2z_primo.log` (primo risultato), `ritrovato_2z.log` (rilancio con la colonna kG), `coppie_2z.log`,
`insiemi_2z.log`. `PROTOCOLLO.md` riletto per intero prima di scrivere, impronta `c3521b3417abf573` invariata.

**Cosa è stato deciso prima e cosa dopo.**
- Primo lancio fermo su un mio controllo (tempi dei blocchi uguali entro 1e-6), prima di calcolare un numero. I tempi
  sono irregolari di 1,3e-5 al massimo (0,2 µs su 16 ms, blocchi 825-826) e lo spettro usa i tempi veri. Controllo
  portato a 1e-4, previsione invariata (03:36:57Z).
- Precisazioni scritte prima di misurare, nel file della previsione: la seconda striscia di bordo è 1.110-1.199 e non
  la tredicesima; σ di una prova col bersaglio si calcola sullo spettro col bersaglio dentro; a 2,0 Hz lo stesso k99
  su una finestra di 0,12 Hz; ampiezze 150, 200 e 250 µm in più, per vedere dove cade la soglia fra 100 e 300.
- Aggiunte fatte **dopo** aver visto il primo risultato (03:39:26Z e seguenti), che quindi non valgono come criterio
  fissato prima: la seconda soglia kG, la prova sugli insiemi di spettri gaussiani, `passo2z_coppie.py`,
  `passo2z_insiemi.py` (previsione in `insiemi_2z_previsione.txt`, 03:47:29Z).

**Fondo senza bersaglio.** 13 strisce per 2 lati. σ fra 9,39e-3 e 1,147e-2. Massimo nella banda primaria diviso σ:
fra 1,50 e 2,83, mediana 2,233. Massimo/σ sulle finestre larghe 0,54 Hz:

| | mediana | 95% | 99% | massimo |
|---|---|---|---|---|
| terreno, finestre nelle bande di controllo (9.594) | 1,948 | 2,539 | **2,650** (k99) | 2,661 |
| fondo gaussiano bianco simulato, stesse finestre (8.000 spettri) | 1,979 | 2,573 | 2,874 | |
| fondo gaussiano simulato, banda primaria | | | **2,949** (kG) | |

Falsi allarmi nella banda primaria: 1 coppia su 26 sopra k99 (striscia 450-539, lato −, 2,83 σ a 2,480 Hz; attese
0,26), nessuna sopra 2,874.

**Ritrovato su 20 fasi.** Tutta la finestra in moto, bersaglio sui blocchi, ogni striscia di bordo sul suo lato
libero. In ogni casella: con k99 = 2,650 / con kG = 2,949. A 1.000 e a 300 µm 20 su 20 ovunque, con le due soglie. Da
30 µm in giù 0 su 20 ovunque.

| µm | prime 90 righe, 2,3 Hz | prime 90, 2,6 Hz | ultime 90, 2,3 Hz | ultime 90, 2,6 Hz | prime 90, 2,0 Hz | ultime 90, 2,0 Hz |
|---|---|---|---|---|---|---|
| 250 | 20 / 20 | 20 / 16 | 20 / 20 | 20 / 20 | 20 / 19 | 20 / 16 |
| 200 | 16 / 14 | 14 / 13 | 18 / 15 | 20 / 20 | 19 / 17 | 14 / 12 |
| 150 | 11 / 9 | 11 / 10 | 14 / 12 | 10 / 0 | 16 / 9 | 10 / 8 |
| 100 | 5 / 0 | 8 / 5 | 10 / 8 | 0 / 0 | 8 / 5 | 5 / 0 |
| fondo a f₀ senza bersaglio, in σ | 1,13 | 1,02 | 1,68 | 0,20 | 1,23 | 1,33 |

σ senza bersaglio: 1,115e-2 (prime righe, 55,4 µm a risposta 1) e 1,081e-2 (ultime, 53,8 µm). Col bersaglio dentro σ
sale dell'1,6-3,9% a 1.000 µm e meno dello 0,3% a 300 µm. A 2,0 Hz la finestra è larga 0,107 Hz, 3,5 passi naturali:
lì la condizione «entro un passo da f₀» non seleziona quasi niente (20 su 20 anche a 0,03 µm sulle prime righe).

**Soglia** (l'ampiezza più piccola ritrovata almeno 19 volte su 20; la peggiore delle 4 coppie a 2,3 e 2,6 Hz).
- Sulla scala del protocollo allungata verso l'alto (1.000, 300, 100, 30...): **300 µm**, con k99 e con kG.
- Sulla scala fitta: 250 µm con k99, 300 µm con kG (prime righe a 2,6 Hz: 16 su 20 a 250 µm). A 2,0 Hz lo stesso.
- **100 µm non vengono ritrovati**: da 0 a 10 volte su 20. Su questa striscia di roccia (90 righe per 128 colonne,
  11.520 punti) la clausola del protocollo dice «non valutabile».
- 0,25-0,30 mm sta **sopra** la forchetta che avevo scritto nel protocollo (0,01-0,2 mm). In rapporto al rumore a
  1 sigma la soglia vale fra 4,5 e 5,6 volte.

**Contro la previsione.**
- k99 gaussiano fra 2,7 e 2,9: 2,874, dentro. Il 99% del massimo nella banda primaria (2,949) sta appena sopra.
- k99 del terreno entro 0,2 da quello gaussiano: **sbagliato**, sta 0,224 sotto.
- Falsi allarmi 0 o 1 su 26: 1.
- Soglia vera fra 160 e 280 µm: 250 con k99 (dentro), 300 con kG (sopra). Sulla scala del protocollo 300: giusto.
- 100 µm ritrovati 5 volte su 20 o meno per ogni coppia: **sbagliato** per 2 coppie su 4 (5, 8, 10, 0).
- Da 30 µm in giù 0 su 20, 1.000 µm 20 su 20: giusto. 2,0 Hz, soglia fra 185 e 330 µm: 250 con k99, 300 con kG.
- Il paragrafo 16 aspettava «circa 220 µm» e 100 µm «meno di 1 volta su 4»: escono 250-300 µm, e 100 µm fino a 10
  volte su 20 (ultime righe a 2,3 Hz, dove il fondo a f₀ vale già 1,68 σ).

**Gli spettri vanno a coppie** (`passo2z_coppie.py`, fatto dopo). |ρ| fra V_k(+f) e il coniugato di V_j(−f), sulle 13
strisce:

| banda Hz | scarto in righe | j − k = 0 | 1 | 2 | 3 | 4 | fra V_k(+f) e V_k+1(+f) |
|---|---|---|---|---|---|---|---|
| 2,06-2,60 | 80-101 | 0,087 | **0,940** | 0,071 | 0,073 | 0,117 | 0,087 |
| 3,1-3,9 | 121-152 | 0,066 | 0,479 | 0,481 | 0,090 | 0,089 | 0,062 |
| 4,1-5,9 | 159-230 | 0,072 | 0,062 | 0,747 | 0,161 | 0,072 | 0,033 |
| 6,1-7,9 | 237-307 | 0,064 | 0,024 | 0,087 | 0,781 | 0,101 | 0,012 |

Fra serie indipendenti |ρ| vale circa 0,057 (banda stretta) e 0,038 (bande larghe).
Lettura mia: il lato + della striscia k e il lato − della striscia che sta Δ righe più avanti sono fatti degli stessi
prodotti fra coppie di punti. In banda Δ vale 80-101 righe e la striscia è larga 90, quindi j − k = 1. Le 26 coppie
striscia/lato in banda sono 12 coppie legate più 2 spettri liberi (lato − della prima striscia, lato + dell'ultima):
circa 14 spettri indipendenti, non 26. Nelle bande di controllo il legame è parziale (0,48-0,78). Il conto «circa 215
finestre indipendenti» è quindi troppo alto, fino a 2 volte, e anche il conto dei falsi allarmi attesi.

**Quanto è raro un k99 così basso** (`passo2z_insiemi.py`, solo simulazione, fatto dopo; 16.000 spettri gaussiani sui
tempi veri dei blocchi, raccolti in insiemi di 26, 14 e 13).

| spettri indipendenti per insieme | insiemi | k99: 5% / mediana / 95% | k99 ≤ 2,650 | massimo ≤ 2,661 | falsi allarmi in banda sopra il proprio k99 |
|---|---|---|---|---|---|
| 26 | 615 | 2,674 / 2,859 / 3,094 | 3,7% ± 0,8 | 0 su 615 | 0,46 |
| 14 | 1.142 | 2,611 / 2,855 / 3,255 | 10,0% ± 0,9 | 2,7% ± 0,5 | 0,28 |
| 13 | 1.230 | 2,607 / 2,851 / 3,253 | 9,5% ± 0,8 | 2,6% ± 0,5 | 0,26 |

Avevo previsto, con 13 spettri, un k99 così basso nel 10-20% degli insiemi (esce 9,5%, appena sotto) e un massimo così
basso nel 2-8% (esce 2,6%). Lettura mia: il legame a coppie spiega una parte della coda bassa del terreno, non tutta.
Anche contando 13 spettri un massimo di 2,661 esce 1 volta su 40. Il resto non l'ho spiegato.
Secondo risultato, che non cercavo: su fondo gaussiano le coppie che in banda superano il proprio k99 sono in media
0,46 su 26, non le 0,26 che avevo scritto. Il k99 preso dalle finestre di controllo sta il 2,5% sotto il 99% vero
nella banda primaria (2,876 contro 2,948). Lettura mia, conto grossolano: nelle bande di controllo il picco della
finestra entra anche in σ e lo alza di circa il 3%; nella banda primaria no. L'unico falso allarme del terreno (1 su
26) sta dentro quello che ci si aspetta.

**Cosa ne viene** (lettura mia; si decide nel secondo sigillo, niente di calcolato sulla piramide).
- Il k99 preso dalle finestre di controllo dello stesso dato è fragile: poggia su 100-200 finestre indipendenti, lo
  fissano le 1-2 più alte, e anche su fondo gaussiano sta il 2,5% sotto il 99% vero in banda. Proposta: soglia dal
  fondo gaussiano simulato sulla banda primaria (kG = 2,949), dopo aver confrontato il fondo vero con quello gaussiano
  su mediana e 95% (qui 1,948 contro 1,979 e 2,539 contro 2,573).
- Le regioni indipendenti si contano a coppie di strisce, non a coppie striscia/lato.
- Le 20 fasi ruotano il bersaglio contro un solo valore del fondo a f₀: fra 100 e 250 µm il conteggio dipende da quel
  valore (fondo 0,20 σ: 0 su 20 a 100 µm; fondo 1,68 σ: 10 su 20). Per una frazione che valga per la regione servono
  più frequenze o più strisce di bordo, non più fasi.
- Su 128 colonne di roccia la soglia è 250-300 µm. Se il rumore scala con la radice del numero di colonne (ipotesi
  mia, non misurata: la finestra è larga 128), per ritrovare 100 µm servono 6-9 volte più colonne.
- Per la piramide vale quello che dice il protocollo: se la soglia misurata lì resta sopra 1 µm, un limite superiore
  «non dice niente sul loro metodo, e si scrive così». Quanto vale la soglia sulla piramide non lo so: ha altre
  regioni e altro contrasto, e si misura lì, fuori banda.

**Cosa resta sul terreno**: rumore a banda stretta (Q 5, 10, 20), punto singolo (la brillanza si dichiara prima),
metà vicina e metà lontana, punto aperto 4 (riferimento debole del pianoro). Poi piramide solo a 3,3, 4,7 e 7,3 Hz,
dichiarata qui prima, e secondo sigillo.

## 18. Rumore a banda stretta: come lo conto (10/11, scritto prima di misurarlo)

Solo terreno, finestra `piao`, stesse serie a blocchi. Nessun punto della piramide. Script `passo2z_stretta.py`,
previsione in `stretta_2z_previsione.txt`.

**Perché.** Il protocollo aspetta «una gobba larga, non una riga» e chiede i bersagli finti anche come «rumore a banda
stretta con Q di 5, 10 e 20». Per il passo 3 la soglia che conta è quella della gobba, non quella della sinusoide.

**Il bersaglio** (scelte mie dove il protocollo non dice).
- Tutta la finestra in moto con lo stesso spostamento d(t) lungo la linea di vista, messo sui blocchi come al
  paragrafo 17: ogni blocco moltiplicato per exp(i d(t)/2.485 µm).
- d(t) è rumore gaussiano bianco filtrato da un oscillatore smorzato, H(f) = 1/(f₀² − f² + i f₀ f/Q): il «rumore di
  fondo filtrato da una risonanza» del protocollo. Larghezza a metà potenza f₀/Q. Lo costruisco come somma di
  componenti da 0,05 a 12 Hz a passi di 1/(8T), calcolata sui tempi veri dei blocchi.
- Ampiezza. Il protocollo non dice come si misura l'ampiezza di un rumore. Scelgo: ogni realizzazione ha, sui 32,86 s
  della ripresa, lo stesso valore efficace della sinusoide di quell'ampiezza (ampiezza/√2). Scala: 1.000, 700, 500,
  400, 300, 250, 200, 150, 100, 30, 10, 3, 1, 0,3, 0,1, 0,03 µm. Quelle sopra 100 sono aggiunte mie.
- 20 realizzazioni diverse al posto delle 20 fasi, le stesse a tutte le ampiezze. f₀ = 2,3 e 2,6 Hz; 2,0 Hz a parte.
- Per ogni f₀ e Q riporto quanta potenza di d(t) cade dentro la banda primaria.

**Le due statistiche**, sul lato libero di ogni striscia di bordo, con σ preso dalle bande di controllo col bersaglio
dentro.
- M = massimo di |V|/σ nella banda primaria, come al paragrafo 17 ma senza la condizione sulla frequenza, che per una
  gobba non ha senso.
- P = media di |V|² nella banda primaria divisa per σ². È «l'eccesso nella banda primaria» del passo 3.
Per la sinusoide a 2,3 e 2,6 Hz ricalcolo anche P, per confronto.

**Soglie.** Cambio rispetto al paragrafo 16, per quello che ha mostrato il 17: «ritrovato» = sopra il 99% della stessa
statistica nella banda primaria su fondo gaussiano bianco simulato (kG per M, pG per P; 16.000 spettri sui tempi
veri). Accanto riporto il conteggio con le soglie prese dalle finestre di controllo del terreno (k99 e p99). Prima
guardo se il fondo vero somiglia a quello gaussiano: mediana e 95% di P sulle finestre di controllo, e i 26 valori di
P in banda senza bersaglio.
A 2,0 Hz la gobba sta a cavallo delle frequenze escluse: la leggo sulla banda primaria 2,06-2,60, come si farà sul
dato vero, e la riporto a parte.

**Soglia** = l'ampiezza più piccola ritrovata almeno 19 volte su 20 insieme a tutte quelle più grandi, la peggiore
delle due strisce. Limite già noto dal paragrafo 17: le 20 realizzazioni incontrano tutte lo stesso fondo.

**Mi aspetto** (conti miei, dettagli nel file della previsione): pG fra 1,6 e 1,75. Sinusoide con P: 250-300 µm,
come con M. Rumore con P, in ampiezza della sinusoide equivalente: a 2,3 Hz 300-400 µm (Q 20 e 10) e 400-500 (Q 5);
a 2,6 Hz, dove mezza gobba esce dalla banda, 400-500 (Q 20 e 10) e 500-700 (Q 5); a 2,0 Hz 500-1.000. Con M uguale o
peggio. 100 µm non ritrovati in nessun caso.

## 19. Rumore a banda stretta ritrovato 19 volte su 20, sul terreno (10/11)

Solo terreno, finestra `piao`. Nessun punto della piramide. Script `passo2z_stretta.py`: non legge campioni del
grezzo, usa le serie a blocchi del paragrafo 15. Criterio nel paragrafo 18, previsione in `stretta_2z_previsione.txt`
(03:53:13Z). Log `stretta_2z.log` (176 s). Impronta di `PROTOCOLLO.md` `c3521b3417abf573` invariata.

**Aggiunta mia non scritta nel paragrafo 18.** A ogni realizzazione di d(t) tolgo la media prima di portarla a valore
efficace 1.

**Soglie gaussiane** (16.000 spettri simulati sui tempi veri, banda primaria, 71 punti, 17,5 passi naturali):
M 99% kG = 2,952. P mediana 0,986, 95% 1,447, 99% pG = 1,679.

**Fondo vero contro fondo gaussiano**, finestre larghe quanto la banda primaria dentro le bande di controllo.

| | P mediana | P 95% | P 99% | M 99% |
|---|---|---|---|---|
| terreno (9.594 finestre) | 0,977 | 1,363 | 1,561 (p99) | 2,650 (k99) |
| gaussiano, stesse finestre | 0,986 | 1,380 | 1,557 | 2,891 |

**In banda senza bersaglio**, 13 strisce per 2 lati. P fra 0,582 e 1,967, mediana 1,039, media 1,165. Sopra pG 2
coppie su 26 (striscia 180-269, lato + 1,967 e lato − 1,758; attese 0,26), sopra p99 5. M sopra kG nessuna, sopra
k99 1. Sui 14 valori indipendenti del paragrafo 17 (12 coppie legate più 2 liberi): media 1,177, errore 0,096; 4
sopra il 95% gaussiano (attesi 0,7). Questo eccesso non l'avevo previsto. Lo guardo nel paragrafo 20.

**Soglia 19 su 20**, in µm di ampiezza della sinusoide equivalente (valore efficace = ampiezza diviso 1,414). In ogni
casella: prime 90 righe (lato −) / ultime 90 righe (lato +). σ senza bersaglio 1,115e-2 (55,4 µm) e 1,081e-2
(53,8 µm).

| bersaglio | P > pG | M > kG | P > p99 | M > k99 | potenza di d(t) in banda |
|---|---|---|---|---|---|
| sinusoide 2,3 Hz | 300 / 300 | 250 / 250 | 250 / 300 | 250 / 250 | |
| sinusoide 2,6 Hz | 500 / 400 | 300 / 200 | 500 / 400 | 250 / 200 | |
| rumore 2,3 Hz Q 20 | 300 / 300 | 400 / 400 | 300 / 300 | 400 / 400 | 0,843 |
| rumore 2,3 Hz Q 10 | 300 / 300 | 500 / 400 | 300 / 300 | 400 / 300 | 0,709 |
| rumore 2,3 Hz Q 5 | 400 / 400 | 700 / 500 | 400 / 300 | 500 / 400 | 0,534 |
| rumore 2,6 Hz Q 20 | 400 / 500 | 700 / 700 | 400 / 400 | 500 / 500 | 0,474 |
| rumore 2,6 Hz Q 10 | 400 / 400 | 500 / 700 | 400 / 400 | 400 / 500 | 0,465 |
| rumore 2,6 Hz Q 5 | 500 / 500 | 700 / 700 | 500 / 400 | 700 / 500 | 0,382 |
| rumore 2,0 Hz Q 20 | 700 / 1.000 | 700 / 1.000 | 700 / 700 | 700 / 700 | 0,206 |
| rumore 2,0 Hz Q 10 | 700 / 700 | 1.000 / 1.000 | 700 / 700 | 1.000 / 700 | 0,252 |
| rumore 2,0 Hz Q 5 | 700 / 700 | 1.000 / 700 | 700 / 500 | 700 / 700 | 0,252 |

- Sulla scala del protocollo allungata verso l'alto (1.000, 300, 100...), con P > pG: **300 µm** per la sinusoide a
  2,3 Hz e per il rumore a 2,3 Hz con Q 20 e 10; **1.000 µm** per tutti gli altri bersagli.
- **100 µm non vengono ritrovati.** Rumore: 0 volte su 20 in 17 casi su 18, 1 su 20 nell'ultimo (ultime righe,
  2,3 Hz, Q 20, con M). Sinusoide con P 0 su 20; con M 0, 5, 8 e 0 su 20. Da 30 µm in giù 0 su 20 ovunque.
- Col bersaglio a 1.000 µm σ sale del 3,1-3,9% (sinusoide) e del 2,4-12,3% (rumore; il massimo a 2,6 Hz con Q 5).

**Contro la previsione.**
- pG fra 1,6 e 1,75: 1,679, dentro.
- Rumore con P: tutte le 18 soglie dentro le forchette scritte prima.
- Con M uguale o peggio che con P: giusto per il rumore (da 1 a 1,75 volte).
- Frazione di potenza in banda: entro 0,05 dai miei conti.
- Fondo vero contro gaussiano, mediana e 95% di P entro il 5%: giusto (0,977 contro 0,986; 1,363 contro 1,380).
- Da 30 µm in giù 0 su 20: giusto.
- **Sbagliato**: sinusoide con P a 2,6 Hz. Avevo scritto 250-300 µm «come con M», escono 500 e 400. La riga sta sul
  bordo della banda primaria: a 1.000 µm P vale 8,3-8,7 contro 17,3-18,0 a 2,3 Hz, circa la metà.
- **Sbagliato**: «100 µm 3 volte su 20 o meno in ogni caso». Per la sinusoide con M escono 5 e 8 su 20.
- σ col bersaglio dentro: avevo scritto «più del 3-4%, non so di quanto». Fino al 12,3%.

**Lettura mia.**
- Per una gobba P è la statistica migliore, per una riga M. Sul dato vero non si sa quale delle due c'è: nel secondo
  sigillo vanno fissate tutte e due, con le loro soglie, prima di guardare.
- Su questa striscia di roccia (90 righe per 128 colonne) una gobba si ritrova da 0,3 mm in su se sta dentro la
  banda, da 0,4-0,5 mm se sta sul bordo a 2,6 Hz, da 0,7-1 mm se sta a 2,0 Hz. Tutto sopra la forchetta del
  protocollo (0,01-0,2 mm) e molto sopra 1 µm.
- Resta il limite del paragrafo 17: le 20 realizzazioni incontrano tutte lo stesso fondo.

## 20. La parte ferma dello stimatore che finisce nello spettro, sul terreno (10/11)

Solo terreno, finestra `piao`. Nessun punto della piramide. Script `passo2z_statica.py` e `passo2z_stretta.py` con
l'argomento `media`: non leggono campioni del grezzo, usano le serie a blocchi del paragrafo 15. **Tutti e due i
controlli sono aggiunti DOPO aver visto `stretta_2z.log`: non sono criteri fissati prima.** I conteggi del paragrafo 19
restano scritti come sono usciti. Previsioni in `statica_2z_previsione.txt` (04:02:26Z) e
`stretta_2z_media_previsione.txt` (04:06:35Z), scritte prima di lanciare. Log `statica_2z.log` (9 s) e
`stretta_2z_media.log` (180 s). Impronta di `PROTOCOLLO.md` `c3521b3417abf573` invariata prima e dopo.

**Cosa avevo visto** (paragrafo 19). Senza bersaglio, in banda, P medio 1,165 su 26 coppie e 2 coppie sopra pG, contro
0,26 attese.

**Ipotesi mia.** Lo stimatore v0(t) ha una parte ferma: per costruzione la somma di v0 sui blocchi vale 1, cioè 1/nb
per blocco. Negli script 2v-2z lo spettro era calcolato senza togliere la media e senza finestra. Il taglio netto ai
due capi della ripresa (T = 32,864 s) sparge la parte ferma su tutte le frequenze, con ampiezza 1/(π f T) sui massimi
dei lobi e zero sui multipli di 1/T. È un difetto del mio stimatore, non del dato.

**Cosa ho misurato** (serie vera, 13 strisce da 90 righe per 128 colonne).
- Somma di v0 = 1,000000 su tutte le 13 strisce, parte immaginaria al massimo 9,7e-9.
- Per blocco: parte ferma 4,869e-4, scarto efficace attorno alla media 2,231e-4.
- La parte ferma è piatta lungo la ripresa: sulla media delle 13 strisce, in 8 tratti, ampiezza fra 0,985 e 1,014,
  fase 0,0 gradi. Ai due capi (primi e ultimi 32 blocchi) 1,041 e 1,024. Sulle strisce singole fra 0,949 e 1,080.
- Perdita calcolata per una parte ferma piatta: 0,00470 / 0,00421 / 0,00373 a 2,06 / 2,3 / 2,6 Hz sui massimi dei
  lobi. Valore efficace 0,00295 in banda e 0,00139 nelle bande di controllo, cioè 0,082 e 0,018 σ² (σ = 1,033e-2).
  P atteso in banda per la sola perdita 1,062.

13 strisce per 2 lati, senza bersaglio, per variante dello stimatore prima dello spettro. «Differenza» è la potenza a
metà fra due multipli di 1/T meno quella sui multipli, in banda. «Proiezione» è la parte reale della proiezione dello
spettro in banda sulla forma calcolata della perdita (1 = tutta la perdita prevista).

| variante | P medio | P massimo | sopra il 99% gaussiano | 14 indipendenti | M medio | differenza | controllo su 1/T / a metà | proiezione |
|---|---|---|---|---|---|---|---|---|
| nessuna (paragrafi 13-19) | 1,165 | 1,967 | 2 su 26 | 1,177 ± 0,096 | 2,181 | +0,178 ± 0,052 | 0,985 / 1,015 | +1,038 ± 0,140 |
| media tolta | 1,092 | 1,739 | 1 su 26 | 1,107 ± 0,080 | 2,096 | −0,005 ± 0,022 | 1,000 / 1,000 | +0,038 ± 0,140 |
| polinomio di grado 3 | 1,092 | 1,734 | 1 su 26 | 1,107 ± 0,080 | 2,095 | −0,006 ± 0,022 | 1,000 / 1,000 | +0,021 ± 0,140 |
| polinomio di grado 5 | 1,093 | 1,735 | 1 su 26 | 1,109 ± 0,080 | 2,096 | −0,009 ± 0,021 | 1,000 / 1,000 | +0,025 ± 0,139 |
| finestra di Hann | 0,925 | 1,586 | 0 su 26 | 0,943 ± 0,080 | 1,743 | −0,007 ± 0,013 | 0,998 / 1,001 | −0,004 ± 0,014 |

La finestra di Hann ha le sue soglie gaussiane (4.000 spettri): M 99% 2,886, P 95% 1,651, P 99% 2,018, contro 1,679
della finestra rettangolare. «Media tolta più Hann» dà gli stessi numeri di Hann da sola fino alla terza cifra.

**Contro la previsione** (`statica_2z_previsione.txt`).
- Somma di v0 = 1 esatto: giusto.
- Proiezione sulla perdita 1 con incertezza 0,25: giusto (+1,038 ± 0,140).
- Differenza fra metà passo e multipli di 1/T +0,16 ± 0,08: giusto (+0,178 ± 0,052).
- Tolta la media, P medio fra 1,08 e 1,10: giusto (1,092). Sopra pG 1 oppure 2: giusto (1, la striscia 180-269 lato +
  a 1,739).
- Polinomio entro 0,02 dalla media tolta: giusto (0,000 e 0,001).
- **Impreciso**: M medio «quasi uguale, da 2,18 a 2,15». Scende a 2,096.
- **Sbagliato**: finestra di Hann, P medio «fra 1,0 e 1,1». Esce 0,925. Le coppie cambiano molto una per una (striscia
  180-269 lato +: 1,967, poi 1,739 con la media tolta, poi 0,898 con Hann; striscia 90-179 lato −: 0,987, 0,853,
  1,468): la finestra pesa il centro della ripresa e guarda in pratica un altro pezzo di dato.
- Eccesso che resta: avevo scritto 0,08-0,10 non distinguibile da zero. Sui 14 indipendenti resta 0,107 con errore
  0,080 (1,3 errori). Con Hann il segno si inverte (0,943 ± 0,080). Non lo so spiegare e non lo distinguo da zero.

**Riconteggio delle soglie con la media tolta** (`stretta_2z_media.log`, stessi bersagli e stesse 20 realizzazioni del
paragrafo 19). kG 2,947 e pG 1,680 (erano 2,952 e 1,679). Terreno nelle finestre di controllo: p99 1,566 (era 1,561),
k99 2,589 (era 2,650). In banda senza bersaglio: P fra 0,619 e 1,739, mediana 1,057; sopra pG 1 coppia, sopra p99 2;
M sopra kG nessuna, sopra k99 1. σ senza bersaglio 1,101e-2 (54,7 µm) sulle prime 90 righe e 1,071e-2 (53,2 µm) sulle
ultime; P senza bersaglio 1,092 e 0,849.

Soglia 19 su 20 in µm, prime 90 righe / ultime 90 righe.

| bersaglio | P > pG | M > kG | P > p99 | M > k99 |
|---|---|---|---|---|
| sinusoide 2,3 Hz | 250 / 400 | 250 / 250 | 250 / 300 | 200 / 200 |
| sinusoide 2,6 Hz | 500 / 400 | 300 / 200 | 400 / 400 | 250 / 200 |
| rumore 2,3 Hz Q 20 | 300 / 400 | 400 / 400 | 300 / 300 | 300 / 400 |
| rumore 2,3 Hz Q 10 | 300 / 300 | 400 / 400 | 250 / 300 | 400 / 300 |
| rumore 2,3 Hz Q 5 | 400 / 400 | 500 / 500 | 400 / 400 | 400 / 400 |
| rumore 2,6 Hz Q 20 | 400 / 400 | 500 / 700 | 400 / 400 | 400 / 500 |
| rumore 2,6 Hz Q 10 | 400 / 400 | 400 / 700 | 400 / 400 | 400 / 500 |
| rumore 2,6 Hz Q 5 | 500 / 500 | 700 / 700 | 500 / 500 | 500 / 500 |
| rumore 2,0 Hz Q 20 | 700 / 1.000 | 700 / 1.000 | 700 / 1.000 | 500 / 1.000 |
| rumore 2,0 Hz Q 10 | 700 / 700 | 1.000 / 1.000 | 700 / 700 | 700 / 700 |
| rumore 2,0 Hz Q 5 | 700 / 700 | 1.000 / 1.000 | 700 / 700 | 700 / 700 |

- Contro il paragrafo 19: 64 valori su 88 uguali, 16 più bassi, 8 più alti, nessuno oltre un gradino.
- Sulla scala del protocollo (1.000, 300, 100), con P > pG: sulle prime 90 righe **300 µm** per la sinusoide a 2,3 Hz
  e per il rumore a 2,3 Hz con Q 20 e 10; sulle ultime 90 righe 300 µm solo per il rumore a 2,3 Hz con Q 10. Tutto il
  resto **1.000 µm**. Sulle ultime righe è peggio del paragrafo 19 per 2 bersagli (sinusoide a 2,3 Hz e rumore a
  2,3 Hz Q 20: a 300 µm ritrovati 18 volte su 20). Lì la perdita dava una mano al bersaglio: P senza bersaglio scende
  da 0,990 a 0,849.
- **100 µm non vengono ritrovati.** Con P 0 su 20 in tutti i 22 casi. Con M > kG: sinusoide 0, 5, 8 e 0 su 20, rumore
  0 su 20 in 17 casi e 1 su 20 in 1. Con M > k99: sinusoide 3, 7, 10 e 0, rumore al massimo 4 su 20. Da 30 µm in giù
  0 su 20 ovunque (154 righe).
- Col bersaglio a 1.000 µm σ sale del 3,1-3,9% (sinusoide) e del 2,5-12,5% (rumore).

**Contro la previsione** (`stretta_2z_media_previsione.txt`).
- kG e pG entro 0,03: giusto. p99 entro 0,03: giusto.
- **Sbagliato**: k99 entro 0,03 da 2,650. Esce 2,589. Lettura mia: le finestre di controllo che non si sovrappongono
  sono 7 per coppia, circa 180 in tutto, e il 99% poggia su 1 o 2 di quelle. La forchetta di 0,03 era troppo stretta.
- Fondo come in `statica_2z.log`, prime righe P 1,092: giusto.
- Ogni soglia al massimo di un gradino, almeno 55 su 88 uguali: giusto (64).
- Sulla scala del protocollo ancora 300 o 1.000 µm, mai 100: giusto.
- 100 µm, rumore 2 su 20 o meno con le soglie gaussiane, sinusoide 10 su 20 o meno: giusto (1 e 10).
- Da 30 µm in giù 0 su 20: giusto.

**Lettura mia.**
- La perdita c'è e ha le firme previste: proiezione 1,04 ± 0,14, differenza +0,178 ± 0,052, tutte e due a zero con la
  media tolta. Spiega 0,073 dell'eccesso di P medio (da 1,165 a 1,092). Il resto (0,107 ± 0,080 sui 14 indipendenti)
  non è distinguibile da zero.
- Sul terreno basta togliere la media, perché la parte ferma è piatta. Il polinomio non aggiunge niente. La finestra
  di Hann toglie la perdita ma allarga la statistica e cambia il dato che si guarda.
- Le soglie del paragrafo 19 restano dove erano: sinusoide da 0,2-0,5 mm secondo la statistica, rumore a banda stretta
  da 0,3-1 mm, 100 µm non ritrovati. Su questa striscia di roccia il protocollo dice «non valutabile». Tutto sopra la forchetta del
  protocollo (0,01-0,2 mm) e molto sopra 1 µm.
- La media tolta l'ho scelta dopo aver visto il dato del terreno. La ragione è la perdita, non la soglia: in 8 casi su
  88 la soglia peggiora.

**Per la piramide (ipotesi mie, si decidono nel secondo sigillo, niente di calcolato lì).**
- Togliere sempre la media dalla serie prima dello spettro, e scriverlo nel sigillo come parte dello stimatore.
- La perdita ha ampiezza fissa mentre σ scende con la radice del numero di punti. Conto mio coi numeri del terreno:
  con 4 volte più punti P atteso in banda 1,24, con 9 volte 1,49, con 16 volte 1,79, e sui massimi dei lobi a 2,3 Hz
  1,2 σ con 9 volte. Sarebbe un falso «in banda sopra il controllo». Nella previsione avevo scritto «circa 0,7» per 9
  volte: non avevo contato che sale anche il controllo, il conto rifatto dà +0,49.
- Se la parte ferma della piramide è piatta lungo la ripresa non lo so. Guardarla per tratti è una serie nel tempo
  lento di punti della piramide: vietata prima del sigillo. Se non è piatta la media non basta e serve il polinomio.
- La differenza fra metà passo e multipli di 1/T nelle bande di controllo (qui 0,030 senza media tolta, 0,000 con) è
  una spia della perdita che non guarda la banda vera. Il suo errore sul terreno non l'ho calcolato.
- Fissare tutte e due le statistiche, P e M, con le soglie gaussiane della finestra rettangolare a media tolta.

**Restano sul terreno**: punto singolo (va dichiarata prima la sua luminosità), metà vicina e metà lontana, punto
aperto 4 (riferimento debole del pianoro; cambiare terreno sarebbe la settima deviazione e va scritta prima).

## 21. Il punto singolo aggiunto al grezzo, sul terreno (10/11, scritto prima di misurarlo)

Solo terreno, finestra `piao`. Nessun punto della piramide. Il protocollo chiede i bersagli finti «sia come punto
singolo aggiunto al grezzo, sia come moto comune di una regione intera». La regione è nei paragrafi 14-20. Qui il
punto. Previsione in `punto_2z_previsione.txt` (06:31:43Z), scritta prima dello script. Il protocollo non si cambia.

**Cosa aggiungo io, perché il protocollo non lo dice.**
- **Quanto è brillante il punto.** SCR = |A k|² / 3.643, dove k = 63,417 è il valore che un punto di valore 1 prende
  nell'immagine e 3.643 è l'intensità media della finestra. Scala da 10 a 60 dB a passi di 10. A è reale e positivo:
  una sola fase rispetto al terreno sotto. Per confronto, sulla faccia ovest i punti brillanti veri hanno un contrasto
  di 11-13 dB di mediana e nessuno supera 20 dB (paragrafo 10).
- **Dove.** 13 posizioni, una alla volta: riga 90k + 45 della finestra, colonna 64, cioè il centro di ognuna delle 13
  strisce da 90 righe dei paragrafi 16-20. Ogni punto ha il suo file di grezzo e la sua serie a blocchi, calcolata
  solo sui 11.520 punti della sua striscia. Non si mettono tutti in un file solo: un punto fermo a 90 righe di distanza
  entra nello stimatore come una riga a 2,3 Hz (0,0256 Hz per riga).
- **Ampiezze.** La scala dei paragrafi 16-20 (da 1.000 a 0,03 µm) più 5.000, 3.000 e 2.000 µm.
- **Secondo stimatore.** Oltre alla striscia 90 x 128 a pesi uniformi (lo stimatore dei paragrafi 16-20), il riquadro
  di 5 righe per 5 colonne attorno al punto. Sulla piramide scegliere i punti brillanti guardando l'immagine sarebbe
  scegliere le regioni dai risultati e non dalla geometria: una deviazione, da dichiarare nel secondo sigillo se serve.

**Come.**
- Il punto è messo nel grezzo fermo, con `proietta` (valore 1, stesse correzioni `tcq`). La sua serie a blocchi P esce
  da `retroproietta_serie` su quel file. Il moto si mette sui blocchi come nei paragrafi 14-15: S' = S + A m_b P, con
  m_b = exp(i β d(t_b)). Per una posizione (la centrale) il moto viene messo anche impulso per impulso, a 2,3 Hz, 100 e
  4.570 µm, e si confronta.
- Stimatore, statistiche e soglie come nel paragrafo 20: media tolta, P e M nella banda primaria 2,06-2,60 Hz, σ dalle
  bande di controllo col bersaglio dentro, soglie gaussiane pG 1,680 e kG 2,947 (lo script le ricalcola e devono
  tornare). Bersagli come nei paragrafi 18-20: sinusoide a 2,3 e 2,6 Hz in 20 fasi, rumore a banda stretta a 2,3, 2,6
  e 2,0 Hz con Q 20, 10 e 5, le stesse 20 realizzazioni.
- Soglia = l'ampiezza più piccola ritrovata almeno 19 volte su 20 scendendo dalla più grande, con P > pG. M > kG
  accanto. I due lati dello spettro si contano separati: 26 coppie posizione/lato per ogni SCR.
- **Controllo senza moto**: lo stesso punto fermo, a ogni SCR, sulle 26 coppie. Dice quanti falsi «ritrovato» dà un
  punto brillante che non si muove.

**Limiti dichiarati prima.**
- Il punto finto è proiettato con la stessa geometria con cui si mette a fuoco. Non porta gli errori di fase di una
  ripresa vera, quindi le soglie agli SCR alti sono ottimistiche per un punto vero.
- I due lati non vengono combinati. Combinarli potrebbe abbassare la soglia fino a 1,4 volte: non calcolato.
- Le soglie pG e kG sono gaussiane. Con un punto solo il rumore in banda viene da 21 righe di una colonna di terreno:
  se regge l'ipotesi gaussiana lo dice il controllo senza moto, non lo so prima.

**Risultati (10/11, `punto_2z_prepara.log` e `punto_2z.log`), messi contro la previsione.** Solo terreno, finestra
`piao`. I numeri sono riletti dai due log.

*Controlli alla lettera.*
- Guadagno dei 13 punti: da 63,17 a 63,31, cioè da 0,17% a 0,39% sotto 63,417. **Previsione sbagliata** («entro lo
  0,2%»): reggono solo le due strisce ai capi (0 e 12). Il minimo è al centro (striscia 6, 0,99612, fase +0,055°) e
  risale verso i capi. La causa non l'ho cercata. L'SCR vero sta quindi 0,015-0,034 dB sotto quello dichiarato: non
  sposta niente su una scala a gradini di 1,2-1,5 volte.
- Energia del punto nella striscia / |k|²: 1,1797-1,1809 (previsto 1,181 entro 0,01: regge). Nel riquadro
  1,1002-1,1049 (avevo scritto 1,1088 senza tolleranza: sta 0,4-0,8% sotto).
- Senza punto: kG 2,947 e pG 1,680 tornano. Prima striscia σ 1,145e-2 (lato +) e 1,101e-2 (lato −, quello previsto).
  Sulle 26 coppie σ medio 1,033e-2, P fra 0,619 e 1,739, 1 sopra pG, nessuna M sopra kG.
- Formula riordinata contro il conto alla lettera: differenza massima 2,39e-6 e 8,84e-7 del rumore a 30 dB, 2,03e-5 e
  1,51e-5 a 60 dB (previsto sotto 1e-4: regge).
- Moto impulso per impulso contro moto sui blocchi, striscia 6, 2,3 Hz, 100 e 4.570 µm: rapporto 0,9976-0,9980 col
  punto da solo, 0,9978-0,9979 col terreno a 40 e 60 dB (previsto 0,9978: regge).

*Risposta al moto del punto (mediana sulle 26 coppie, 100 µm a 2,3 Hz), da 10 a 60 dB.*
- Striscia: 0,0012 · 0,0107 · 0,0938 · 0,5077 · 0,9098 · 0,9891 (previsto 0,001 · 0,010 · 0,093 · 0,506 · 0,911 ·
  0,990: regge).
- Riquadro: 0,3202 · 0,8080 · 0,9748 · 0,9957 · 0,9994 · 1,0000 (previsto 0,307 · 0,816 · 0,978 · 0,998 · 1 · 1:
  regge). A 10 e 20 dB cambia molto da posizione a posizione (0,26-0,53 e 0,70-0,92), perché il terreno sotto il
  riquadro va da 1.490 a 6.457 contro 3.643 di media.

*Rumore per passo di frequenza (mediana, µm), da 10 a 60 dB.*
- Striscia: 43.683 · 4.886 · 516 · 70,5 · 16,6 · 6,0. Riquadro: 2.565 · 555 · 160 · 50,0 · 16,2 · 6,2.
- La previsione (5.170 / √SCR: 163 · 52 · 16 · 5,2 da 30 a 60 dB) valeva «quando il punto domina». Regge sul riquadro
  (160 · 50 · 16,2 · 6,2) e sulla striscia a 50 e 60 dB. Sulla striscia a 40 dB il punto è solo metà dell'energia
  (70,5), a 30 dB comanda il terreno (516).

*Controllo senza moto (punto fermo, coppie su 26 sopra pG), da 10 a 60 dB.*
- Striscia: 1 · 1 · 2 · 1 · 2 · **25**. Riquadro: 3 · 2 · 1 · 0 · 1 · **24**. Con M sopra kG: striscia 0 · 0 · 0 · 1 ·
  2 · 8, riquadro 0 · 1 · 1 · 2 · 2 · 10.
- A 10 e 20 dB la striscia è come senza punto (previsto: regge). A 50 dB 2 e 1 (previsto fra 2 e 6).
- **A 60 dB la previsione è sbagliata**: avevo scritto fra 2 e 6, sono 25 e 24. Il punto fermo dà P mediano 2,217
  (striscia) e 2,138 (riquadro) contro pG 1,680. Avevo scritto che la perdita della parte ferma (circa 0,001) sarebbe
  stata «visibile a 60 dB», dove σ vale 1,198e-3 e 1,250e-3: il verso c'era, la misura no. Che la causa sia quella
  perdita resta un'ipotesi, non l'ho verificato. Risposta alla domanda lasciata aperta: **le soglie gaussiane pG e kG
  non reggono per un punto solo a 60 dB**.

*Soglie 19 su 20 con P > pG, mediana (minimo-massimo) sulle 26 coppie, µm.*
- Come leggere «0,03». Nelle coppie in cui il punto fermo supera già pG, `soglia()` scende fino in fondo alla scala e
  scrive 0,03. Sono falsi allarmi, non ritrovamenti. Lo dichiaro adesso, dopo aver visto i numeri: i conteggi restano
  scritti come sono usciti. A 40 e 50 dB tocca 1-2 coppie su 26 e non sposta le mediane. A 60 dB le tocca quasi tutte.
- Sinusoide a 2,3 Hz, striscia: 10 e 20 dB mai in 25 coppie su 26 (la ventiseiesima è il falso allarme). 30 dB mai in
  25 su 26 (una a 2.000). 40 dB **400** (fino a 500; previsto 300-600: regge). 50 dB **100** (fino a 150; previsto
  80-150: regge). 60 dB non leggibile (previsto 25-40: non verificabile).
- Sinusoide a 2,3 Hz, riquadro: 10 dB mai. 20 dB mai in 22 su 26, 2.000-3.000 nelle altre 4 (previsto non ritrovato:
  regge per la maggior parte). 30 dB **1.000** (250-2.000; previsto 780-1.280: regge la mediana). 40 dB **250**
  (150-400; previsto 245-400: regge). 50 dB **100** (previsto 77-126: regge). 60 dB non leggibile.
- Sinusoide a 2,6 Hz: striscia 500 a 40 dB e 150 a 50 dB; riquadro 2.000 a 30 dB, 400 a 40 dB, 125 a 50 dB. Avevo
  scritto «come a 2,3 entro un gradino»: regge ovunque tranne il riquadro a 40 dB (250 contro 400, due gradini).
- Rumore a banda stretta, Q 20 / 10 / 5. Striscia a 40 dB: 400 / 450 / 500 a 2,3 Hz, 700 / 600 / 700 a 2,6 Hz, 1.000
  a 2,0 Hz. Striscia a 50 dB: 100 / 100 / 150, poi 150, poi 200. Riquadro a 30 dB: 1.000 / 1.000 / 2.000 a 2,3 Hz,
  2.000 a 2,6 Hz (non ritrovato in 0, 4 e 9 coppie), a 2,0 Hz mai in 13-15 coppie su 26. Riquadro a 40 dB: 300 / 350 /
  400, poi 400 / 400 / 500, poi 700. Riquadro a 50 dB: 100, poi 150, poi 200 / 175 / 200.
  Rapporti con la sinusoide a 2,3 Hz: 1-1,6 a 2,3 Hz (previsto 1-1,2: sopra con Q 5), 1,5-2 a 2,6 Hz (previsto 1-1,5:
  sopra), 1,75-2,8 a 2,0 Hz (previsto 2-3: regge).
- Fra posizioni avevo previsto 2-3 gradini di dispersione. **Sbagliato sul riquadro**: a 30 dB va da 250 a 2.000 (6
  gradini), a 40 dB da 150 a 400 (4).

*Sulla scala del protocollo (sinusoide a 2,3 Hz, coppie su 26 con almeno 19 fasi su 20).*
- **100 µm**: a 40 dB 1 coppia sulla striscia (il falso allarme) e 0 sul riquadro. A 50 dB 25 e 26. A 2,6 Hz, sempre
  a 50 dB, solo 12 e 13. Previsto «solo da 50 dB»: regge, a 2,6 Hz a metà.
- **30 µm**: a 50 dB 2 e 1 coppie, che sono i falsi allarmi. A 60 dB 26 e 26, ma col controllo fermo che scatta in
  25 e 24: non si legge.
- **1 µm** (la precisione che dichiarano loro): fuori dalla scala. Col rumore misurato (16 µm a 50 dB, 6 a 60 dB)
  servirebbero oltre 80 dB di contrasto. È un conto mio sulla legge 1/√SCR, non una misura.

*Cosa resta scritto.*
- Un punto solo serve a vedere 100 µm solo se sta almeno 50 dB sopra la roccia che ha intorno. A 10 e 20 dB non si
  ritrova nemmeno a 5.000 µm (striscia) o solo in poche coppie da 2.000-3.000 (riquadro).
- Il punto finto è il caso migliore: è proiettato con la stessa geometria con cui si mette a fuoco (limite scritto
  prima). Un punto vero sta peggio.
- Sulla faccia ovest i punti brillanti veri hanno 11-13 dB di mediana e nessuno supera 20 dB (paragrafo 10). Quanto
  vale la soglia sulle facce non è misurato: si misura lì, fuori banda, dopo averlo dichiarato.

**Per la piramide (ipotesi mie, si decidono nel secondo sigillo, niente di calcolato lì).**
- La via del punto singolo sulle facce non arriva a 100 µm con questa ripresa, se i contrasti sono quelli del
  paragrafo 10. Resta la via della regione (strisce di bordo, paragrafi 16-20), che sulla roccia dà 0,2-0,5 mm.
- Prima di usare punti brillanti da qualunque parte va tolta la perdita della parte ferma per un punto solo (difetto
  del mio stimatore, come nel paragrafo 20), e va scritto prima come.
- Restano sul terreno: metà vicina e metà lontana, punto aperto 4.

## 22. Il cieco: cosa si toglie dalle serie prima di guardare la piramide (10/11, scritto prima di misurarlo)

*Perché serve.* Il protocollo vuole lo stimatore messo a punto sulla piramide con bersagli finti fuori banda, e niente
calcolato lì fra 1,7 e 2,9 Hz prima del secondo sigillo. Una serie a blocchi di un punto della piramide contiene tutte
le frequenze, banda vera compresa: per questo i paragrafi 12 e 20 la vietano. Il cieco è il modo di averla senza la
banda vera. Questo paragrafo lo definisce e lo prova sul terreno. I divieti sulla piramide non si levano qui.

*Cosa c'è davvero nella serie di un punto p* (prima della formula).
- (a) la parte ferma di p, a 0 Hz;
- (b) i riflettori fermi delle altre righe, ognuno a 0,0257 Hz per riga di distanza (77,9 righe = 2,0 Hz, paragrafo 11);
- (c) un eventuale moto di p a frequenza f, a ±f e alle armoniche;
- (d) il moto dei riflettori delle altre righe, a 0,0257 × righe ± f.

*Definizione.*
1. Finestra di Blackman sui 2.054 blocchi, divisa per la sua media (una riga ferma resta alta 1).
2. Trasformata sui blocchi (equispaziati: 16 ms, scarto massimo 2e-7 s), azzerate le celle 53…98 dei due segni
   (1,6127…2,9820 Hz, 92 celle su 2.054), antitrasformata.
3. Su disco e nei log vanno solo serie e storie così trattate.
4. Lo stimatore è quello dei paragrafi 13-20 (pesi dall'immagine dello stesso punto, trasformata semplice) applicato
   alla serie cieca. Quindi la finestra di Blackman entra nello stimatore, una volta sola. È una modifica dello
   stimatore: il protocollo la permette al passo 2, ma i numeri dei paragrafi 13-21 erano con la finestra
   rettangolare e vanno rimisurati.
5. Sulle serie cieche non si valuta niente fra 1,5 e 3,1 Hz: il codice si ferma. Fra 1,50 e 1,61 e fra 2,98 e 3,10 Hz
   la serie non è né tolta né intera.

*Perché Blackman e perché quelle celle.* Conti miei, sola matematica sui tempi dei blocchi, fatti prima di scrivere
questo paragrafo, nessun campione radar.
- Prima idea, un proiettore pieno sulla banda 1,6-3,0: toglie anche il 13% dell'energia di una riga a 3,3 Hz e il 57%
  a 3,10 Hz. Scartato: rovina la prova fuori banda.
- Blackman con le celle 53…98: di un tono qualunque fra 1,7 e 2,9 Hz resta al massimo 1,15e-3 in norma (a 2,900 Hz;
  mediana 4,25e-5) e la cella più alta che resta vale 1,07e-3 della riga, cioè −59 dB. Una riga fra 3,10 e 3,90 Hz
  cambia al massimo di 1,7e-4 e il rumore bianco fra 0,9999 e 1,0017 in potenza. Fra 4,1 e 7,9 Hz 2,3e-7.
- Celle 52…99: resta 8,1e-4, ma il rumore a 3,1 Hz va da 0,994 a 1,008. Celle 51…100: resta 5,3e-4, ma la riga a
  3,10 Hz cambia di 8,4e-3. Finestra di Hann con 1,6-3,0: resta 5,2e-3.
- Scelte le 53…98 perché lasciano intere le bande di controllo del protocollo, che partono da 3,1 Hz.

*Cosa costa.* Su fondo bianco il rumore per riga sale di 1,314 volte (radice di 1,7276, la media di w²). Quanto vale
sulla roccia si misura adesso.

*Cosa dovrebbe dare oltre al cieco* (ipotesi mia, da misurare): la perdita della parte ferma del paragrafo 20 sparisce
alla radice, perché la riga a 0 Hz non ha più code a 3 Hz. E una riga forte, per esempio uno spigolo brillante a
qualche centinaio di righe, non sporca le frequenze lontane. Sulla piramide spigoli e linea sud stanno 8-19 dB sopra
il resto (paragrafi 10-11).

*Cosa il cieco non nasconde.* Limiti dichiarati prima.
- La voce (d). Il moto in banda di un riflettore di un'altra riga compare nella serie di p anche fuori banda. Coi pesi
  presi dall'immagine dello stesso punto si somma senza fase, come rumore: J1 volte il fondo, 2% in ampiezza per
  100 µm (conto mio). Si leggerebbe solo correlando la serie di un punto con l'immagine di un'altra riga. Resta
  vietato: sulla piramide i pesi sono l'immagine dello stesso punto, mai spostata, e restano i divieti sugli scarti
  di 62-119 righe nelle immagini (paragrafi 9 e 11).
- Le armoniche. Un moto in banda di ampiezza A ha una riga a 2f (4,0-5,2 Hz, dentro la banda di controllo 4,1-5,9)
  alta J2. Vale come una riga di 0,01 µm per A = 10 µm, 1,0 µm per 100 µm, 9 µm per 300 µm, 99 µm per 1 mm (2.485 µm
  per radiante). È fisica, non è il filtro: le bande di controllo del protocollo la contengono comunque. Se in una
  banda di controllo della piramide compare una riga, si scrive con la sua frequenza.
- Le immagini a piena apertura già fatte contengono le copie (paragrafo 11). Non cambia niente.

*Il bersaglio finto sotto il cieco.* Il conto alla lettera di `prova` (passo2z_stretta.py) vuole la serie intera del
corpo finto: serve a rifare l'immagine col bersaglio e i pesi. In banda quella serie è l'autocorrelazione
dell'immagine a 62-117 righe, che sulla piramide è vietata. Quindi sulla piramide (da dichiarare nel paragrafo 23,
non adesso) serie vera e serie del corpo finto resteranno in memoria dentro una sola funzione, che fa il conto alla
lettera per ogni ampiezza, fase e forma e fa uscire solo le storie già accecate e l'immagine a piena apertura. Niente
approssimazioni sul bersaglio.

*Prova sul terreno.* Finestra `piao`, serie già su disco, nessun punto della piramide. Codice `codice/cieco.py`
(finestra, celle, guardia sulle frequenze) e `codice/passo2za_cieco.py`. Previsioni in
`log/cieco_2za_previsione.txt` (2026-11-10T08:22:41Z): scambio fra accecare e sommare; sigma di controllo con e senza
cieco; riga di un bersaglio fuori banda; bersaglio in banda a 100, 1.000 e 5.000 µm guardato solo fra 3,1 e 7,9 Hz.

*Risultati sul terreno* (10/11/2026, `log/cieco_2za.log`, 137 s; sigillo ricontrollato prima del lancio,
`c3521b3417abf573`). Finestra `piao`, nessun punto della piramide. Le previsioni sbagliate restano scritte.

- Matematica rifatta nel log: uguale a quella scritta prima (1,15e-3 a 2,900 Hz, mediana 4,25e-5, cella più alta
  1,07e-3; riga fra 3,10 e 3,90 Hz 1,7e-4; fra 4,1 e 7,9 Hz 2,3e-7).
- Profilo di potenza dei blocchi (media 1): minimo 0,712, massimo 1,352; primi 100 blocchi 1,073, centrali 0,972,
  ultimi 0,995. Se rumore e parte ferma lo seguono: rumore per 1,303, riga per 0,985, riga/rumore per 0,756.
- A, giusta. Accecare prima o dopo la somma: 1,67e-6 della parte ferma. Celle tolte: 5,95e-17.
- B1, giusta. Rettangolare con la media tolta: 1,145e-2 e 1,101e-2 sulla striscia 0-89, come `stretta_2z_media.log`.
- B2, giusta. Blackman contro rettangolare sulle 26 coppie: mediana 1,340, media 1,329, minimo 1,157, massimo 1,469,
  scarto 0,071 (5,4%).
- B3, giusta su sigma e SBAGLIATA su M e P. Sigma cieco contro Blackman: al massimo 1,5e-4. M cambia fino a 4,3e-2 e
  P fino a 3,1e-3 (avevo scritto 1e-3). Causa cercata e trovata, sotto.
- B4, giusta. Con Blackman togliere o no la media cambia sigma di 1,3e-7 al massimo. Il difetto del paragrafo 20 è
  chiuso alla radice: la media non si toglie più.
- C1, giusta. Riga del bersaglio fuori banda, cieco contro Blackman: al massimo 2,2e-4.
- C2, giusta. Riga Blackman contro rettangolare: 0,977-1,004.
- C3, giusta sulla striscia 0-89 (0,774-0,787) e SBAGLIATA di poco sulle ultime 90 righe (0,696-0,705, 3 valori su 6
  sotto lo 0,70 che avevo scritto). Costo del nuovo stimatore sulla roccia: soglie più alte di 1,27-1,44 volte.
- D1, giusta. Celle tolte col bersaglio in banda: al massimo 8,6e-17.
- D2 (100 µm a 2,3 Hz, guardato solo fra 3,1 e 7,9 Hz). |V| cambia di 0,015-0,016 sigma efficace: dentro
  l'intervallo ma sul bordo basso, il valore centrale che avevo scritto (0,03) era il doppio. Massimo 0,041-0,055,
  giusta. Sigma di controllo: da -8,0e-4 a +2,7e-3, SBAGLIATA in 1 caso su 4 (avevo scritto sotto 1e-3). M massimo
  2,18-2,32 contro 2,21 e 2,29 senza bersaglio, P 1,516-1,573 contro 1,544 e 1,574: non crescono. Riga a 4,6 Hz
  0,00-0,04 sigma: non si vede.
- D3 (1.000 µm). |V| cambia di 0,174-0,183 sigma efficace, giusta. Riga a 4,6 Hz: 1,81e-2, 1,83e-2, 1,92e-2 e
  2,27e-2 (1,20-1,61 sigma), SBAGLIATA in 3 casi su 4 (avevo scritto 0,020-0,023). Sigma di controllo sale
  dell'1,7-5,5%, SBAGLIATA in 2 casi su 4 (avevo scritto meno del 3%). M massimo 2,25-2,50, P 1,403-1,575.
- D4 (5.000 µm, 2,012 rad). Riga a 4,6 Hz 0,280-0,310 (19,8-21,3 sigma) contro 0,36-0,41: SBAGLIATA. Riga a 6,9 Hz
  0,082-0,111 (5,4-7,9 sigma) contro 0,13-0,15 e circa 9 sigma: SBAGLIATA. Sigma di controllo sale di 2,7-2,8 volte,
  M 7,2-7,5, P 5,6-5,7. Il moto si vede, come dichiarato. Perché le righe siano più basse di J2 e J3 non l'ho
  verificato. Ipotesi mia: a 2 rad l'immagine col bersaglio, da cui escono i pesi, cambia molto (J0 = 0,217). Non
  lo inseguo: a 5.000 µm serve solo a mostrare il limite, non entra in nessuna taratura.

*Perché M e P cambiano più del previsto* (`codice/passo2za_dove.py`, `log/cieco_2za_dove.log`, 38 s; previsione in
`log/cieco_2za_dove_previsione.txt`, 2026-11-10T08:33:11Z). Il cieco azzera celle intere, ma le storie si valutano su
una griglia 4 volte più fitta, col nucleo rettangolare, che fuori dalle celle intere ha code che calano come
1/distanza. Il rumore delle celle sul bordo del taglio (97..100 e 51..54) viene tolto solo in parte e le sue code
restano. Conto mio: differenza fra storia cieca e non cieca circa 0,174 |sin(pi x)| / d sigma, con d la distanza in
celle dal bordo e x la frazione di cella; 0,123/d in media sulla griglia.

| fascia (Hz) | terreno, 26 coppie | rumore bianco finto, 400 coppie | previsto |
|---|---|---|---|
| 3,10-3,20 | 0,0196 | 0,0247 | 0,015-0,035 |
| 3,20-3,90 | 0,0074 | 0,0092 | 0,006-0,012 |
| 4,1-5,9 | 0,00224 | 0,00253 | 0,0015-0,0035 |
| 6,1-7,9 | 0,00127 | 0,00135 | 0,0008-0,002 |

(|V cieco - V Blackman| diviso sigma, valore efficace.) P2, P3 e P4 giuste: il terreno sta al 79-94% del rumore
bianco, i punti a mezza cella valgono 1,406-1,415 volte quelli a un quarto (1,414 dal conto). Massimo sul terreno
0,075 sigma a 3,119 Hz. P1 SBAGLIATA: sulle celle intere la differenza non è sotto 1e-9, è 3,4e-8…7,5e-8. Ipotesi mia,
non verificata: i tempi dei blocchi sono equispaziati solo entro 2,1e-7 s, il filtro li tratta come una griglia e la
trasformata usa i tempi veri. In pratica è zero.

Non è banda vera che esce: un tono fra 1,7 e 2,9 Hz lascia al massimo 1,15e-3 in norma, e la norma limita ogni
frequenza, sulla griglia e fuori. Sono code di rumore di 2,95-3,04 e 1,55-1,64 Hz, alte lo 0,1-2% di sigma. Lo
stimatore non cambia: sulla piramide dato e bersagli finti passano dallo stesso cieco e dalla stessa griglia.

*Cosa resta fissato da qui.*
1. Stimatore dei passi dopo: finestra di Blackman divisa per la media, cieco sulle celle 53..98, media non tolta,
   griglia a quarti di cella da 3,1 Hz in su. Fra 1,5 e 3,1 Hz il codice si ferma (`trasf_cieca`).
2. I numeri dei paragrafi 13-21 sono fatti con la finestra rettangolare: le soglie 19 su 20 sul terreno e il
   pavimento gaussiano (kG 2,947, pG 1,680) vanno rimisurati col nuovo stimatore prima di usarli.
3. Limite misurato del cieco: fino a 100 µm un moto in banda non lascia traccia fuori banda (0,015 sigma). A
   1.000 µm lascia una riga a 4,6 Hz di 1,2-1,6 sigma e alza sigma del 2-5%. A 5.000 µm si vede (20 sigma). Se sulla
   piramide, fuori banda, compare una riga fra 4,0 e 5,2 Hz o un sigma di controllo fuori scala, si scrive con la
   frequenza, come già dichiarato sopra.
4. Cheope non è stata toccata. I divieti sulla piramide restano tutti.

## 22b. Le soglie rimisurate col nuovo stimatore, sul terreno (10/11, scritto prima di misurarle)

Solo terreno, finestra `piao`, serie a blocchi già su disco. Nessun punto della piramide, nessun campione del grezzo.
Codice `codice/passo2zb_soglie.py`, previsioni in `log/soglie_2zb_previsione.txt` (2026-11-10T08:43:31Z).

*Cosa si misura.* Il conto è quello di `passo2z_stretta.py` (paragrafi 18-20: tutta la finestra in moto, statistiche M
e P sul lato libero delle due strisce di bordo, 20 fasi o 20 realizzazioni, soglia 19 su 20), con lo stimatore
fissato nel paragrafo 22.
1. Pavimento gaussiano (kG, pG) con la finestra di Blackman.
2. Soglie in banda sul terreno (2,0, 2,3 e 2,6 Hz, permesse dal protocollo): storia **non** accecata, Blackman,
   banda primaria 2,06-2,60 Hz. È il conto che si farà sulla piramide al passo 3, dopo il secondo sigillo.
3. Soglie fuori banda sul terreno (3,3, 4,7 e 7,3 Hz): storia **accecata**, griglia da 3,1 Hz in su. È il conto che
   si farà sulla piramide prima del sigillo.
4. Il confronto fra 2 e 3, che sulla piramide non si può fare.

*Finestre gemelle (aggiunta mia).* Sulla griglia la banda primaria va da 2,0615 a 2,5940 Hz (71 punti). I bersagli in
banda stanno a +0,2385 Hz dal suo inizio (2,3 Hz), a 0,006 Hz sopra la fine (2,6 Hz) e a 0,0615 Hz sotto l'inizio
(2,0 Hz). Fuori banda uso finestre di 71 punti messe allo stesso modo rispetto al bersaglio: «c» come 2,3, «a» come
2,6, «s» come 2,0. La 3,3c parte da 3,1037 Hz invece che da 3,0615, perché sul cieco sotto 3,1 Hz non si valuta
niente. La 3,3a cadrebbe a 2,76 Hz e non esiste. Le altre: 3,3s 3,3623-3,8948; 4,7c 4,4578-4,9903; 4,7a
4,1611-4,6936; 4,7s 4,7620-5,2945; 7,3c 7,0594-7,5919; 7,3a 6,7627-7,2952; 7,3s 7,3637-7,8962. Stanno tutte dentro
una banda di controllo del protocollo.

*Sigma.* Una regola sola: i punti di controllo a più di 0,5 Hz dalla finestra, col bersaglio dentro. Per la banda
primaria sono tutti i 579, come nei paragrafi 16-20 (il controllo parte da 3,1 = 2,6 + 0,5). Per le gemelle 378-469.

*Bersagli.* Sinusoide (20 fasi) e rumore a banda stretta (20 realizzazioni, oscillatore smorzato del paragrafo 18).
- In banda: sinusoide a 2,3, 2,6 e 2,0 Hz (la 2,0 è nell'elenco del protocollo e nei paragrafi 17-19 mancava);
  rumore a 2,3, 2,6, 2,0 Hz con Q 20, 10, 5, stesse realizzazioni del paragrafo 19.
- Fuori banda: sinusoide a 3,3, 4,7, 7,3 Hz; rumore col Q del protocollo (20, 10, 5) e rumore «a stessa larghezza»,
  con Q moltiplicato per f0/2,3, largo in Hz come quello a 2,3 Hz. Il secondo è un'aggiunta mia: una gobba con Q 5
  a 7,3 Hz è larga 1,46 Hz, 3,2 volte quella a 2,3 Hz, e una finestra di 0,53 Hz ne prende meno.
- Ampiezze: quelle di prima più 1.500 e 2.000 µm, perché con Blackman le soglie a 2,0 Hz possono uscire dalla scala.

*Blackman e gli 0,06 Hz del protocollo.* Il protocollo esclude le frequenze entro 0,06 Hz da 2,000, 4,000, 6,000 e
8,000 Hz (ritmo del radar). Con Blackman il lobo principale è largo 0,091 Hz per parte: il primo punto della banda
primaria (2,0615 Hz) prende il 9,0% di una riga a 2,000 Hz, il secondo il 4,0%. Le bande di controllo partono a
0,1 Hz da 4 e 6 Hz e prendono meno di 1e-3. Sul terreno misuro quanto sono alte quelle quattro righe. Cosa farne sulla
piramide (tenere 2,06 o partire da 2,09) si decide nel secondo sigillo, non qui.

*A cosa serve.* Sulla piramide i bersagli finti si mettono solo fuori banda. La soglia va poi portata in banda, e
come si fa si decide nel secondo sigillo (paragrafo 14). Qui si prova sul terreno, dove tutte e due le misure sono
permesse, se le gemelle fuori banda danno la stessa soglia della banda vera.

*Cosa questa prova non dice.* Il fondo dello spettro a una frequenza f viene dai riflettori a f/0,0257 righe di
distanza (paragrafo 22, voce b): 78-101 righe in banda, circa 128, 183 e 284 righe per 3,3, 4,7 e 7,3 Hz. Sulla
roccia del pianoro è ragionevole che siano uguali, e si misura. Sulla piramide gli scarti di 62-119 righe restano
vietati prima del sigillo: che lì il fondo in banda valga quanto quello fuori banda resta una premessa, da scrivere
come tale nel sigillo.

*Come si conta la soglia* (scritto prima di misurare). Come prima: la più piccola ampiezza ritrovata almeno 19 volte
su 20, scendendo senza buchi dalla più grande ritrovata. Con 1.500 e 2.000 µm in scala può succedere che l'ampiezza
più grande non sia ritrovata e una più piccola sì (a 0,8 rad il bersaglio alza anche sigma): in quel caso la soglia
si scrive lo stesso e accanto si scrive da dove in su non è più ritrovata. «Entro un gradino» nei confronti vuol dire
ampiezze vicine nella scala (2.000, 1.500, 1.000, 700, 500, 400, 300, 250, 200, 150, 100); «nessuna soglia» conta
come un gradino sopra 2.000. Il rumore fuori banda «a stessa larghezza» ha la larghezza di quello a 2,3 Hz per tutte
e tre le finestre: a 2,6 e a 2,0 Hz la gobba vera è larga il 13% in più e in meno, e lo lascio così.

### 22b, risultati (`derivati/log/soglie_2zb.log`, 589 s, impronta del protocollo `c3521b3417abf573` alle 08:48:16Z)

Solo terreno, finestra `piao`, serie già su disco. Cheope non è stata toccata.

**Pavimento gaussiano, Blackman, 16.000 spettri per finestra.** Banda primaria: kG 2,809, pG 2,121, mediana di P
0,958. Gemelle: kG 2,860-2,894, pG 2,230-2,272. Finestre di controllo che scorrono: 99% di M 2,712, di P 1,906.

**Terreno senza bersaglio, 13 strisce per 2 lati.** k99 2,701, p99 1,893 (9.594 finestre). In banda (storia non
accecata): P minimo 0,510, mediana 0,779, massimo 1,684; nessuna coppia sopra pG o kG. Gemelle (storia accecata):
mediane di P 1,103 / 0,978 / 0,951 / 0,823 / 1,005 / 0,843 / 0,997 / 0,847; sopra pG 2 casi su 208, M sopra kG 2 su
208. Righe del ritmo del radar sul terreno: a 2,000 Hz mediana 0,81 sigma, massimo 2,19; entro 0,06 Hz da 2, 4, 6 e
8 Hz il massimo è 2,33 sigma. Sul terreno quelle righe non ci sono.

**Soglie 19 su 20 in banda, µm, P>pG / M>kG** (fra parentesi quelle con la finestra rettangolare, paragrafi 17-20).

| bersaglio | striscia 0-89 | ultime 90 righe |
|---|---|---|
| sinusoide 2,3 Hz | 400 / 300 (250 / 250) | 400 / 300 (400 / 250) |
| sinusoide 2,6 Hz | 500 / 300 (500 / 300) | 700 / 300 (400 / 200) |
| sinusoide 2,0 Hz | nessuna / nessuna | nessuna / nessuna |
| rumore 2,3 Hz Q20 | 700 / 700 (300 / 400) | 700 / 700 (400 / 400) |
| rumore 2,3 Hz Q10 | 500 / 700 (300 / 400) | 500 / 700 (300 / 400) |
| rumore 2,3 Hz Q5 | 700 / 700 (400 / 500) | 700 / 700 (400 / 500) |
| rumore 2,6 Hz Q20 | 700 / 700 (400 / 500) | 700 / 700 (400 / 700) |
| rumore 2,6 Hz Q10 | 700 / 700 (400 / 400) | 1.000 / 1.000 (400 / 700) |
| rumore 2,6 Hz Q5 | 700 / 1.000 (500 / 700) | 1.000 / 1.000 (500 / 700) |
| rumore 2,0 Hz Q20 | 1.500 / 1.000 (700 / 700) | 1.500 / 1.500 (1.000 / 1.000) |
| rumore 2,0 Hz Q10 | 1.500 / 1.000 (700 / 1.000) | 1.000 / 1.500 (700 / 1.000) |
| rumore 2,0 Hz Q5 | 1.000 / 1.000 (700 / 1.000) | 1.000 / 1.500 (700 / 1.000) |

A 200 µm il conteggio più alto di tutto il registro è 14 su 20, a 150 µm 12, a 100 µm 10. Nessun caso in cui
un'ampiezza grande non è ritrovata e una più piccola sì.

**La sinusoide pura a 2,000 Hz non si ritrova nemmeno a 2.000 µm** (0 su 20 a tutte le ampiezze, sulle due strisce).
Sta 2 celle sotto l'inizio della banda primaria (2,0615 Hz) e Blackman ne lascia il 9,0% al primo punto. Il
protocollo esclude già 0,06 Hz intorno a 2,000 Hz, quindi una riga stretta lì era fuori dalla misura fin dal
sigillo; un moto largo intorno a 2,0 Hz si ritrova da 1.000-1.500 µm. Va scritto così nel secondo sigillo.

**Gemelle fuori banda contro la banda vera, stessa striscia e stessa forma** (rumore a stessa larghezza in Hz).
Finestra «c» contro 2,3 Hz: entro un gradino 23 su 24 con P e 23 su 24 con M. Finestra «a» contro 2,6 Hz: 16 su 16 e
16 su 16. Finestra «s» contro 2,0 Hz, rumore: 15 su 18 con P, 17 su 18 con M (lo script conta anche le 6 sinusoidi
senza soglia da tutte e due le parti e stampa 21 e 23 su 24). Sulla roccia del pianoro la soglia misurata fuori
banda sulla storia accecata vale quella in banda entro un gradino.

**Col Q del protocollo le soglie fuori banda sono più alte.** Contro la stessa finestra a stessa larghezza: a 4,7 Hz
da -1 a +3 gradini (30 confronti su 36 fra 0 e +2), a 7,3 Hz da 0 a +4 (28 su 36 fra +1 e +3); a 7,3 Hz con Q 5 non
c'è soglia in 9 casi su 12. Conseguenza per la piramide, da dichiarare nel paragrafo 23: il rumore finto fuori banda
si mette a stessa larghezza in Hz di quello a 2,3 Hz, non a stesso Q. È una deviazione dal protocollo («Q 5, 10, 20»
senza altro), e la soglia portata in banda col Q alla lettera sarebbe più alta di quella vera fino a 4 gradini.

**Previsioni: cosa è tornato e cosa no.**
- Tornate: G1, G2, G4, T3, T4, S1, S2, S3, S6, S7, O1, O2, O3, e i conteggi sopra soglia di T1 e T2.
- G3 sbagliata in parte: pG delle gemelle sopra la primaria di 0,109-0,151 (avevo scritto 0,01-0,12, 4 su 8 fuori);
  kG delle gemelle sopra di 0,051-0,085 (avevo scritto entro 0,05).
- T1 sbagliata: mediana di P in banda 0,779, avevo scritto 1,00-1,12 (era 1,057 con la finestra rettangolare).
- T2 sbagliata in parte: 4 mediane su 8 fuori da 0,90-1,10 (1,103, 0,823, 0,843, 0,847).
- S4 sbagliata sul Q20: 700 con P sulle due strisce, avevo scritto 400-500. S5 sbagliata sul Q10 delle ultime 90
  righe: 1.000 con P, avevo scritto 500-700.
- O4 sbagliata in parte: vedi sopra, a 4,7 Hz 6 confronti fuori da 0-2, a 7,3 Hz 8 fuori da 1-3.

**Cosa non so.** Perché in banda la mediana di P sul terreno scende da 1,057 (rettangolare) a 0,779 (Blackman). Le
gemelle vanno da 0,823 a 1,103, quindi 0,779 è appena sotto la più bassa e può essere il caso. L'altra lettura, che
non ho provato: con la finestra rettangolare una parte del fondo in banda era roba lenta che colava, e Blackman la
toglie. Non cambia le soglie di questo paragrafo, che sono misurate coi bersagli e non con la formula.

**Dove siamo.** Lo stimatore del paragrafo 22 sulla roccia ritrova 19 volte su 20 una sinusoide da 300-400 µm e un
moto a banda stretta da 500-1.000 µm (1.000-1.500 intorno a 2,0 Hz). 100 µm non si ritrovano. Il protocollo, con
100 µm non ritrovati, dice «non valutabile»: questo vale per strisce di 90 righe per 128 colonne di roccia. Sulla
piramide la soglia si misura lì, fuori banda, col paragrafo 23. Cheope non è stata toccata.

## 23. Cheope, faccia ovest, fuori banda: disegno (scritto prima di calcolare)

Scritto il 10/11/2026 prima di qualunque serie nel tempo lento sulla piramide. Protocollo non modificato
(sha256 `c3521b3417abf573…`).

**Cosa si fa.** Si misura quanto è piccola la vibrazione che questo stimatore ritrova sulla faccia ovest di Cheope,
con bersagli finti a 3,3, 4,7 e 7,3 Hz. La banda vera (1,7-2,9 Hz) non si apre: resta per dopo il secondo sigillo.

**Divieti che levo, e solo così.** I paragrafi 12 e 20 vietano le serie a blocchi sulla piramide. Le levo per una sola
funzione (`passo2zd_cheope.py misura`): la serie vera dei punti delle strisce sta in memoria, non va su disco, e da
quella funzione escono solo storie accecate col filtro del paragrafo 22 (celle 53..98 azzerate, 1,6127-2,9820 Hz) e
numeri calcolati su di esse a 3,1 Hz e oltre. `proietta` si usa sui punti della piramide per fare il grezzo finto
(file a parte, solo il bersaglio, costruito dall'immagine a piena apertura: non contiene moti veri).
Restano vietati: ogni valore fra 1,5 e 3,1 Hz, gli scarti di 62-119 righe, la parte ferma a segmenti.

**Regioni** (`passo2zc_maschere.py`, sola geometria, impronta `d7078eaf7decca3e…`). Pixel di `ovestL`, piano di Petrie.
Per ogni colonna la faccia occupa un tratto di righe che sale dalla base (0,131 m di quota per riga) fino allo spigolo
nord-ovest. Striscia S: le prime 78 righe del tratto. Striscia N: 78 righe che finiscono 24 righe oltre l'ultima riga
nominale. Fasce di altezza 1-4 (0 / 34,6 / 69,3 / 103,9 / 138,5 m). Colonne usate: 309 su 409 (tratto di almeno 234 righe).
Pixel: N1 1.170, N2 7.605, N3 7.576, N4 7.751, S1 21.864, S2 1.012, S3 1.008, S4 218. Lato libero: + per N, - per S.

**Deviazioni dal protocollo, dichiarate.**
1. Non le «4 fasce di altezza» intere ma le strisce di bordo dentro ogni fascia (paragrafi 15-16: lo stimatore vede
   solo i bordi in azimut del corpo che si muove).
2. La striscia N è spostata di 24 righe verso l'esterno guardando l'immagine di intensità a piena apertura
   (`bordi_ovest.log`: il bordo nord-ovest arriva a -6 dB a +5,66 m oltre lo spigolo di Petrie; l'ultima riga della
   striscia cade a +5,66 m di mediana). È una scelta presa da un'immagine, non dalla sola geometria.
3. S2, S3, S4 (spigolo sud-ovest, 40 colonne) si riportano ma non entrano nel verdetto: oltre quello spigolo c'è la
   faccia sud, che è lo stesso corpo e nell'immagine è una linea. Il corpo finto qui è la sola faccia ovest.
4. Oltre alle fasce riporto «N tutte» (N1-N4 insieme). È un'aggiunta mia.
5. Rumore a banda stretta: alla stessa larghezza in Hz di 2,3 Hz con Q 20, 10, 5 (paragrafo 22b) e ai Q del protocollo.
6. La faccia sud in questo giro non si misura. Si dichiara, non si tace.

**Bersaglio finto.** Corpo che si muove: la faccia ovest nominale allungata di 24 righe a nord (206.034 pixel).
Grezzo finto = `proietta` dell'immagine a piena apertura (`faccia_ovL_r0p00`) su quei pixel. Guadagno e correlazione
fra l'immagine rifatta dal grezzo finto e quella vera si misurano: sotto 0,95 di correlazione mi fermo e lo scrivo.
Il moto si mette sui blocchi come nel 22b (errore rispetto all'impulso per impulso sotto il 3%, paragrafo 14).
Ampiezze 2.000…0,03 µm, 20 fasi o 20 realizzazioni, criteri P>pG e M>kG delle finestre gemelle, soglia = la più
piccola ritrovata almeno 19 volte su 20.

**Premesse mie, non misurate.**
- Nei pixel della faccia cade anche il terreno fino a 27,3 m a ovest della base (paragrafo 10). Il finto muove tutto
  quello che sta nel pixel. La faccia sta a +10,0 dB sul terreno: se il terreno sta fermo si muove circa il 90% della
  potenza, e la soglia vera è più alta di circa un decimo. Nella striscia S (quota 0-10 m, immagine a -3…-6 dB) di più.
- La soglia fuori banda vale in banda solo se il fondo in banda è quello fuori banda. Sulla roccia valeva entro un
  gradino alla stessa larghezza in Hz (22b). Sulla piramide resta una premessa e va scritta nel sigillo.
- Vicino alla cima la linea della faccia sud sta a poche centinaia di righe dalle strisce: un suo moto vero darebbe
  copie nelle bande di controllo. Qui non si corregge.

*Come si conta* (scritto prima dello script e prima di misurare, 10/11/2026).
- Due passi. `prepara`: grezzo finto del corpo (`proietta` dell'immagine a piena apertura diviso k del terreno) e sua
  immagine a piena apertura rifatta sul corpo. Nessuna serie nel tempo lento. `misura`: serie vera e serie finta dei
  48.204 pixel delle strisce, in memoria, mai su disco; esce solo il registro.
- La serie finta si divide per il guadagno misurato sul corpo intero in `prepara`, non per l'1,1824 del terreno.
- Il criterio 0,95 vale sul corpo intero e su ogni regione. Sotto 0,95 sul corpo mi fermo. Una regione sotto 0,95 si
  riporta ma non entra nel verdetto.
- Sigma in micron = 2 x sigma x 2.485,08: l'ampiezza della sinusoide che dà una riga alta 1 sigma con risposta 1, come
  sulla roccia. La risposta (riga divisa per J1) si misura sui due lati a 1.000 µm; il verdetto è sul lato libero
  dichiarato (+ per N, - per S). Se il lato libero misurato è l'altro, lo scrivo e non cambio il verdetto da solo.
- Regioni del verdetto: N1, N2, N3, N4, S1. «N tutte» è un'aggiunta mia e si riporta a parte. S2-S4: solo sinusoide.
- Soglia come nel 22b. «100 µm ritrovati» vuol dire: sinusoide da 100 µm ritrovata almeno 19 volte su 20, con P>pG o
  con M>kG, nella finestra gemella centrale, ad almeno una delle tre frequenze, su almeno una regione del verdetto.
  Altrimenti la faccia ovest con questo stimatore è «non valutabile», come dice il protocollo.
- Una via che resta e che dichiaro. La serie finta di un pixel contiene, fra 1,6 e 3,0 Hz, i vicini a 62-116 righe
  dell'immagine a piena apertura. Il bersaglio a 3,3 Hz ne sposta una frazione beta/2 fra 4,9 e 6,3 Hz, dentro il
  controllo. Non ne esce un valore a quegli scarti: entra diluita in sigma (a 400 µm è l'8% del fondo, in quadratura
  lo 0,3%). Un moto vero in banda si vedrebbe per questa via solo sopra circa 250 µm. Non la tolgo, per tenere il
  bersaglio uguale a quello della roccia.
- Sulla storia accecata stampo anche l'altezza a 4, 6 e 8 Hz (ritmo del radar), che sta fuori banda.

### 23, risultati (`derivati/log/cheope_2zd_prepara.log`, `cheope_2zd.log`; impronta del protocollo `c3521b3417abf573`, maschere `d7078eaf7decca3e`)

Solo faccia ovest, solo fuori banda (3,3 / 4,7 / 7,3 Hz), storie accecate. Niente è stato valutato fra 1,5 e 3,1 Hz.
La serie vera delle strisce è rimasta in memoria e non è su disco. La prima misura (09:51:36Z) si è interrotta col
riavvio di WSL dopo 6 regioni su 9 (`cheope_2zd_interrotto.log`, tenuto); la seconda (11:17:06Z, 762 s di tabelle) è
completa e nelle sezioni 1 e 2 è identica riga per riga alla prima.

**Bersaglio finto (`prepara`, 09:46:40Z).** Corpo 206.034 pixel, celle 555-1117, proietta 219 s. Immagine a piena
apertura del grezzo finto contro quella vera: corpo guadagno 1,1933, correlazione 0,99893, residuo 4,64%. Regioni:
correlazione fra 0,99824 (S1) e 0,99917 (N1), guadagno fra 1,1791 (S2) e 1,1958 (N4). Criterio 0,95 rispettato
ovunque. Somma dei blocchi contro l'immagine a piena apertura: scarto 1,04e-02.

**Fondo senza bersaglio** (2 x sigma x 2.485,08 um, lato libero dichiarato / altro lato):
N1 39,6 / 133,1 · N2 19,2 / 77,7 · N3 17,9 / 96,0 · N4 22,0 / 83,4 · N tutte 10,8 / 47,0 · S1 23,4 / 54,8 ·
S2 33,1 / 93,5 · S3 30,1 / 133,2 · S4 72,1 / 263,9 um. Sulla roccia del pianoro (22b) erano 51-69 um.
Il lato non libero è 2,3-5,4 volte più rumoroso: non me l'aspettavo e non l'avevo previsto.
Falsi allarmi senza bersaglio sulle regioni del verdetto: P sopra pG 3 su 80, M sopra kG 2 su 80.
Pavimento gaussiano: 3.3c kG 2,873, pG 2,237. Finestre che scorrono: k99 2,850, p99 2,164.

**Risposta (riga / J1) a 1.000 um.** Lato libero dichiarato: N1 1,015-1,028 · N2 0,976-0,985 · N3 0,948-0,951 ·
N4 0,969-0,970 · N tutte 0,969-0,972 · S1 0,968-0,971 · S2 0,982-0,984 · S3 1,044-1,050 · S4 0,929-0,948.
Altro lato: N2-N4 e N tutte 0,05-0,38; S1 0,25-0,38; N1 0,42-0,43 a 3,3 e 4,7 Hz ma 1,004 a 7,3 Hz;
S2 0,81, S3 0,73-0,77, S4 0,37-0,91. Il lato libero misurato coincide con quello dichiarato in tutte le regioni
del verdetto; su N1 a 7,3 Hz e su S2-S4 i due lati rispondono quasi uguale (strisce di poche righe utili).

**Soglia 19 su 20, sinusoide, gemella centrale, lato libero (P>pG / M>kG, um):**

| regione | 3,3 Hz | 4,7 Hz | 7,3 Hz |
|---|---|---|---|
| N1 | 250 / 200 | 250 / 200 | 200 / 200 |
| N2 | 100 / 100 | 150 / 100 | 150 / 100 |
| N3 | 100 / 100 | 150 / 100 | 100 / 100 |
| N4 | 150 / 150 | 100 / 100 | 200 / 150 |
| N tutte | 100 / 100 | 100 / 100 | 100 / 100 |
| S1 | 150 / 100 | 150 / 100 | 150 / 150 |
| S2 | 200 / 200 | 200 / 150 | 200 / 150 |
| S3 | 150 / 100 | 150 / 100 | 200 / 150 |
| S4 | 400 / 300 | 250 / 400 | 500 / 400 |

La scala delle ampiezze salta da 100 a 30 um. A 30 um nessuna regione arriva a 19 su 20 (N tutte, sinusoide:
5 e 11 su 20 a 3,3 Hz, 0 e 8 a 4,7 Hz, 9 e 13 a 7,3 Hz). «100» vuol dire quindi «fra 30 e 100»: il punto esatto
non è misurato, ed è una mancanza della mia scala.

**Rumore a banda stretta** (P>pG, um): N2-N4 100-250, con le eccezioni del Q 5 del protocollo a 7,3 Hz (N2 700,
N4 400); N tutte 100-150 (Q 5 a 7,3 Hz: 200); S1 150-400 (Q 5 a 7,3 Hz: 700); N1 200-500 (Q 5 a 7,3 Hz: non ritrovato).

**Verdetto del paragrafo 23.** La sinusoide da 100 um è ritrovata almeno 19 volte su 20 su N2, N3, N4 e S1
(e su N tutte, che è un'aggiunta mia). N1 no (200-250 um). La faccia ovest è quindi «valutabile» fuori banda, con
soglia fra 30 e 100 um sulle strisce migliori. Resta due ordini di grandezza sopra 1 um.

**Previsioni contro misure.** Giuste: correlazione del finto sopra 0,99 (0,9989), guadagno 1,15-1,22 (1,1933),
sigma N2-N4 19-30 (17,9-22,0, N3 appena sotto), S1 15-40 (23,4), N tutte 11-20 (10,8, appena sotto), soglia
sinusoide N2-N4 100-200, soglia sopra 1 um di due ordini. Sbagliate: N1 45-80 (misurato 39,6); falsi allarmi 1-3%
(P 3,75%, M 2,5%, su soli 80 casi); banda stretta 150-400 (misurato da 100, e fino a 700 col Q 5 a 7,3 Hz).
Non prevista: l'asimmetria di rumore fra i due lati.

**Cose da dichiarare nel secondo sigillo.** (1) Sul lato non libero, senza bersaglio, alcune gemelle superano pG
(N1 lato −, 4.7c P 3,117 e 4.7s P 3,874; S4 lato +, 3.3c P 7,428): le «soglie 0,03» della colonna «altro lato» sono
questo, non ritrovamenti. Il verdetto usa solo il lato libero. (2) La soglia vale fuori banda; che in banda il fondo
sia lo stesso resta una premessa. (3) La scala fra 30 e 100 um va infittita prima di dare un numero.

Cheope fra 1,7 e 2,9 Hz non è stata toccata.

### 23, aggiunta: scala infittita fra 30 e 100 um (scritta prima di calcolare)

Il giro `fine` di `passo2zd_cheope.py` ripete la sola sinusoide sulle stesse strisce, con le stesse 20 fasi e la scala
150, 100, 90, 80, 70, 60, 50, 40, 30 um. Serve solo a dire dove cade la soglia fra 30 e 100 um. Non cambia regioni,
lato, finestre né criteri. Storie accecate, niente fra 1,5 e 3,1 Hz. Previsione in `log/cheope_2zd_fine_previsione.txt`.

### 23, scala infittita: risultati (`log/cheope_2zd_fine.log`, 11:45:04Z, 73 s di tabelle)

A 150 e 100 um i conteggi sono identici a quelli del giro completo. Soglia 19 su 20 della sinusoide, gemella
centrale, lato libero, a 3,3 / 4,7 / 7,3 Hz (P>pG | M>kG, um):
N tutte 80|60, 70|50, 70|60 · N2 80|80, 150|80, 150|90 · N3 100|70, 150|80, 50|60 · N4 150|150, 100|80, nessuna|150 ·
S1 150|90, 150|90, 150|150 · N1 nessuna soglia fino a 150.
Previsioni: N tutte 50-60 (giusta con M, 70-80 con P), N2 80-100 (giusta con M), N3 70-90 (misurato 50-80, meglio),
N4 90-100 (80 a 4,7 Hz, 150 altrove), S1 90-100 (90 con M), N1 sopra 150 (giusta).
La «soglia 30» di S4 è il falso allarme di fondo già dichiarato, non un ritrovamento.
