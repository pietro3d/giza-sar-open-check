# T2, T3, T4: catalogo dei parametri, ingresso in Y, taratura indipendente

Eseguito il 22/9/2026 secondo `PROTOCOLLO.md` (non modificato). Solo lettura di fonti, nessun dato SAR,
nessun calcolo di T1. Ogni citazione è copiata dal file indicato; i numeri di riga si riferiscono al file
locale citato. Dove la fonte è un PDF, indico anche la pagina del PDF.

## 0. Fonti lette

| Sigla | File | Cosa è | Copertura |
| --- | --- | --- | --- |
| AX | `01_loro/paper_2022_RemoteSensing_testo.txt` (1264 righe) e `01_loro/paper_2022_RemoteSensing.pdf` | Preprint arXiv 2208.00811v1 (riga 47: `arXiv:2208.00811v1 [eess.SP] 1 Aug 2022`). Il PDF in 01_loro è lo stesso preprint (37 pagine, LaTeX, 2/8/2022), NON la versione MDPI | sezioni 1-4 integrali, resto per ricerca mirata; passo chiave ricontrollato sul PDF con fitz (p. 11) |
| MH | `01_loro/paper_2022_pagina_MDPI.txt` | Pagina HTML MDPI (Remote Sens. 14, 5231), testo con LaTeX | sezioni 2-4 integrali, resto per ricerca mirata |
| MP | `02_nostri_conti/cheope_calibrazione/rilettura_fonti_team_20260913/fonti_paper/biondi_mdpi_final.pdf` (46 pp., SHA-256 `29d7be57...c79d`) e il suo `.txt` | PDF MDPI finale | passi chiave letti direttamente sul PDF con fitz (p. 16 e p. 21) |
| PR | `01_loro/peer_review_report.txt` | Pagina Peer-Review Record MDPI | corpo dei report integrale (righe 740-912) |
| VM | `.../fonti_paper/biondi_volcanoes.txt` e `.pdf` (SHA-256 `7a895622...2bc3`) | Biondi, Remote Sens. 2022, 14, 3828 (Vesuvio), versione MDPI | sezioni 2.2-4.3 integrali |
| VA | `scratchpad/2206.09200.pdf` (22 pp., SHA-256 `71017669...249e`), testo estratto con fitz | arXiv 2206.09200, «Scanning volcanoes by synthetic aperture radar» | ricerca mirata su tutto il testo, sezioni 2.2-4.3 lette |
| LB | `.../rilettura_fonti_team_20260913/estratti_libro/index_split_*.html` | Libro Malanga-Biondi, «Khnum-Khufu» (EPUB), citato con i locatori `kobo.*` | ricerca per termini su tutti gli split estratti; lettura integrale di kobo.253-294, 410-450, 543-546 di index_split_007 |
| CB | `01_loro/conferenza_biondi_intervento_separato.txt` | Intervento di Biondi (Spoleto) | ricerca mirata e lettura righe 36-68 |
| CS | `01_loro/conferenza_spoleto_2026-07-27_GIZA_punta_iceberg.md` | Spoleto 27/7/2026, trascrizione completa | ricerca mirata; lettura del passo di Malanga (righe 144-182) |
| CN | `01_loro/conferenza_citta_nascosta_atto_finale.txt` | Conferenza «Città nascosta» | ricerca mirata |
| JR | `01_loro/joe_rogan_2443_biondi_2026-01-23.txt` | Joe Rogan 2443 | ricerca mirata |
| CV1 | `02_nostri_conti/cheope_calibrazione/conferenze_nuovi_video/CllovumJrVM/TRASCRIZIONE.md` | Malanga, «La scoperta sotto la piramide di Chefren» | ricerca mirata |
| CV2 | `.../conferenze_nuovi_video/dTSj72C1LD8/TRASCRIZIONE.md` | «Giza proibita», Malanga e Biondi | ricerca mirata |
| DD | `01_loro/dossier_dati_aperti.md` | nostro dossier sull'accesso ai dati | ricerca mirata, nessun parametro degli autori |

Usati solo come guida, non come fonte: `01_loro/nostra_lettura_del_paper.md`, `VERIFICA_LIBRO_LETTURA_INDIPENDENTE_2026-09-04.md`,
`rilettura_fonti_team_20260913/LIBRO.md`, `ricerca_online_20260914/VESUVIO_LACUNE.md`. Ogni cosa presa da lì è stata riaperta
nell'originale prima di scriverla.

