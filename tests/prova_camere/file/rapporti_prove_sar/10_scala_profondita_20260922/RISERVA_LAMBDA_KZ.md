# Quale λ sta in Kz: chiusura della riserva di ESITO.md

23/9/2026. Lavoro fatto dopo l'esito, non coperto dal sigillo del protocollo.

## La domanda

ESITO.md lasciava aperto un punto. L'eq. 22 del paper (Kz = 4πB⊥/(λ ri sinθ)) non dice quale λ usi.
Con λ acustica la scala della profondità è v/f. Con λ radar la scala dipende da B⊥. Per rispondere
abbiamo letto gli altri paper di Biondi dove compaiono le stesse formule.

## Fonti aperte (cartella fonti_riserva/)

1. **Biondi, Addabbo, Clemente, Orlando, Tamburini, arXiv 2012.03899 (7/12/2020)**, "Geostationary Real-Time 3D
   Polarimetric RADAR Imaging by OAM Interferometry and Multi-Chromatic Analysis", p. 11, eq. 33, testuale:
   «The Abbe-Rayleigh diffraction is the limit constrains of the spatial resolution of classical SAR tomography [44]
   calculable as: δcsr = λR/2A. According to multi-baseline geometry depicted in Figure 12 (a), λ is the EM wavelength,
   R is the target-antenna LOS distance and A is the antenna aperture.» Il rif. [44] è Reigber e Moreira 2000,
   la prima tomografia SAR da aereo.
2. **Biondi, Clemente, Orlando, IEEE TGRS 2019** (strathprints 67610), p. 3, eq. 9-13. B⊥ è la componente ortogonale
   della baseline fisica fra due passaggi ripetuti («spatially separated by a physical baseline», «repeat-pass»),
   e λ è quella radar (dϕ = 4π/λ δρ; σz = λρ/(4πB) ...).
3. **Cheope, arXiv 2208.00811**, p. 11, eq. 22-24 (immagine cheope_arXiv_p11_eq22-24.png), e **MDPI RS 14, 5231**,
   righe 1027-1045 del testo estratto. Stessa Kz e stessa δT = λR/2A «where λ is the sound wavelength over the Earth».
   La Tabella 1 MDPI dà la portante radar di 9,6 GHz (λ radar = 0,0312 m).
4. **Figura dello schema delle baseline**: Cheope arXiv Fig. 5(d) a p. 9 e Vesuvio RS 14, 3828 Fig. 3(d) a p. 5.
   Il disegno è identico. Le posizioni 1, 2, ..., k stanno sulla stessa orbita, lungo l'asse azimuth, e B⊥1, B⊥2 sono
   segnati fra posizioni vicine. Il testo dice «Through the orbital change of view (which is performed in azimuth)».

## Il conto (prima versione, superata dal controllo avversario più sotto)

δ = λR/2A è la formula classica della risoluzione tomografica. Nel modello classico la λ che fissa la risoluzione è
la stessa che sta in Kz, perché la risoluzione è l'inverso dell'escursione di Kz (δz = λ r sinθ / 2ΔB⊥; Biondi
toglie sinθ). Nel 2020 Biondi scrive questa formula con λ elettromagnetica. Nel 2022 la riscrive identica e dichiara
λ acustica.

| Caso | δ dichiarata | con λ suono | con λ radar 0,0312 m | rapporto delle λ |
|---|---|---|---|---|
| Cheope arXiv (A 42.000 m) | 3,71 m | 3,71 m | 0,24 m | 15,4 |
| Cheope MDPI (A 84.000 m) | 0,92 m | 0,93 m | 0,12 m | 7,7 |
| Vesuvio (A 42.000 m) | 36 m | 37,6 m | 0,24 m | 155,6 |

## Premessa nostra, dichiarata, e CONTROLLO AVVERSARIO (23/9, stesso giorno)

La lettura numerica richiede che l'escursione delle B⊥ sia A. Il paper non dà valori numerici di B⊥.
Il controllo avversario ha fatto cadere questa premessa.

Parametri dalla Tabella 1 MDPI (righe 331-352 del testo estratto): portante 9,6 GHz, Doppler bandwidth 22 kHz,
platform velocity 7 km/s, observation height 650.000 m, acquisition duration 15 s. Strategia delle sotto-aperture
(righe 583-636): il filtro usa la banda BcD - BDL con BDL = BcD/2, e la finestra scorre sulla metà lasciata fuori.
Relazione standard fra banda Doppler e apertura sintetica (dalla loro eq. A1, δD = λR/2Lsa, con δaz = V/BD):
L = λ R BD / 2V. Premessa nostra: V = 7.000-7.550 m/s, R = 650.000 m.

| | V 7.000, BD 22 kHz | V 7.550, BD 22 kHz | V 7.000, BD 24 kHz |
|---|---|---|---|
| apertura sintetica intera | 31,9 km | 29,6 km | 34,8 km |
| escursione dei centri delle sotto-aperture (BD/2) | 15,9 km | 14,8 km | 17,4 km |
| risoluzione con λ radar | 0,64 m | 0,69 m | 0,58 m |
| risoluzione con λ suono 0,48 m | 9,8 m | 10,5 m | 9,0 m |

1. A = 42.000 m (e 84.000 m nel conto MDPI) supera l'intera apertura sintetica che la loro banda Doppler
   consente (circa 30-35 km). La frase «half the total length of the orbit, therefore about 42,000 m» non si
   ricava da nessun parametro della Tabella 1. Le risoluzioni dichiarate (3,71 m, 0,92 m, 36 m) non discendono
   dai parametri di acquisizione.
2. Con l'escursione reale la risoluzione dichiarata di 3,71 m non coincide né con la λ radar (circa 0,64 m) né
   con la λ suono (circa 10 m). **Il confronto numerico non discrimina fra le due letture. La tabella della sezione
   "Il conto" (λ radar fra 7,7 e 156 volte più fine) presuppone escursione = A, NON regge e si ritira.**
3. Per ottenere 3,71 m con la λ radar servirebbe un'escursione di 2.736 m, cioè meno di un quinto di quella
   descritta dalla loro strategia.

## Esito corretto

Resta solo la prova testuale che in Kz ci sia la λ del suono.
- Nel 2020 Biondi scrive δ = λR/2A con «λ is the EM wavelength» e nel 2022 la stessa formula con «sound wavelength».
- Subito dopo Kz il testo dice «The standard sonic tomographic model».
- In tutta la sezione l'unica λ definita con un valore è quella acustica.

La riserva quindi si restringe ma non si chiude con un numero. La conclusione di ESITO.md non cambia in nessuna
delle due letture. Con la λ del suono la scala in metri la fissa v/f. Con la λ del radar la fissano le B⊥, che
nessuna fonte dà e che sono spostamenti lungo la stessa orbita, non la baseline trasversale fra due passaggi
usata da Biondi nel 2019. In entrambi i casi la scala è una scelta di elaborazione non tarata.

Fatto nuovo, indipendente dalla λ: l'apertura A con cui calcolano la risoluzione non è compatibile con la loro
Tabella 1, e nel paper MDPI la stessa frase dice 42.000 m e il conto usa 84.000 m.

## Nota a margine

Il preprint arXiv di Cheope (sezione 4.1, p. 9) contiene la frase «This system is now induced to oscillate
harmonically, helped by the Earth magma instability», copiata dal paper del Vesuvio (RS 14, 3828, riga 271 del
testo). Nella versione MDPI la frase non c'è più. È solo un indizio del riuso del testo, non un argomento sul
metodo.
