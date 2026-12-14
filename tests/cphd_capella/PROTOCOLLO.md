# Protocollo: la piramide si muove rispetto al terreno a 2,0-2,6 Hz? Grezzo Capella, 4/10/2024

Scritto il 9/11/2026, dopo aver letto intestazione e tempi degli impulsi (`PASSO1_INTESTAZIONE.md`) e prima di leggere
un solo campione del segnale. Senza Codex (Pietro, 9/11/2026). Sigillo in `SIGILLO.json`.

## Cosa cambia rispetto al 12/10

La prova del 12/10 (`17_vibrazione_20261012`) lavorava sull'immagine già formata, tagliata in fotogrammi da 0,3 s, e
misurava lo spostamento di 33 punti brillanti. Esito: non valutabile, soglia sopra i 10 mm. Qui si usa il dato grezzo
a piena apertura: di ogni punto si ricostruisce la storia di fase su tutti i 32,87 s, impulso per impulso, coi tempi
veri. Niente fotogrammi, quindi niente perdita di risoluzione.

## Cosa si cerca, e da dove viene

ElGabry et al. 2026 (Sci. Rep. 16, 14032), riletto nel PDF: sulle pietre esterne 3 punti su 4 hanno il picco H/V a
2,0 Hz con amplificazione 1,4 (Mp. 8, 9, 10); il quarto, davanti al passaggio di al-Ma'mun, a 0,8 Hz. Dentro: Regina
2,1-2,3 Hz, Re 2,3-2,6 Hz, camere di scarico 2,4 Hz. Amplificazione 1 a terra, fino a 4 in alto. Terreno davanti 0,6 Hz.

Premesse mie, non di ElGabry:
1. che al picco del rapporto H/V corrisponda un moto più ampio in quella banda (il rapporto non dà ampiezze);
2. che la faccia si muova tutta insieme, in fase (modo fondamentale);
3. che il moto cresca con l'altezza come cresce l'amplificazione.

Il moto atteso è rumore di fondo filtrato da una risonanza: una gobba larga, non una riga. ElGabry liscia a 0,25 Hz e
non può dire quanto è stretta. Il radar misura solo la componente lungo la linea di vista (incidenza 38,58°).

## Regioni (dalla geometria, non dai risultati)

- **Piramide**: le facce di Cheope illuminate, divise in 4 fasce di altezza uguali, dalla geometria già sigillata
  l'11/10 (`superficie_20261011/geometry_surface.py`).
- **Terreno**: roccia del pianoro, lontano da monumenti e strade, nelle stesse distanze dal radar della piramide.
  Diviso in due metà (vicina e lontana) per il controllo terreno contro terreno.
- Chefren e Micerino: solo esplorativi, riportati a parte, mai usati per decidere.

## Misura

Per ogni punto: correzione del moto del satellite sul punto, compressione in distanza, storia complessa su tutti gli
impulsi validi con `AmpSF` applicato e gli 8 impulsi vuoti mascherati. Da molte storie della stessa regione si stima la
fase comune nel tempo, come fa un autofocus. La grandezza che conta è la **differenza** fra la fase comune della
piramide e quella del terreno: toglie il satellite, l'atmosfera e il ritmo del radar. Poi lo spettro della differenza,
calcolato sui tempi veri.

Lo stimatore si mette a punto al passo 2 solo su bersagli finti e fuori dalla banda di ricerca, poi si congela con un
secondo sigillo. Fino a quel sigillo sulla piramide vera non si calcola niente fra 1,7 e 2,9 Hz.

## Bande

- Primaria: 2,0-2,6 Hz. Esplorativa: 1,7-2,9 Hz, riportata a parte.
- **Escluse dalla statistica** e riportate a parte: le frequenze entro 0,06 Hz da 2,000, 4,000, 6,000 e 8,000 Hz (ritmo
  del radar, un cambio di cadenza ogni 0,5 s).
- Controllo: 3,1-3,9 Hz, 4,1-5,9 Hz e 6,1-7,9 Hz, dove non ci si aspetta niente.

## Passo 2: bersagli finti nel dato vero

- Moto lungo la linea di vista di 100, 30, 10, 3, 1, 0,3, 0,1 e 0,03 µm.
- Forma: sinusoide, e rumore a banda stretta con Q di 5, 10 e 20.
- Sul terreno: a 2,0, 2,3 e 2,6 Hz. Sulla piramide: solo fuori banda, a 3,3, 4,7 e 7,3 Hz, per non scoprire il dato vero.
- Sia come punto singolo aggiunto al grezzo, sia come moto comune di una regione intera.
- Si riporta, per ogni ampiezza, la frazione ritrovata. **Soglia** = l'ampiezza più piccola ritrovata almeno 19 volte
  su 20. Se nemmeno 100 µm vengono ritrovati, la prova è «non valutabile» e ci si ferma.

## Passo 3: come si legge il risultato

**Rilevato** solo se valgono tutte:
1. l'eccesso piramide meno terreno nella banda primaria supera il 99° percentile dello stesso valore nelle bande di
   controllo e nel confronto terreno contro terreno;
2. cresce con la fascia di altezza (la più alta sopra la più bassa, oltre l'errore);
3. non sta solo sulle frequenze escluse;
4. ricompare nelle due metà temporali della ripresa.

Altrimenti **limite superiore**: «la faccia, a 2,0-2,6 Hz, si muove meno di X lungo la linea di vista», con X la soglia
del passo 2. Se X sta sopra 1 µm (la precisione che dichiarano loro) il limite non dice niente sul loro metodo, e si
scrive così.

## Passo 4

Stessa catena, congelata, sul grezzo del 16/9/2024. Un «rilevato» conta solo se ricompare lì.

## Previsione scritta prima (stima mia, da misurare al passo 2)

Con N punti di rapporto segnale/fondo S, la soglia a 4 sigma vale circa (λ/2π)·4/√(2·ΣS), con λ/2π = 4,97 mm. Con 33
punti (quanti ne trovava il 12/10) se stessero tutti a 20 dB fa 0,24 mm; con 100 punti a 20 dB 0,14 mm; nel caso ideale di 2,8 milioni di celle tutte utili
0,008 mm. Mi aspetto quindi una soglia fra 0,01 e 0,2 mm: da 50 a 1.000 volte meglio del 12/10, ancora sopra 1 µm.

## Cosa non dice

Non cerca camere e non misura profondità. A 2,3 Hz la lunghezza d'onda nella pietra è di centinaia di metri (conto mio, velocità delle onde di taglio diviso
frequenza): il modo
fondamentale non disegna stanze di 5-10 m. Dice solo se in questo dato il primo anello del loro metodo, la vibrazione
della struttura vista dal radar, è misurabile oppure no, e con quale soglia.