Riferimenti [49, 50, 52, 54] richiamati da MDPI come «calibration, validation» (navi e Mosul): letti per ricerca mirata in
`fonti_paper/biondi_ships766.txt`, `biondi_ships1637.txt`, `biondi_mosul.txt`, `biondi_bridges.txt`.

Risposte degli autori ai revisori: NON lette. Secondo `ricerca_online_20260914/wayback_allegati/README.md` i PDF «Author Response»
non sono stati recuperati (Wayback 404, origine 403). È una lacuna dichiarata, non una prova di assenza.

---

## T2. Catalogo dei valori dichiarati

### T2.1 Paper Cheope, versione arXiv (AX)

| Grandezza | Valore | Citazione letterale | Posizione |
| --- | --- | --- | --- |
| v | 6000 m/s | «Considering an average speed of propagation of the seismic waves of about v≈ 6000m s» | AX righe 675-677, PDF p. 11 |
| f | 12500 Hz | «a frequency of investigation set by us equal to 12500 Hz» | AX riga 677 |
| λ | 0,48 m | «the wavelength of these vibrations is equal to aboutλ = v f ≈ 6000 12500≈ 0.48m» | AX righe 677-680 |
| A | 42000 m | «extending the tomography to the maximum orbital aperture equal to half the total length of the orbit, therefore about42000 m» | AX righe 680-681 |
| R | 650000 m | «withR = 650000m» | AX riga 681 |
| δ | 3,71 m | «δz = λR 2A = 0.48·650000 2·42000 ≈ 3.71m. This is the tomographic resolution set to calculate all the experimental parts shown in section 5.» | AX righe 682-685 |
| definizioni | | «where λ is the sound wavelength over the Earth, R is the slant range, andA is the orbit aperture considered in the tomographic synthesis, in other words, consists to the Doppler bandwidth used to synthesize the sub-apertures» | AX righe 672-674 |
| banda di sintesi | 24 kHz | «The maximum tomographic resolution obtainable using this SLC data, synthesized at 24 kHz» | AX righe 674-675 |
| B⊥, ri, θ | nessun valore numerico | «Kz = 4πB⊥ λri sinθ ,i = 1,...,k ,B⊥ is thei−th orthogonal baseline which is visible in Figure 5 (d), and ri is the i−th slant-range distance» | AX righe 662-664 |
| Tabella 1 | quota 650000 m, 7 km/s, 5 s, Stripmap, 250 MHz, PRF 2 kHz | «Acquisition duration 5 s», «Platform velocity 7 km/s», «Observation height 650000 m» | AX righe 196-206 |

Nota: R = 650000 m nella formula coincide con la «Observation height» della Tabella 1 ma nel testo è chiamato «slant range».

### T2.2 Paper Cheope, versione MDPI (MH, MP), VERIFICATA sul testo originale

La nostra nota (λ = 6000/25000 = 0,24 m, δ = 0,92 m) è confermata su due originali indipendenti: la pagina HTML MDPI e il PDF MDPI.

| Grandezza | Valore | Citazione letterale | Posizione |
| --- | --- | --- | --- |
| v | 6000 m/s | «Considering an average speed of propagation of the seismic waves of about v ≈6000 m/s» | MP riga 1051-1052, PDF p. 16; MH righe 509-513 |
| f (testo) | 12.500 Hz | «a frequency of investigation set by us equal to 12,500 Hz» | MP righe 1052-1053; MH riga 513 |
| f (formula) | 25.000 | «λ = v f ≈ 6000 25,000 ≈0.24 m» | MP righe 1053-1056; MH riga 515 (`\frac{6000}{25 , 000} \approx 0.24`) |
| λ | 0,24 m | idem | idem |
| A (testo) | 42.000 m | «extending the tomography to the maximum orbital aperture equal to half the total length of the orbit, therefore about 42,000 m» | MP righe 1057-1058; MH riga 516 |
| A (formula) | 84.000 m | «δz = λR 2A = 0.24·650,000 2·84,000 ≈0.92 m» | MP righe 1059-1062; MH riga 520 |
| R | 650.000 m | «with R =650,000 m» | MP riga 1058; MH righe 518-519 |
| δ | 0,92 m | idem | idem |
| banda di sintesi | 24 kHz | «The maximum tomographic resolution obtainable using these SLC data, synthesized at 24 kHz» | MP righe 1050-1051 |
| Tabella 1 | Doppler bandwidth 22 kHz, 15 s, Spotlight, 400 MHz, 650.000 m | «Doppler bandwidth 22 kHz», «Acquisition duration 15 s», «Observation height 650,000 m» | MP righe 339-356, PDF p. 6; MH righe 1129-1143 |
| pixel verticale | 1 m | «the vertical axis is estimated through the sound focusing algorithm and therefore is applied by algorithm (24). In this context, it is possible to state without any reasonable doubt that each pixel corresponds to 1 m of spatial resolution in space.» | MP righe 1290-1292, PDF p. 21 (verificato con fitz); assente in AX |

