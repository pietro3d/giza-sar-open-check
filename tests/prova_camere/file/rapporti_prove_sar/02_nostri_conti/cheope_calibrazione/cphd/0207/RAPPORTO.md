# Front-end geometrico CPHD Cheope: 0207

La correlazione della log-ampiezza contro la SICD della stessa acquisizione e 0.948202; Spearman 0.973456. Il confronto usa la stessa griglia, senza cercare traslazioni o deformazioni a posteriori.

Questa e una ricostruzione della risposta radar esterna della scena e un controllo
del primo anello strumentale. Nessun asse FFT e stato trasformato in profondita
e nessuna immagine interna e stata generata.

## Tempi e convenzioni

Il prodotto e CPHD FX, SGN=-1. Sono utilizzati
6920 vettori su 6966, soltanto
SIGNAL=1 e con tutti i PVP fondamentali finiti. Il primo indice valido e
46. L'intervallo dei tempi di riferimento e
0.006874924-1.268856588 s dopo CollectionStart,
durata 1.261981664 s e PRF media 5482.647013 Hz.
I tempi derivano da TxTime/RcvTime e distanze Tx/Rcv-SRP con la routine NGA
`sarkit.cphd.compute_t_ref_from_pvps`; non vengono creati con linspace.

Ogni riga usa le proprie frequenze `SC0 + indice*SCSS`, limitate a FX1-FX2.
Il modello di fase di ritardo differenziale impiegato e
`SGN*2*pi*f*(Rtx_point+Rrx_point-Rtx_SRP-Rrx_SRP)/c`.
Il filtro adattato usa la fase opposta, poi la backprojection somma le storie
secondo le posizioni reali Tx/Rcv. L'interpolazione range ha FFT sovracampionata
di 4: questo migliora la numerica, non aggiunge risoluzione fisica.

I controlli di consistenza NGA danno errore massimo aFDOP
5.55e-17, errore relativo aFRR1/(fc*aFRR2)-1
0, errore del LFMRate derivato
da 2/(c*aFRR2) 0.
Le convenzioni sono state controllate nelle implementazioni primarie locali
sarpy/sarkit. Il PDF NGA4638 risulta protetto da una verifica CAPTCHA e non e
stato ottenuto integralmente. I termini aFDOP/aFRR sono verificati, ma non e
implementata una correzione completa di ordine superiore del modello LFM.
L'accordo statico locale verifica l'adeguatezza pratica dell'approssimazione
qui impiegata; non dimostra correttezza di fase submillimetrica per ogni punto.

## Geometria e quota

Il confronto avviene sul piano PFA di riferimento della SICD passante per SCP,
con HAE 79.7587355 m. Questa e la quota ellissoidale del riferimento scena,
non una misura del pavimento, della superficie reale o delle camere. Non viene
usata la vecchia quota 60 m senza datum. Il punto sintetico e definito dal pixel
SICD [2986, 2904], selezionato con la regola prefissata
di massima ampiezza nella patch. Non e una camera e non gli viene attribuita
un'identita archeologica. La SICD risolve una proiezione radar, non un rilievo
tridimensionale completo della superficie piramidale.

## Controllo del moto

Un solo scatterer viene aggiunto ai ritorni FX nella posizione ECEF dichiarata.
La scena reale non viene moltiplicata per una sinusoide. Il filtro e lineare:
la somma dei due contributi filtrati equivale esattamente al filtro dei ritorni
reali piu il ritorno sintetico. La perturbazione entra nelle distanze di andata
e ritorno del punto prima della generazione della sua fase complessa.

Il moto di prova e 1 mm LOS a 5 Hz. Il recupero cerca autonomamente la frequenza
nella banda 0.5-20 Hz; la frequenza immessa viene usata solo dopo, per misurare
l'errore. Lo SBR e artificiale: potenza del ritorno del riflettore sintetico
rispetto alla storia complessa reale selezionata in range, prima della media
temporale. Non e lo SNR termico del satellite, ne una RCS calibrata.

