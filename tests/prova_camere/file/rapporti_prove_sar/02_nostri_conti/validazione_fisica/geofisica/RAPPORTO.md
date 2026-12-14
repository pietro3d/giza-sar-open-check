# Dimostratore geofisico attivo: cosa serve per localizzare

Questo e un esperimento sintetico, non un'elaborazione delle piramidi. Mostra
che cosa cambia quando sorgente, orologio, ricevitori, velocita e mezzo di fondo
sono noti. Non convalida la catena SAR di Biondi e Malanga.

## Esperimento fissato prima della ricerca del massimo

- Equazione scalare 2D: `p_tt + 2 sigma p_t = c^2 (p_xx + p_zz) + q`.
- Mezzo omogeneo `c=3000 m/s`, impulso Ricker di 60 o 12 Hz,
  sorgente in (0,0), 41 ricevitori da -320 a +320 m a quota 0.
- Cavita circolari di raggio 24 m con pressione nulla, centri (48,180) e (48,648) m.
  La cavita e una condizione al contorno del solver, non un disegno inserito nelle tracce.
- FDTD del secondo ordine, passo 4 m, Courant 0.45,
  assorbimento numerico ai bordi. La quota zero e un piano di osservazione interno
  al mezzo scalare: non e una superficie libera elastica.
- Rumore gaussiano indipendente sia nel record bersaglio sia nel riferimento
  pieno; deviazione standard per record pari a 0.002
  dell'RMS diretto lontano dalla sorgente. Il controllo senza cavita contiene rumore.
- Si sottrae il record di un mezzo identico senza cavita. Questa informazione
  privilegiata e disponibile nella simulazione, NON per Giza.
- L'inversore riceve solo tracce, geometria, c e istante sorgente. Somma coerentemente
  le tracce analitiche a `t=t0+(d_sorgente+d_ricevitore)/c`, poi cerca il massimo
  sull'intera griglia. Le coordinate vere entrano soltanto nella valutazione e
  nelle sovrapposizioni tratteggiate, dopo avere salvato mappe e massimi.
- Nessuna calibrazione usa la posizione delle cavita. La profondita 648 m e
  uno stress test ideale: non una prova di fattibilita nel sito reale.

## Risultati

| Caso | Massimo x,z (m) | Distanza dal bordo vero (m) | FWHM x/z (m) | SNR scattering imposto (dB) |
|---|---:|---:|---:|---:|
| cavita_180m_60hz | (44, 160) | 3.6 | 24 / 24 | 38.0 |
| cavita_648m_60hz | (44, 640) | 15.1 | 64 / 32 | 28.0 |
| cavita_648m_12hz | (44, 624) | 0.3 | 316 / 92 | 29.8 |

Il segnale riflesso localizza soprattutto la faccia illuminata della cavita,
non necessariamente il suo centro. Il diametro reale non si puo leggere dal
contorno colorato: esso include risposta impulsiva e apertura dell'array.
I colori della migrazione misurano ampiezza coerente, non percentuale di vuoto.

Il picco del controllo pieno a 60 Hz e 5.95372e-13
in unita arbitrarie. Il rapporto segnale/picco del controllo per la cavita a
648 m e 431.01.
Questo rapporto e descrittivo; un solo controllo non stima una probabilita
di falso allarme e non costituisce una soglia validata statisticamente.

Con velocita assunta errata del 20%, il massimo passa a
(-12,512) m.
Con partenza assunta in ritardo di 40 ms passa a
(44,576) m.
Non e una dimostrazione generale di non identificabilita del passivo: e una
sensibilita del medesimo inversore alla perdita di due informazioni cruciali.
Un singolo tempo verticale soddisfa `t=t0+2z/c`: lasciando ignoto t0 esistono
infinite coppie (t0,z) compatibili con quel tempo. Un array e ipotesi sulle
sorgenti possono aggiungere informazione; qui non sono stati simulati metodi
passivi a correlazione ambientale.

## Controlli numerici e formule ricalcolate

La differenza di arrivo diretto fra ricevitori a 80 e 240 m vale teoricamente
`160/3000=0.053333333 s`; il solver restituisce
0.054000000 s per correlazione delle forme d'onda.
Errore 0.000667 s.

Il caso a 180 m e ripetuto dimezzando il passo da 4 a 2 m e il passo temporale.
Picco coarse: (44,160) m;
picco fine: (44,156) m.
Distanza fra i massimi 4.00 m.
Correlazione delle mappe normalizzate 0.978264.
E un controllo di stabilita a due griglie, non una dimostrazione completa
dell'ordine di convergenza. La frontiera circolare e approssimata a gradini.

Controllo aggiuntivo sul caso a 648 m: dimezzando il passo il massimo passa da
(44,640)
a (48,628) m;
correlazione delle mappe 0.827216.
La localizzazione coarse va quindi interpretata con il suo errore numerico,
non come una precisione metrica assoluta.
Allargando il dominio di 240 m su ciascun bordo, a passo 4 m, la distanza
fra i massimi e 0.00 m e la
correlazione delle mappe e 0.999451.
Questo controllo limita il sospetto che il massimo profondo provenga dai bordi
numerici; non elimina le limitazioni fisiche del mezzo scalare.

Con c=3000 m/s: lambda(60 Hz)=50 m; lambda(12 Hz)=250 m;
lambda(4.32 Hz)=694.44 m;
lambda(432 Hz)=6.94 m.
L'andata e ritorno verticale a 648 m richiede `2*648/3000=0.432 s`,
oltre al ritardo dell'impulso e alle distanze oblique.
La lunghezza d'onda non e da sola una formula universale di risoluzione:
contano banda, geometria, SNR e modello inverso.

## Cosa dimostra e cosa manca

L'informazione di profondita in questo esperimento proviene dai tempi di
propagazione di un segnale attivo noto. Il risultato e una prova controllata
del modello acustico e dell'inversore cinematico scelti. Non misura la potenza
acustica ottenibile da un radar, non simula fononi ottici, non include onde S,
attenuazione intrinseca, anisotropia, fratture, topografia o conversione fra
pressione e spostamento osservato dal SAR. Le ampiezze della sorgente sono
arbitrarie e non hanno una calibrazione energetica.

Per trasferire questo principio a dati reali occorrono osservazioni temporali
calibrate del moto, un modello geofisico verificato, una strategia realistica
per il segnale diretto/fondo, una stima del rumore e prove indipendenti.
Non basta assegnare una scala di metri a un asse della FFT.

## Fonti tecniche primarie

- Devito, equazione acustica, differenze finite e assorbimento:
  https://www.devitoproject.org/examples/seismic/tutorials/01_modelling.html
- Stanford Exploration Project, migrazione cinematica con somma dei tempi
  sorgente-punto e punto-ricevitore:
  https://sepwww.stanford.edu/data/media/public/docs/sep80/francois1.pdf

## Riproduzione

`~/sar/venv/bin/python run_experiment.py`

`--reuse` riutilizza le sole tracce FDTD se l'hash della configurazione coincide;
rumore, migrazione, massimi e figure sono ricalcolati con seme fisso.