Incoerenze interne alla versione MDPI, tutte scritte nel testo: f = 12.500 nelle parole e 25.000 nella formula; A = 42.000 nelle
parole e 84.000 nella formula. Ricalcolo con i numeri stampati: 0,24 × 650.000 / (2 × 84.000) = 0,93 m (stampato 0,92);
con A = 42.000 del testo verrebbe 1,86 m.

### T2.3 Paper Vesuvio (VM, VA)

| Grandezza | Valore | Citazione letterale | Posizione |
| --- | --- | --- | --- |
| v | 3500 km/h, «approximately 972 m/s» | «Considering an average speed of propagation of the seismic waves of about v ≈3500 km h (approximately 972 m s )» | VM righe 422-425, PDF p. 7; VA PDF p. 7 (identico) |
| f | 200 Hz | «a frequency of investigation set by us equal to 200 Hz» | VM righe 425-426; VA p. 7 |
| λ | 4,86 m | «λ = v f ≈3500 200 ≈ 4.86 m» | VM righe 426-429; VA p. 7 |
| A | 42.000 m | «therefore about 42,000 m» | VM riga 430; VA p. 7 («42000 m») |
| R | 650.000 m | «R = 650, 000 m» | VM riga 431 |
| δ | 36 m | «δz = λR 2A = 4.86·650,000 2·42,000 ≈36 m. This is the tomographic resolution set to calculate all the experimental parts shown in Section 3.» | VM righe 431-435 |
| Tabella 1 | Doppler 22 kHz, 14 s, 650.000 m | «Doppler Bandwidth 22 kHz», «Acquisition duration 14 s», «Observation height 650,000 m» | VM righe 494-515, PDF p. 9 |
| seconda frequenza | non dichiarata | «The same results are obtained by calculating the sonic tomogram at a lower vibrational frequency, for which the result is visible in Figure 12.» | VM righe 579-580, PDF p. 12 |

Nota: la frazione stampata 3500/200 vale 17,5, non 4,86; il 4,86 corrisponde a 972/200. Con λ = 4,86 m la formula dà 37,6 m, stampato 36 m.

### T2.4 Libro (LB)

| Grandezza | Valore | Citazione letterale | Locatore |
| --- | --- | --- | --- |
| f | «proporzionale al valore di 432 Hz» | «quello principale era la frequenza vibrazionale di scansione, e non è un caso che sin da subito la migliore frequenza sia risultata una proporzionale al valore di 432 Hz.» | index_split_007 kobo.257.1 |
| f | «comparabili con 4,32 Hz e suoi multipli» | «Abbiamo capito che era necessario usare frequenze un po’ più basse e, in base all’esperienza, abbiamo notato che usando frequenze comparabili con 4,32 Hz e suoi multipli le cose andavano meglio.» | index_split_007 kobo.545.3 |
| v (granito, capitolo Shamir, non riferito alla tomografia) | 4.000 m/s | «nel granito, essi percorrerebbero l’interno del materiale a 4.000 metri al secondo» | index_split_009 kobo.455.2 |
| aperture orbitali (focalizzazione delle immagini, non la A della formula δ) | 105 km totali, 52,5 km per la master | «il satellite vola nello spazio a circa 7 chilometri al secondo e quindi, in tale lasso di tempo, percorre circa 105 chilometri»; «focalizziamo la prima immagine (la master) impiegando solamente 7,5 secondi di tempo orbitale, quindi un’orbita pari a 52,5 chilometri» | index_split_007 kobo.426.3-426.4 |
| profondità di indagine | 200 m | «fino a 200 metri di profondità» | index_split_007 kobo.562.1 |

