# I calcoli, uno per uno

### 1. Controllo di geolocalizzazione (ribaltamento dell'apice)

Un punto alto h sopra la base arriva al radar più vicino di h·cos(θ). Con h = 138,7 m (altezza attuale di Cheope) e θ = 38,58°: 138,7·cos(38,58°) = 108,4 m di slant range. Con celle di 0,2498 m fanno 434 celle. Misurato con gli RPC del file: 432 celle. Torna.


### 2. Campionamento: quante istantanee indipendenti, quale frequenza massima

Banda Doppler processata B_D ≈ 0,8·V/δ_az = 0,8·7264/0.0450 = 129 kHz. Durata T = 32,869 s. Perché una sotto-apertura sia ancora un'immagine serve B_sub·T_sub ≥ 1, cioè (B_D/N)·(T/N) ≥ 1, da cui N_max = √(B_D·T) = √(129023·32,869) = 2059.

Frequenza massima osservabile (Nyquist sulla sotto-apertura): f_max = N/(2T). Con N = 24: 0,37 Hz. Con N = 2059: 31,3 Hz, e la risoluzione azimutale diventa δ_az·N = 92,7 m (la piramide, 230 m, e' larga 2,5 pixel).

Per Nyquist a 12.500 Hz servirebbe N = 2·12.500·T = 821.725 sotto-aperture, ciascuna con 37,0 km di risoluzione. Tetto assoluto anche senza immagine: PRF/2 = 5.097 Hz. 12.500 Hz sta 2,45 volte sopra.


### 3. Amplificazione R/V: perche' un micro-movimento si vede

Una velocita' radiale v_r sposta il centroide Doppler di 2v_r/λ e quindi la posizione azimutale di Δx = v_r·R/V. Per una vibrazione A·sin(2πft), v_r,max = 2πfA, spostamento picco-picco Δx_pp = 2·(2πfA)·(R/V). Qui R/V = 754,21 km / 7.263,6 m/s = 103,8 s. Con A = 1 mm e f = 0,2 Hz: Δx_pp = 2·(2π·0,2·0,001)·103,8 = 261 mm.


### 4. Attenuazione dell'onda elastica nella roccia

A(dB) = 20·log10(e)·π·f·L/(Q·v) = 8,6859·π·f·L/(Q·v), con L percorso andata+ritorno.

calcare massivo (v = 4000 m/s, Q = 100, L = 1.400 m): 10 Hz → 1,0 dB; 100 Hz → 9,6 dB; 1.000 Hz → 95,5 dB; 12.500 Hz → 1.193,8 dB.

granito integro, caso più favorevole (v = 6000 m/s, Q = 1000, L = 1.400 m): 10 Hz → 0,1 dB; 100 Hz → 0,6 dB; 1.000 Hz → 6,4 dB; 12.500 Hz → 79,6 dB.

Mezza lunghezza d'onda (limite di risoluzione): λ/2 = v/(2f). A 10 Hz e 4.000 m/s: 200 m. A 12.500 Hz: 0,16 m. Dove torna non risolve, dove risolverebbe non torna.

⚠️ **Nota del 4/9/2026: questo conto NON e' piu' usato come argomento.** Con granito integro e
Q = 1000, su un percorso di 1.296 m l'attenuazione e' 0,012 dB a 2 Hz e 0,118 dB a 20 Hz, cioe'
trascurabile. Nel caso piu' favorevole agli autori l'attenuazione non e' un ostacolo, e citarla
sarebbe un argomento debole. L'ostacolo e' il conflitto profondita'-risoluzione (conto 6).

### 5. Bilancio delle ampiezze

⚠️ **Corretto il 4/9/2026.** La versione precedente confrontava 23 nm con 0,41 mm ottenendo un
divario di 17.826 volte. Il confronto era sbagliato: 23 nm e' uno **spostamento**, 0,41 mm e' uno
**shift apparente** in azimut, e il metodo non risponde allo spostamento ma alla **velocita'**,
amplificata dal fattore R/V = 103,8 s (conto 3).

Rumore sismico ambientale, modello alto di Peterson (NHNM). Il modello e' documentato fino a 10 Hz:
nella banda 5-10 Hz la PSD di spostamento vale circa 5,1e-17 m²/Hz, da cui spostamento RMS
√(5,1e-17 · 5) = **16 nm** e velocita' RMS √(∫(2πf)²·PSD df) = **0,77 µm/s**.
Estendendo l'approssimazione a 15 Hz (come faceva la versione precedente): 23 nm e 1,48 µm/s.

Shift apparente atteso = velocita' × R/V = 0,77e-6 × 103,8 = **0,080 mm** (0,153 mm nella banda estesa).

Precisione della coregistrazione sub-pixel (formula standard): σ = √(3/(2N))·(1/π)·√((1-γ²)/(2γ²))
celle. Con γ = 0,95 e N = 100 look: σ = 0,0091 celle = **0,41 mm** in azimut. E' un limite ideale,
non la precisione del correlatore realmente usato.

**Margine sul limite ideale: 0,41 / 0,080 = 5,1 volte** (2,7 volte nella banda estesa a 15 Hz).
Non e' una soglia operativa: e' un limite superiore favorevole al segnale, prima dell'attenuazione
introdotta dalla finestratura delle sotto-aperture.

**Margine sulla dispersione MISURATA sui dati veri** (script 18): 60,6 mm con 64 sotto-aperture,
81,0 mm con 32, contro uno shift atteso di 0,08-0,15 mm, cioe' **400-750 volte**. E' questo il
numero che descrive la realizzazione concreta, ed e' quello da citare.

### 6. La formula della profondita', e il conflitto profondita'-risoluzione

Formula del paper: δz = (v/f)·R/(2A). Con v = 6000 m/s (granito, loro ipotesi), R = 650 km,
2A = 84 km. ⚠️ δz e' una **risoluzione**, non il passo della griglia ne' una calibrazione assoluta:
i 256 campioni del codice sono interpolazione di 31 valori e restano adimensionali in [-1, 1].

    f =     5 Hz  →  9,29 km        f =   580 Hz  →  80,0 m   (serve per una camera di 80 m)
    f =    10 Hz  →  4,64 km        f = 12500 Hz  →  3,71 m   (il dettaglio mostrato in conferenza)
    f =    15 Hz  →  3,10 km        f =    72 Hz  →  648 m

**Il conflitto.** Per essere sensibili a 648 m di profondita' servono onde lunghe centinaia di metri,
cioe' pochi hertz. A pochi hertz la loro stessa formula da' risoluzione chilometrica. La stessa banda
non puo' insieme raggiungere quella profondita' e risolvere oggetti di metri.

**E la frequenza dichiarata non e' campionabile.** 12.500 Hz contro un massimo osservabile di
1.000 Hz con la PRF di 2 kHz del sensore citato nel paper (12,5 volte oltre), 2.741 Hz con Umbra,
5.097 Hz con Capella.

**Infine v/f e' una lunghezza d'onda, non una profondita'.** Per ricavare una profondita' servono
tempi di volo da sorgenti note, curvatura di fase su un array, dispersione multimodale o fitting del
campo completo. Il modulo di una trasformata di un singolo campo di superficie non basta.

### 7. Il contrasto e il test del rimescolamento (dal modulo, come descrivono loro)

⚠️ **Rifatto il 4/9/2026.** La versione precedente usava il criterio "il vero deve battere il
mescolato di 3 volte". Quel criterio va ritirato: un rapporto picco/mediana non e' una soglia di
significativita', non compare nel paper degli autori, e con 10 estrazioni il p-value minimo
ottenibile e' 1/11. Il test corretto e' permutazionale, con centinaia di estrazioni e p-value.

Gli autori dichiarano che le mappe sono "la rappresentazione del modulo". Per ogni pixel il vettore Y
e' la serie delle 31 sotto-aperture; si inverte |Y| meno la sua media. Contrasto = massimo / mediana
del profilo medio lungo z. Rimescolamento = permutazione casuale dell'ordine prima dell'inversione.
⚠️ La sottrazione della media non compare nelle fonti degli autori: e' una scelta di questa catena,
e rendendo reale l'ingresso impone la simmetria dell'asse (quindi il test sul segno di Kz e' una
tautologia, non un esperimento).

**Con 499 permutazioni, p-value unilaterale:**

    Grande Piramide (Capella)   osservato 1,529 | null 1,196 ± 0,086 | p = 0,002
    Chefren (Capella)           osservato 1,509 | null 1,198 ± 0,088 | p = 0,010
    deserto piatto (Capella)    osservato 1,331 | null 1,209 ± 0,094 | p = 0,112
    sintetico senza sottosuolo  osservato 1,299 | null 1,205 ± 0,088 | p = 0,148

Sulla piramide il rimescolamento **non e' superato**: l'ordine delle sotto-aperture porta
informazione, e va detto.

**Da dove viene quell'informazione (scena Umbra di Mosul, 299 permutazioni):**

    collina naturale a est, rilievo senza cavita'   contrasto 1,704 | p = 0,0067
    corpo diga, galleria interna reale a 300-400 m  contrasto 1,313 | p = 0,283
    terreno piatto a ovest                          contrasto 1,302 | p = 0,313

Dove la cavita' c'e' davvero il test non risponde; dove c'e' solo rilievo e sotto non c'e' niente
risponde piu' che sulla Grande Piramide. **La variabile che comanda e' la forma della superficie.**
Coerente: gli inviluppi medi di |Y_k| di piramide, deserto e Chefren correlano 0,9986-0,9991, quindi
la risposta dello strumento e' identica ovunque e da sola non spiega la differenza fra piramide e
deserto; cio' che li distingue e' il rilievo.

Posizione delle colonne, vero contro mescolato: correlazione 0,86 su un profilo azimutale 1D
(sullo stesso ritaglio, in 2D, 0,65-0,79). Energia del tomogramma contro luminosita' radar: **0,892**
nella catena finale (0,925 e' la variante senza sottrazione della media).

Profili in profondita': Cheope/deserto 0,939 (Capella), 0,915 (Umbra); corpo diga/terreno a Mosul
0,9994. Camere note contro muratura piena: differenza/dispersione = 0,99.

Controllo con la fase (la versione fatta per prima): rapporto 1,008 su Cheope, 0,996 sul deserto.
Disegno diverso, macchie invece di colonne: le figure pubblicate sono tutte dal modulo.

### 8. Il blu: correlazione fra tomogramma e luminosità

Tomogramma dal modulo: energia E(x,y) = Σ_z |h(z;x,y)|. Correlazione di Pearson fra log10(E+1) e log10(ampiezza radar+1) sugli stessi pixel (812×400): +0,925. Stesso calcolo con il tomogramma dalla fase: -0,071.

⚠️ **Corretto il 4/9/2026.** Il valore 0,925 appartiene alla variante senza sottrazione della media;
la catena finale da' **0,892** (la fase da' -0,07). E la correlazione dimostra che la luminosita' e' un
forte confondente, non che ogni zona blu sia solo ombra: per quello servirebbe un modello di
sensibilita', non una correlazione.

### 9. Gravimetria: cosa vedrebbe un gravimetro

Camera cubica vuota di lato 80 m a 648 m: massa mancante M = 80³·2.500 kg/m³ = 1.28e+09 kg. Anomalia in superficie g = G·M/r² = 6,674e-11·1.28e+09/688² = 1.8e-07 m/s² = 18 microgal. Un gravimetro moderno risolve 1-5 microgal.


### 10. Potenza del radar al suolo

S = P·duty·G/(4πR²) = 5000·0.1·10^(45/10)/(4π·650.000²) = 3,0 µW/m². Il Sole: circa 1.000 W/m², cioè 3e+08 volte tanto.

S = P·duty·G/(4πR²) = 1000·0.05·10^(40/10)/(4π·650.000²) = 0,1 µW/m². Il Sole: circa 1.000 W/m², cioè 1e+10 volte tanto.