| Caso | Frequenza del fit (Hz) | Ampiezza del fit (mm) | RMSE relativo al moto imposto filtrato |
| --- | ---: | ---: | ---: |
| real_only | 0.50 | 3.51115 | non applicabile |
| synthetic_fixed_only | 6.38 | 1.26647e-20 | non applicabile |
| synthetic_moving_only | 5.00 | 0.965669 | 0.0001 |
| sbr_-10_fixed | 0.50 | 5.08791 | non applicabile |
| sbr_-10_moving | 0.50 | 5.03497 | 5.7172 |
| sbr_0_fixed | 0.72 | 2.09731 | non applicabile |
| sbr_0_moving | 0.72 | 2.07371 | 2.4189 |
| sbr_10_fixed | 0.52 | 0.706044 | non applicabile |
| sbr_10_moving | 4.98 | 1.00948 | 0.7246 |
| sbr_20_fixed | 0.50 | 0.229204 | non applicabile |
| sbr_20_moving | 5.00 | 0.983072 | 0.2233 |
| sbr_40_fixed | 0.50 | 0.0227179 | non applicabile |
| sbr_40_moving | 5.00 | 0.967559 | 0.0220 |

Il caso solo sintetico testa l'autoconsistenza di tempi, segno e unita nel
modello geometrico dichiarato. Iniezione e filtro condividono il modello:
non e una validazione indipendente di tutte le correzioni LFM del prodotto.
Il riferimento dell'errore e la media Hann del moto imposto; la fase della
media dei fasori non coincide esattamente con la media delle fasi. Per questa
iniezione da 1 mm a 5 Hz lo scarto solo sintetico e inferiore allo 0.01%.
I casi
additivi testano separatamente la recuperabilita dentro il fondo reale, ai soli
rapporti artificiali dichiarati. Il controllo fermo sul medesimo fondo rende
visibile una fase variabile dovuta anche a interferenza, non automaticamente
a movimento del riflettore. Un fit sinusoidale sulla scena reale e soltanto
una descrizione numerica: non identifica una vibrazione, meno ancora una camera.

Le finestre contengono 256 impulsi pesati Hann e durano
0.046510 s nella zona centrale. La scala
trasversale del primo zero rettangolare da geometria e
27.767 m, contro
1.023 m usando tutta
l'apertura. Hann allarga ulteriormente il lobo. Queste sono scale teoriche,
non risoluzioni misurate su una coppia di riflettori. Range-gating per impulso
non risolve l'azimut: fonde i ritorni della stessa cella di distanza. La sola
distanza orizzontale fra due strutture non determina la loro separabilita
radar: contano anche la proiezione in range e il layover. Non abbiamo
verificato le proiezioni effettive e la separabilita bidimensionale delle
impronte associate a Re/Regina. Questa serie non e quindi attribuibile
automaticamente a una camera, ne costituisce una misura di quota interna.

Il recupero del moto usa il filtro diretto sui campioni FX, senza interpolare
i profili compressi. Il percorso statico FFT con interpolazione lineare OS4
non e qualificato per misure submillimetriche di moto: un controllo separato
su uno scatterer fermo, nello stesso punto e con 257 PVP reali del 7 febbraio,
ha misurato
0.01128 rad RMS di fase residua, equivalenti a circa 28 micrometri. Non e moto
fisico. La buona somiglianza delle immagini statiche non elimina tale bias.


## Riproduzione e fonti

`python tests.py`; `python run_frontend.py --scene 0207`; `python run_frontend.py --scene 0208`.
Le fonti primarie di riferimento sono la documentazione NGA sarkit
(https://sarkit.readthedocs.io/en/stable/reference/cphd.html), i sorgenti NGA
sarpy di `cphd_consistency.py` e il riferimento standard
https://nsgreg.nga.mil/doc/view?i=4638 (accesso automatizzato non disponibile).
Metadati, frequenze, tempi effettivi, serie e hash sono conservati in questa cartella.