Nel testo del libro estratto non compaiono 6000, 12500 né una λ acustica (ricerca per termini su tutti gli split, confermata dal
registro di `LIBRO.md`, che dichiara «Nessuna occorrenza testuale di `12500`»).

### T2.5 Conferenze e interviste

| Fonte | Valore | Citazione letterale | Posizione |
| --- | --- | --- | --- |
| CS, Malanga | v = 4000 m/s (granito) | «La velocità la sappiamo perché la velocità, per esempio, nel granito sappiamo che è 4000 m/s.» | CS riga 162; tabella riga 856, 02:21:31 |
| CS, Malanga | v = 4000 m/s ipotizzata; acqua 1400 m/s | «Eh, ammettiamo per noi non lo sappiamo, che questa roba sia di granito 4000 m/s. [...] se lì c'è dell'acqua, l'acqua è 1400 m/s» | CS riga 182; righe 935-936, 02:40:09-02:40:22 |
| CV1, Malanga | v = 4000 m/s | «ammettiamo che sia granito / velocità del suono nel granito 4000 m/s» | CV1 righe 981-982, 00:38:48-00:38:51 |
| CB e CS, Biondi | banda acustica 0-20 kHz | «avevamo a disposizione un canale informativo molto generoso che andava da 0 a 20 kHz» | CB riga 13, [00:12]; CS riga 84 |
| JR | nessun valore di v, f, λ | ricerca per `hertz`, `Hz`, `m/s`, `wavelength`, `velocity`: solo «speed of the light» (riga 53) | JR |
| CN | nessun valore di v, f, λ acustici | unica velocità: «3 e 14 m/s» in una simulazione di un coperchio (riga 21) | CN |

In CS e CV1 la velocità è detta ma la frequenza non è indicata: non esiste un insieme v, f completo in quelle fonti.

### T2.6 Fattori di scala

Riferimento: v = 6000 m/s, f = 12.500 Hz, λ0 = 0,48 m, A = 42.000 m, R = 650.000 m, δ0 = 3,71 m (AX).
Nell'operatore Kz = 4πB⊥/(λ ri sinθ) la scala di z è proporzionale a λ · ri / B⊥. R vale 650.000 m in tutte le fonti, quindi il
suo fattore è 1 ovunque. A compare solo nella formula della risoluzione δ; nessuna fonte pubblica i valori di B⊥, ri o θ, perciò
l'effetto di A sulla coordinata z dell'operatore non è calcolabile dalle fonti.

**Insiemi coerenti scritti in una sola fonte**

| Insieme | v | f | λ | A | R | Fattore profondità λ/0,48 | δ stampato | δ ricalcolato | Fattore su δ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AX Cheope | 6000 | 12.500 | 0,48 | 42.000 | 650.000 | **1** | 3,71 | 3,71 | 1 |
| MP/MH Cheope, formula | 6000 | 25.000 | 0,24 | 84.000 | 650.000 | **0,5** | 0,92 | 0,93 | 0,25 |
| MP/MH Cheope, parole | 6000 | 12.500 | (0,48) | 42.000 | 650.000 | 1 | non stampato | 3,71 | 1 |
| VM/VA Vesuvio | 972 (3500 km/h) | 200 | 4,86 | 42.000 | 650.000 | **10,1** | 36 | 37,6 | 9,7 (stampato), 10,1 (ricalcolato) |

La stessa versione MDPI contiene quindi due scale che differiscono di un fattore 2, a seconda che si prenda f dal testo o dalla
formula. Il Vesuvio usa una scala 10,1 volte quella di Cheope con la stessa geometria orbitale (A e R identici).

**Valori isolati (manca il secondo parametro nella stessa fonte).** Il rapporto è calcolabile solo a parità dell'altro
parametro, che la fonte non dichiara; lo riporto come rapporto condizionale, non come fattore delle loro immagini.

