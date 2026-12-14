# Geometria operativa, senza quote inventate

5 settembre 2026. Ambito: bersagli noti di Cheope e raccordo al radar.
Nessuna camera e stata localizzata da questi calcoli: sono riferimenti
indipendenti, da fissare prima della ricerca nelle osservazioni.

## Risultato

`targets.json` contiene i riferimenti corretti del Re e della Sotterranea,
i riferimenti della Regina senza occultarne la discrepanza, e un segmento
geometrico della Grande Galleria senza trasformarlo in un volume esatto.
La quota ellissoidale H0 del pavimento resta `null`.

Il modulo `coordinates.py` converte Petrie -> ENU -> ECEF WGS84; H0 e
l'azimut di raccordo devono essere indicati esplicitamente. Non esiste
un valore predefinito di 60 m. Le coordinate ottenute sono condizionali
al riferimento scelto, non un rilievo geodetico aggiuntivo.

## Regina: cosa risolve la scansione

Ho ispezionato direttamente le scansioni originali alle pp. 66, 67, 68 e
95. Il riepilogo stampa davvero E=308 pollici per il riferimento N.E.
ed E=72 per il riferimento del tetto ovest. La misura media al pavimento
e 227.50 pollici; quindi `(308-72-227.50)*0.0254 = 0.21590 m`.
[Petrie, p.95](https://archive.org/download/cu31924012038927/page/n133.jpg),
[p.67](https://archive.org/download/cu31924012038927/page/n105.jpg).

La causa non e stata stabilita. Non basta dire che i punti sono a quote
diverse: la tabella p.67 documenta un restringimento da 227.47 pollici al
pavimento a 225.51 a quota 240 pollici, pari a 0.049784 m nell'intera
larghezza. Il solo punto ovest si sposta verso l'interno di 0.91 pollici,
cioe 0.023114 m, mentre il riferimento riepilogativo ovest cade 0.21590 m
piu a ovest del bordo inferito da N.E. e lunghezza al pavimento.
Non e quindi una riconciliazione documentata. Non correggo 72 in 82 o
308 in 298 senza un'altra prova.

Il modello nominale ancorato N.E. usa dimensioni documentate e restituisce
centro in pianta `(E=4.93395,N=-0.023495)` m. E' una semplificazione:
la quota inferiore e una risega di riferimento su un fondo irregolare,
non il centro del vuoto o un pavimento piano certificato. L'incongruenza
di 0.21590 m e una discrepanza di modello, non un errore gaussiano o un
intervallo al 95%. [Petrie, pp.66-68](https://pdfs.petrieproject.com/cu31924012038927.pdf).

Non va scelta fra sagome alternative quella che intercetta il massimo SAR.
Se la risoluzione richiede un contorno piu preciso, occorre un rilievo
moderno o una riconciliazione topografica indipendente.

## Quota assoluta: ricerca mirata

Tre riscontri primari sono stati acquisiti, ma non chiudono il raccordo:

- Kawae, GOP3 p.167, riporta GP1 WGS84 HAE 73.286 m, quota 59.396 m e
  separazione di geoide 13.89 m. Nello stesso paragrafo precisa pero che
  le coordinate assolute Birmingham2003 non sono state confermate e
  sembrano derivare da posizionamento autonomo. La successiva precisione
  relativa PPK non elimina un errore assoluto del caposaldo. GP1 e sul
  Gebel el-Qibli, non sul pavimento di Cheope.
  [GOP3, PDF p.168 / stampata p.167](https://aeraweb.org/wp-content/uploads/2022/08/AERA_GOP3.pdf).
- Tavares, GOP5 p.205, identifica il benchmark Survey of Egypt **472 P**
  sulla faccia nord di Cheope, quota **61.72 m sopra il mare**. Non ho
  acquisito in questa ricerca HAE, coordinate e dislivello del benchmark
  rispetto allo zero di Petrie. Il capitolo rimanda a Goodman2007 p.98;
  il testo completo di quel capitolo non era accessibile negli endpoint
  provati, quindi non dichiaro che contenga o non contenga il raccordo.
  [GOP5, PDF p.208 / stampata p.205](https://aeraweb.org/wp-content/uploads/2022/08/AERA_GOP5.pdf),
  [scheda del capitolo Goodman](https://www.jstor.org/stable/j.ctvkc67f5.9).
- Il rilievo esterno sud del 2024 mostra la roccia a circa 60 m sopra
  il mare, in una carta pseudocolore. E' una conferma della scala
  topografica, non una quota ellissoidale del pavimento di Petrie.
  [Sindbaek e Lehner, AERAgram25, p.9](https://aeraweb.org/wp-content/uploads/2026/05/AERAgram25_1-2.pdf).

Non sommo `60 + 13.89` come se fosse una misura di H0. Occorrono lo stesso
datum verticale, il raccordo fra capisaldi e il punto fisico corretto.
I vecchi 60 m usati direttamente come HAE restano privi di giustificazione.
La geolocalizzazione orizzontale parte dal riferimento E1/Dash2018 gia
ricalcolato nel rapporto precedente; epoca e covarianza restano ignote.

## Raccordo esterno legittimo

La soluzione migliore e ottenere HAE e coordinate del benchmark 472 P
o di un caposaldo vicino, piu livellazione al pavimento storico e punti
esterni del rilievo di Cheope. Nessun bersaglio interno serve a questa misura.

Un'alternativa sui dati disponibili, ancora da eseguire, e una registrazione
geometrica della sola superficie esterna:

1. Definire prima punti e linee esterni riconoscibili: angoli della base,
   discontinuita del guscio a quote relative note, bordi sommitali e
   capisaldi visibili. Distinguere basamento, roccia scoperta e pavimento
   storico. Non usare le camere, il Big Void o i 648 m.
2. Proiettare queste geometrie con RPC/range-Doppler di ciascuna acquisizione.
   Stimare soltanto H0, eventuale traslazione orizzontale globale e azimut
   entro vincoli indipendenti. Non deformazioni locali libere per ogni punto.
3. Usare piu geometrie di vista e punti esterni a quote diverse; verificare
   numericamente il rango del Jacobiano. In una singola vista, quota e
   spostamento orizzontale possono compensarsi. Un massimo di brillantezza
   non e automaticamente un punto topografico identificato.
4. Escludere ombra, layover ambiguo e multipath. Fissare i punti esterni
   usati e quelli di controllo prima del fit. Riportare residui sugli esclusi,
   PSF, accuratezza RPC e incertezza della superficie; se H0 rimane degenere,
   non pubblicare una sola quota precisa.
5. Congelare il raccordo prima dei test interni. Un accordo esterno con il
   SAR verifica geometria e focalizzazione, non visibilita di una camera.

Questa procedura non e gia stata eseguita nel presente sottolavoro. Il
modulo permette di propagare scenari H0 prefissati, mantenendoli scenari.
Nel modello a piano tangente, cambiare H0 di dH trasla tutti i punti ECEF
di `dH * U`; la derivata e esatta e non dipende da quale camera si osservi.
Sul radar la sensibilita finale deve essere calcolata con il proiettore
reale, non convertita arbitrariamente in pixel o profondita.

## Riproduzione

Dal dossier:

```sh
~/sar/venv/bin/python 03_codice/cheope_calibrazione/geometria_v2/catalog.py
~/sar/venv/bin/python -m unittest discover -s 03_codice/cheope_calibrazione/geometria_v2 -p 'test_*.py' -v
```

`coordinates.py`, `catalog.py` e i test usano soltanto la libreria standard.
Il lettore PDF pypdf6.8.0 e stato installato nella sottocartella `_pdf_tools`
solo per verificare le fonti, senza cambiare il virtualenv scientifico.
Le scansioni e i due PDF sono conservati in `fonti/`; gli SHA-256 sono nel
manifesto JSON generato. Nessun vecchio risultato e stato sovrascritto.

Verifica eseguita: 18 test superati (trascrizioni, conversioni analitiche,
andata/ritorno, azimut, derivate H0 e rifiuto dei parametri mancanti).
Controllate anche 9 impronte SHA-256 fra codice e fonti: tutte concordano.
Questi controlli verificano il software e la provenienza, non il raccordo
geodetico ancora mancante o la sensibilita del satellite alle camere.
