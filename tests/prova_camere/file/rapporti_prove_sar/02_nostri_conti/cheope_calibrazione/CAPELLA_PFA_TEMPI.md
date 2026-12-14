# Capella PFA: geometria e tempi recuperabili

Audit del 4 settembre 2026, ripreso dopo il riavvio WSL. Solo metadati e
225 GCP per GeoTIFF; nessuna matrice radar completa letta o modificata.

## Esito operativo

Nei due prodotti Capella locali esiste una relazione documentata e numericamente
coerente fra tempo radar e angolo PFA. Non e' corretto dire che mancano tutti i
tempi. Non e' pero' corretto assegnare un tempo unico a ciascun bin della sola
FFT azimutale: nella geometria PFA conta anche la frequenza spaziale di range.
Questo audit non certifica ancora un inversore del prodotto complesso, una
misura di vibrazione o la localizzazione delle camere.

## Campi ricalcolati

La [specifica ufficiale Capella v1.8, pagina 16](https://support.capellaspace.com/hubfs/Capella_Space_SAR_Products_Format_Specification_v1.8.pdf?hsLang=en)
definisce `polar_angle_polynomial` come funzione dei secondi da `collect_start`,
ma `spatial_frequency_scale_factor_polynomial` come funzione dell'ANGOLO, non
del tempo. Le spaziature dentro `image_geometry` sono quelle del piano PFA.
La versione del documento non coincide con `product_version: 1.10` dei JSON.

Ricalcolo con polinomi a coefficienti in ordine crescente, 1001 istanti fra
inizio e fine raccolta. Controllo indipendente tramite
[`PFAType.pfa_polar_coords` di NGA SARPY](https://github.com/ngageoint/sarpy/blob/master/sarpy/io/complex/sicd_elements/PFA.py),
usando ARP ECEF, SRP, normale del piano slant e normale del piano di fuoco.

| Grandezza | 2024-10-04 | 2024-09-16 |
| --- | ---: | ---: |
| Durata `stop-start`, s | 32.868617740 | 31.847119489 |
| Angolo iniziale, rad | -0.156989334 | 0.140483600 |
| Angolo finale, rad | 0.156944040 | -0.140437790 |
| Derivata angolare minima/massima, rad/s | 0.00939233 / 0.00963050 | -0.00887730 / -0.00870809 |
| Massimo scarto angolo polinomio/geometria, rad | 2.226e-6 | 1.196e-6 |
| Massimo scarto fattore SF polinomio/geometria | 1.345e-6 | 7.632e-7 |
| SF nel riepilogo `center_of_aperture` | 11.435083146 | 10.058288399 |
| SF ricalcolato all'angolo del centro | 1.000001001 | 1.000000564 |

Il valore anomalo del riepilogo coincide, fino alle cifre memorizzate, con
`SF_poly(t_COA)`: risulta usato il tempo al posto dell'angolo. Il valore ottenuto
da `SF_poly(alpha_poly(t_COA))` concorda invece con la geometria orbitale.
Non usare il riepilogo SF nella conversione RF-frequenza spaziale; conservare
il JSON originale e ricalcolare il fattore dal polinomio. L'errore e' nei metadati di
questi prodotti, non dimostra nulla sul programma di Biondi e Malanga.

La monotonia rende invertibile `alpha(t)` sull'intervallo controllato, in
ordine temporale opposto nei due casi. La durata della raccolta NON dimostra
che ogni pixel conservi l'intera apertura con uguale peso.

## Griglia TIFF e piano slant

| Campo, metri per campione | 2024-10-04 | 2024-09-16 |
| --- | ---: | ---: |
| `image.pixel_spacing_row` | 0.042136308 | 0.046778256 |
| `image.pixel_spacing_column` | 0.400617987 | 0.424762904 |
| `image_geometry.row_sample_spacing` | 0.249827048 | 0.299792458 |
| `image_geometry.col_sample_spacing` | 0.042137207 | 0.046778703 |

Controllo eseguito: convertire ciascun GCP geodetico in ECEF e calcolare
`x=(ECEF-SRP).row_direction`, `y=(ECEF-SRP).col_direction`.
Una regressione affine su colonne e righe TIFF restituisce, rispettivamente,
0.249836/0.0421363 m per il 1004 e 0.299804/0.0467782 m per il 0916.
Quindi **PFA row corrisponde alla colonna TIFF; PFA col alla riga TIFF**,
con incremento positivo di entrambe nei due prodotti. Anche
`scene_reference_point_row_col` usa qui l'ordine PFA: [6214,59452] e
[5867,53633], non l'ordine riga/colonna raster.

Le spaziature 0.4006/0.4248 m descrivono invece l'estensione al suolo: il
rapporto slant/ground e' 0.623604/0.705788, vicino al seno dell'incidenza
0.623588/0.705775. Non vanno sostituite alla spaziatura slant per costruire
l'asse frequenziale PFA. Il controllo lineare con origine e spaziature dei
metadati lascia RMS x/y di 2.970/1.973 m e 2.630/2.057 m sui GCP: e' un
controllo di orientamento e scala, NON una geolocalizzazione delle camere
precisa al metro. Non abbiamo attribuito questi residui a una causa unica.

I vettori `row_direction` e `col_direction` sono entrambi opposti agli assi
polari `ip_x, ip_y` costruiti dalla routine SARPY al centro di apertura
(prodotti scalari -1, con termini incrociati inferiori a 4e-11).
Questo confronto geometrico da solo non stabilisce il segno della fase
complessa o la convenzione della FFT del prodotto.

## Formula utilizzabile, a condizioni esplicite

In coordinate polari standard del piano PFA, con frequenze spaziali in cicli/m:

```text
kappa = (2*f_RF/c) * SF(alpha)
Krg = kappa*cos(alpha)
Kaz = kappa*sin(alpha)
alpha = atan2(Kaz, Krg)
t = inversa_alpha(alpha), limitata alla raccolta
```

Per una FFT di immagine, gli assi sono invece in banda base. Prima della
formula servono orientamento, segno e portante coerenti. Il valore nominale
`2*fc/c` e' 64.0443063 e 64.3778695 cicli/m; non basta chiamare `fftfreq`
e trattare la sua coordinata range centrata su zero come `Krg`. La banda
radiale nominale `2*processed_range_bandwidth/c` e' 3.3296494 e 2.7783645
cicli/m, distinta dalla banda Nyquist della griglia e dal supporto rettangolare
effettivamente conservato dopo il ricampionamento PFA.

A `Kaz` fissato, `atan2(Kaz,Krg)` cambia al variare di `Krg`. Una finestra
solo azimutale seleziona dunque, in generale, un insieme di tempi dipendente
dal range frequenziale. La scorciatoia `linspace(0,T,n_sottoaperture)` non
e' una ricostruzione verificata del tempo fisico di questi dati.

## Cosa manca prima del test sulle camere

1. Certificare FFT, portante, orientamento complesso e supporto effettivo del
   TIFF con un bersaglio puntiforme e una ricostruzione andata/ritorno PFA.
2. Controllare pesi e ricampionamento applicati alla SLC, durata effettiva per
   bersaglio e artefatti della suddivisione temporale; usare tempi e pesi reali.
3. Dimostrare recupero di un movimento noto senza usare l'interno di Cheope
   per scegliere la soluzione. I polinomi radar non forniscono da soli una
   sorgente acustica, il suo istante iniziale o un operatore validato di
   propagazione superficie-cavita'.

Il [`capella.py` installato, SARPY 2.0.1](https://github.com/ngageoint/sarpy/blob/master/sarpy/io/complex/capella.py)
costruisce una griglia `RGZERO` e richiede `delta_line_time` e
`delta_range_sample`, assenti nei presenti JSON PFA. Non e' un convertitore
PFA pronto all'uso. Neppure il suo ribaltamento per acquisizioni left-looking
va trasferito automaticamente a questo ramo PFA.

Questo e' un ostacolo implementativo affrontabile, non la prova che i dati
siano inutilizzabili. Superarlo migliorerebbe la replica del primo stadio;
non convaliderebbe automaticamente il secondo stadio del paper del 2022,
ne' gli otto pozzi di 648 m sotto Chefren.

## Riproducibilita'

Input locali, senza modifiche:

- `~/sar/data/meta_1004.json`, SHA-256
  `a878a0c1a23f6a4148d6fe64c365c8e470487c53b24bfe6023685876568f3598`.
- `~/sar/data/meta_0916.json`, SHA-256
  `1826640092384b7980e03f5fa30fe0d352517b7c655a0907f2e98ec7688d4a37`.
- GCP letti da `slc_1004.tif` e `slc_0916.tif` nella stessa directory.

Runtime `~/sar/venv/bin/python`; SARPY 2.0.1. Ricalcoli con
`numpy.polynomial.polynomial.polyval`, `polyder`, `PFAType.pfa_polar_coords`,
`sarpy.geometry.geocoords.geodetic_to_ecf` e `numpy.linalg.lstsq`.
Il calcolo e' stato eseguito in comandi diagnostici, non in un nuovo reader.