| Fonte | Valore | Rapporto condizionale |
| --- | --- | --- |
| CS, CV1 Malanga | v = 4000 m/s, f non detta | 4000/6000 = 0,67 se f = 12.500 |
| CS Malanga | acqua 1400 m/s (detto per spiegare zone scure, non come scala) | 1400/6000 = 0,23 se f = 12.500 |
| LB | f proporzionale a 432 Hz | con v = 6000 (preso da AX, fonte diversa): 12.500/432 = 28,9 |
| LB | f multiplo di 4,32 Hz | con v = 6000 (AX): 2894 volte il valore base per f = 4,32; il multiplo effettivo non è scritto |
| LB | f = 432 Hz con v = 4000 (entrambi nel libro, ma in capitoli diversi) | (4000/432)/0,48 = 19,3 |

Le combinazioni con il libro mescolano valori scritti in punti o fonti diverse: nessuna fonte dice che le figure siano state
calcolate con quelle coppie. Il libro dice solo «proporzionale» e «multipli», quindi il valore esatto di f non è ricavabile.

---

## T3. v, f o λ acustica entrano nel calcolo di Y?

**Nelle equazioni del paper, no.** Percorso delle sezioni 3-4 di AX (identico in MH/MP):

1. Eq. (1)-(3), segnale SLC. La λ che compare è la lunghezza d'onda elettromagnetica: «sSLC (k,x ) = 2Nτ exp [ − 4π λ r ]»
   (AX righe 254-258), «BcD = 4Nd λr are the total chirp and Doppler bandwidths» (AX righe 270-271), «L = λr da is the azimuth
   electromagnetic footprint width» (AX righe 246-248).
2. Eq. (4)-(6), sotto-aperture Doppler. Compaiono solo bande radar: «BDL = BCD 2 is the bandwidth we left out from the matched-ﬁlter
   boundaries» e lo spostamento «At each Doppler frequency shift BcD−BDL ND every element of 4, and 5 is populated» (AX sezione 3.1).
3. Eq. (7)-(12), moto del bersaglio. V è la velocità della piattaforma: «ϵr1 = vr V (due to range velocity); ϵr2 = arR0 V 2 [...]
   ϵc1 = vc V» (AX righe 537-541; «V is the platform velocity», riga 240).
4. Eq. (13)-(20), modello a molla. Gli ingressi sono gli shift misurati: «In 20{a,b} are the instantaneous shifts estimated by the
   coregistrator» (AX riga 647). In eq. (19) λ è un terzo significato: «λ is the damping coefﬁcient» (AX riga 640).
5. Eq. (21): «Y = [y(1),..., y(k)],∈ Ck×1», vettore dei k campioni della funzione (20) (AX righe 648-650).
6. v = 6000 e f = 12.500 compaiono per la prima volta a AX righe 675-680, dopo eq. (24), nel solo calcolo di δ.

Lo schema di calcolo del Vesuvio conferma l'ordine: blocchi 1-7 DFT2, finestre, IDFT2, pixel tracking; «The result of
pixel-tracking is the generation of complex vectors that will form block 8 (non-computational), which represents the raw
tomographic complex data» (VM righe 452-455); solo dopo «The focus of the raw tomographic signal is effected by computational block
9, representing the DFT mathematical operator» (VM righe 456-457). Nessun blocco da 1 a 8 contiene v o f.

**Due punti da dichiarare, come chiede il protocollo.**

- **Quale λ sta in Kz.** Eq. (22) usa «Kz = 4πB⊥ λri sinθ» senza dire quale λ. L'identificazione con la lunghezza d'onda acustica è
  scritta solo per la formula di δ («where λ is the sound wavelength over the Earth», AX riga 672). Nel paper lo stesso simbolo indica
  anche la λ elettromagnetica (eq. 1) e lo smorzamento (eq. 19). Il protocollo assume λ acustica in Kz: è la lettura coerente con la
  formula di δ, ma il testo non lo scrive.
- **Il libro lega f alle sotto-aperture.** «Lo scostamento della master rispetto alla slave (sintetizzate dalla stessa immagine) è
  proporzionale alla frequenza delle vibrazioni che stiamo ascoltando.» (LB index_split_007 kobo.440.2-443.1). E sulla scelta della
  frequenza: «capire quale fosse la miglior frequenza da impostare in modo da minimizzare i problemi dovuti alle ambiguità Doppler,
  nonché quelli dovuti alla comparsa di spurie e artefatti (non voluti) che comparivano in fase di focalizzazione delle immagini
  acustiche sar» (kobo.545.1). Nessuna fonte dà la legge numerica fra scostamento e f, né dice che f = 12.500 Hz fissi lo scostamento.
  Quindi per f non si può escludere, sulla base del libro, un ingresso nella costruzione di Y; nel paper non c'è.
- **v non entra mai in Y in nessuna fonte.** v compare solo dentro λ = v/f. A f fissata, cambiare v cambia solo l'operatore.

Esito T3: nel metodo pubblicato (paper) Y non dipende da v, f o λ acustica. Riserva: il libro afferma, senza formula, un legame
qualitativo fra lo scostamento master/slave e la frequenza «ascoltata». La riserva riguarda f, non v.

---

## T4. Esiste una taratura indipendente di v, f o della scala di z?

Riporto tutto ciò che ho trovato, a favore e contro, poi dove ho cercato senza trovare.

### T4.1 Quello che le fonti dicono sulla scelta di v e f

- AX/MP: v è un valore medio assunto, f è scelta dagli autori: «an average speed of propagation of the seismic waves of about
  v≈ 6000m s , a frequency of investigation set by us equal to 12500 Hz» (AX righe 675-677).
- VM: stessa formula con valori diversi, «a frequency of investigation set by us equal to 200 Hz» (VM righe 425-426).
- LB: f scelta sulla qualità dell'immagine: «in base all’esperienza, abbiamo notato che usando frequenze comparabili con 4,32 Hz e
  suoi multipli le cose andavano meglio» (kobo.545.3); «la migliore frequenza sia risultata una proporzionale al valore di 432 Hz»
  (kobo.257.1).
- CS, Malanga: v presa da un valore noto del materiale, poi ammessa come ipotesi: «nel granito sappiamo che è 4000 m/s» (02:21:31) e
  «ammettiamo per noi non lo sappiamo, che questa roba sia di granito 4000 m/s» (02:40:09).
- JR, Biondi: «then we adjust our algorithms to go deeper. And so when we did this uh very nice things be began to to appear on our
  results» (JR riga 8, [00:08]).

Nessuna fonte descrive una misura di v dai dati.

### T4.2 Calibrazioni e validazioni dichiarate (favorevoli agli autori, riportate per intero)

1. **Libro, Vesuvio come calibrazione per Cheope.** «Era quindi giunto il momento di passare alla calibrazione del sistema di misura.
   Questa nostra scelta sarebbe stata utile sotto due profili: da un lato ci avrebbe permesso di sintonizzare finemente il nostro
   software con le vibrazioni del Vesuvio, consentendoci nel contempo di ottenere una versione ottimale del set di parametri da
   impiegare poi con successo su Khnum-Khufu» (kobo.269.2-273.1). «Chiusa la parentesi vulcanologica, indispensabile per ragioni di
   calibrazione, eravamo finalmente pronti a condurre il nostro esperimento sulla piramide di Khnum-Khufu. [...] ringraziare anche qui
   l’Istituto Nazionale di Geofisica e Vulcanologia (ingv) per averci fornito i dati sismologici in-situ necessari per calibrare il
   nostro sistema di sintesi Doppler-Imaging satellitare. Tali dati ci hanno permesso di sincronizzare, sia nel dominio del tempo che
   nel dominio della frequenza, le vibrazioni sismiche di sottofondo registrate dalle stazioni di terra con quelle stimate dal radar
   satellitare.» (kobo.291.1-293.2).
   Cosa calibra, secondo il testo: la sincronizzazione in tempo e frequenza delle vibrazioni (cioè Y), non la scala di profondità.
   Il «set di parametri» trasferito non è elencato, e i valori pubblicati non coincidono: Vesuvio v ≈ 972 m/s, f = 200 Hz; Cheope
   v ≈ 6000 m/s, f = 12.500 Hz (T2.6).
2. **Vesuvio, validazione topografica (VM 4.1).** «The topographic lines are superimposed on the estimated tomographic sections.
   [...] The visual analysis shows the surface tomogram overlapping almost perfectly with the topographic line» (VM righe 607-617,
   PDF pp. 13-14). È un controllo esterno (SRTM) sulla superficie del tomogramma, cioè sulla quota zero e sulla forma del profilo;
   il testo non dice se v e f siano stati fissati prima del confronto e non riporta scarti numerici.
3. **Vesuvio, validazione delle vibrazioni (VM 4.2).** «the vibrational data estimated by the satellite and those provided by the
   seismic in situ stations listed in Table 2 are synchronized in space and time» (VM righe 661-663); stazioni IV-VCRE e IV-VBKN
   (righe 664-679). Riguarda Y, non la profondità.
4. **Vesuvio, validazione tomografica (VM 4.3).** «In this section, the comparison of data estimated through magnetotelluric
   tomography with those estimated through SAR tomography is evaluated. [...] The estimated tomographic planes found the perfect
   overlap of the estimated results with the radar.» (VM righe 731-736, PDF p. 18); sovrapposizioni «50% overlay» (righe 748, 751, 759);
   con i terremoti INGV: «we ﬁnd a good correlation between the red seismic events that coincide very much in space with the
   magmatic consistency estimated through the SAR seismic tomography. The depth also coincides greatly.» (VM righe 783-786, PDF p. 20).
   È il controllo più vicino a una taratura della profondità presente nelle fonti. È dichiarato come confronto visivo («the visual
   comparison», riga 732; «visual validation», riga 766; «From a visual comparison», riga 780), senza numeri di scarto, senza dire se v = 972 e f = 200 siano stati
   fissati prima di vedere la magnetotellurica, e con una seconda elaborazione a frequenza più bassa non quantificata che dà «The same
   results» (righe 579-580). Con una f diversa la scala di z cambia (T2.6), quindi quella frase richiede di sapere come è graduato
   l'asse di Figura 12; il testo non lo dice.
5. **MDPI Cheope, rinvio a calibrazioni precedenti.** «considering all the calibration, validation as well as performance estimation
   experiments extensively described in [49,50,52,54]» (MP righe 311-314, PDF p. 5; MH riga 46). Nei testi di quei lavori (navi,
   Mosul, ponti) non ho trovato tomografia in profondità né velocità acustiche: le sole velocità sono quelle di vibrazione dei
   bersagli (per esempio «Peak vibrating velocity = 0.28 m/s», `biondi_mosul.txt` riga 636).
6. **MDPI Cheope, scala delle misure.** «The measures reported are evaluated by using Tape Measuring Wall Area software [...]
   employing as internal standard the pyramid’s base length and are in accordance with the results afforded by SAR data.» (MP righe
   1718-1721, PDF p. 38; stesso testo in AX righe 957-959, con i refusi «emploing» e «lenght»). È una scala fissata su una dimensione nota dell'oggetto stesso, applicata
   alle figure dopo il calcolo; non fissa v o f e non è indipendente dal bersaglio.
7. **MDPI Cheope, pixel = 1 m.** «each pixel corresponds to 1 m of spatial resolution in space» (MP riga 1292, p. 21). È
   un'affermazione, non una taratura; assente in AX.
8. **Conferenze, «proof of concept» e «benchmark».** Gran Sasso: «this technology got the exact dimensions of this particle collider
   that's deep in this mountain. >> Yes at 1.4 kilometers with respect to the top.» (JR riga 11, [00:12]). Mosul: «addirittura a 3-400
   m di profondità ci sta una galleria» (CB riga 47, [00:46]). San Gottardo: «circa 2 km di profondità» (CB riga 51, [00:50]). Pozzo
   di Osiride: «questo qui lo usiamo come benchmark in quanto questo è il conosciuto del pozzo di Osiride [...] abbastanza bene sul
   misurato e sulla realtà» (CB riga 52, [00:51]). Chefren: «c'abbiamo il marker dei 145 m che bene o male l'altezza della piramide è
   137» (CB riga 57, [00:56]). CV2: «Queste misure le abbiamo validate con altre prove laboratorio dove lì c'è scritto tutto. Abbiamo
   fatto delle misure su delle, chiamiamoli dei dei benchmark ben noti, quindi in modo da misurare e da determinare in maniera esatta
   tutto quello che stiamo facendo.» (CV2 righe 982-988, 00:42:54-00:43:15). In nessuno di questi passi sono detti v, f, λ, né se i
   parametri fossero fissati prima del confronto con la profondità nota.

### T4.3 Obiezioni dei revisori sullo stesso punto

- «validation of the results is missing» (PR riga 797, nuovo revisore 1).
- «I would have expected to see some careful validation experiments on well-known targets, in a well-known environment, with well
  characterized vibrations.» (PR riga 863, revisore 2 del primo giro).
- «none of the tomograms have meaningful axes, providing an indication of size, for example in metres. The tomograms are overlayed
  with a pyramid sketch, leading to the impression that the authors have stretched and translated the tomograms and the sketch until
  by eye, they give the impression of a possible match in features.» (PR riga 866).
- Le risposte degli autori sono negli allegati non recuperati (sezione 0).

### T4.4 Dove ho cercato senza trovare una taratura con parametri fissati prima

AX, MH, MP (testo integrale per `calibrat`, `validat`, `benchmark`, `ground truth`, `velocity`, `m/s`); PR integrale; VM sezioni
2.2-4.3 integrali e VA per ricerca mirata; LB tutti gli split estratti per `calibra`, `taratur`, `velocit`, `Hz`, `lunghezza d'onda`,
`profondit`; CB, CS, CN, JR, CV1, CV2 per `taratur`, `calibra`, `benchmark`, `m/s`, `Hz`, `lunghezza d'onda`, `INGV`, `Vesuvi`,
`Flegrei`, `magnetotell`; i quattro lavori richiamati [49, 50, 52, 54].

**Campi Flegrei.** L'unica occorrenza in tutto il dossier è l'introduzione del Vesuvio: «The morphology of the volcanic complex
(including the Campi Flegrei) clearly reveals its active nature» (VM riga 55; VA riga 17). Nessuna elaborazione né taratura sui
Campi Flegrei nelle fonti del dossier.

**Magnetotellurica e INGV.** Presenti solo nel Vesuvio (T4.2, punti 3 e 4) e nel ringraziamento del libro (punto 1).

Esito T4: nessuna fonte descrive come v e f (o la scala di z) siano stati fissati indipendentemente dai bersagli, né una misura di
v dai dati. Esistono confronti con riferimenti esterni (SRTM, magnetotellurica e ipocentri INGV al Vesuvio; Gran Sasso, Mosul,
Gottardo, Osiride nelle conferenze), ma sono dichiarati visivi o riportati senza parametri e senza l'ordine in cui i parametri
sono stati fissati. I parametri del Vesuvio non coincidono con quelli di Cheope, quindi il Vesuvio non trasferisce una scala
numerica documentata alla piramide. Resta non verificabile il contenuto delle risposte ai revisori.

---

## Riassunto in 10 righe

1. Paper arXiv Cheope: v 6000 m/s, f 12.500 Hz «set by us», λ 0,48 m, A 42.000 m, R 650.000 m, δ 3,71 m (righe 671-685).
2. MDPI verificato su HTML e PDF originali (p. 16): parole f 12.500 e A 42.000, formula 6000/25.000 = 0,24 m e 2·84.000, δ 0,92 m.
3. La versione MDPI contiene quindi due scale di profondità che differiscono di un fattore 2 (0,5 o 1 rispetto all'arXiv).
4. Vesuvio: v 3500 km/h (972 m/s), f 200 Hz, λ 4,86 m, stessi A e R: la scala di profondità è 10,1 volte quella di Cheope.
5. Libro: f «proporzionale a 432 Hz» e «4,32 Hz e multipli» scelte perché «le cose andavano meglio»; Malanga: 4000 m/s «ammettiamo».
6. T3: nelle eq. 1-21 del paper v, f e λ acustica non entrano in Y; compaiono solo dopo l'eq. 24, nel calcolo di δ.
7. Riserve T3: il testo non dice quale λ stia in Kz; il libro lega f allo scostamento master/slave, senza formula. v non entra mai in Y.
8. T4: nessuna taratura di v o f con parametri fissati prima e nessuna misura di v dai dati, in nessuna fonte.
9. A favore degli autori: al Vesuvio confronti visivi con SRTM, magnetotellurica e ipocentri INGV («The depth also coincides greatly»).
10. Ma lì i parametri sono diversi da Cheope, gli scarti non sono numerici e le risposte ai revisori non sono state lette.
