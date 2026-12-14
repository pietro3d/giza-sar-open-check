# Seyfzadeh's 7 gates on ICEYE X50 and the reflector to the side | package of 1 December 2026

Everything needed to rerun the test described in the email of 1 December 2026 and on
accadradinuovo.com/Lab/giza_sar_verifica_en.html#dicembre. It is our replica, built from the public description of the
method. It is not Seyfzadeh's code.

## What is inside

| File | What it is |
|---|---|
| `PROTOCOL_EN.md`, `ADDENDUM_A_EN.md`, `ADDENDUM_B_EN.md` | English translations of the 3 preregistered documents |
| `PROTOCOLLO.md`, `ADDENDUM_A.md`, `ADDENDUM_B.md` | The sealed Italian originals |
| `SIGILLO*.sha256`, `SIGILLO*_UTC.txt` | The 3 seals (SHA-256 of documents and code) and their UTC times |
| `seyfzadeh_sui_filtri.txt` | Seyfzadeh's public comments that the gate definitions were taken from (part of the first seal) |
| `get_x50_tiles.py` | Fetches the needed part of the public X50 SLC (about 470 MB) |
| `traccia.py` | Tracking with the rectangular 1 Hz bank, any K |
| `traccia_riflettore.py` | The same tracking with a row of reflectors planted in the SLC |
| `finestre_native.cpp`, `filtri.py` | Windowed fit (score and b/a of every window) and the 7 gates |
| `prova.py`, `rapporto.py` | Main test over the 6,480 combinations and its tables |
| `prova_A.py`, `prova_A2bis.py` | Tests A1 (brightness to the side), A2 and A2-bis (planted reflector) |
| `figura.py` | The figure |
| `focalizzazione.py`, `banco.py`, `metriche.py` | Depth scale (kz), bank constants, helpers |
| `replica/` | The replica modules the scripts import: scene reading and geometry, registration, fit, evaluation criteria |
| `results/` | Outcome (`ESITO.md`), tables, figure and small JSON files with the numbers |

The outcome and the tables in `results/` are in Italian. The English page linked above has the same numbers. A short
glossary is at the end of this file.

## The seals
`sha256sum -c SIGILLO.sha256` and the same on the 2 addendum seals. Some lines fail on purpose, because the seals keep
the history of the files that changed during the day, and the notes say why (`results/NOTE_ESECUZIONE.txt`):
- `filtri.py` in the first seal is the first version, kept here as `filtri_v1_sigillata.py`. It was rewritten for speed
  and gives identical maps (270 random combinations and 1 real file). The current `filtri.py` is the second `filtri.py`
  line of the addendum A seal.
- `traccia_riflettore.py` has 3 hashes, 1 in the addendum A seal and 2 in the addendum B seal. The last change corrects
  the name of the output file. The current file is the last one in the addendum B seal.
- `prova_A.py` in the addendum A seal had the A1 control at +200 columns, which falls outside the strip. The current
  file, control at -200, is the one in the addendum B seal, written before running A1.

## Requirements
Linux, Python 3.12 with numpy, scipy, rasterio and matplotlib (we used numpy 2.5.4, scipy 1.18.1, rasterio 1.5.2), requests
for the download, a C++17 compiler. A few GB of RAM per tracking job and about 1 GB of disk. `rasterio` is imported by
`replica/scene.py` for the Capella scenes and is not used on X50.

## The scene
ICEYE Dwell Precise, product 4806740, 2 June 2025, from the ICEYE open data catalog
(`ICEYE_STQ4S3_20250602T202139Z_4806740_X50_SLEDP_SLC.tif`, 10 GB). `get_x50_tiles.py` reads by HTTP range only image rows
12800 to 14335 of the TIFF, over all its 76,182 columns. In the TIFF the long axis is azimuth. `replica/scene.py`
transposes it, so in the code and in the documents "rows" are azimuth samples (0.065632 m each) and "columns" are range
samples (0.09762 m). PRF 105,899.339 Hz, processed band 0.746 of the PRF, T = 16.193 s.

## Running it

    python get_x50_tiles.py
    mkdir -p lib tracking esiti
    c++ -O3 -std=c++17 -shared -fPIC finestre_native.cpp -o lib/finestre.so

**Short path, the planted reflector only** (each tracking takes 5 to 6 minutes with 14 processes, the fits under a
minute; the last argument of the tracking scripts is the number of processes):

    python traccia.py piana_reale_intera 3360 14      # open ground line, no reflector
    python traccia_riflettore.py 30 14 330            # amplitude 30 x rms, 330 rows to the side
    python traccia_riflettore.py 10 14 330
    python traccia_riflettore.py 30 14 927
    python prova_A.py A2                              # writes the profile without reflector (and the 300-row case if tracked)
    python prova_A2bis.py                             # table in esiti/TABELLE_A2bis.md

For the 300-row case of addendum A, run `python traccia_riflettore.py F 14` with F = 3, 10, 30 before `prova_A.py A2`.

**Whole test** (about 40 minutes of tracking and 30 of fits on a 32-core machine):

    for job in osiride_reale_intera osiride_reale_prima osiride_reale_seconda osiride_rumore_intera; do
        python traccia.py $job 3360 7 & done; wait
    python traccia.py piana_reale_intera 3360 14
    python traccia.py piana_sud_reale_intera 3360 14
    python prova.py fit 14            # 102 fits: 17 series x 6 W
    python prova.py valuta 6          # the 7 criteria over the 6,480 combinations
    python prova.py pianta 14         # planted ellipse
    python prova.py sensibilita 14    # per_look focus at the primary setting
    python rapporto.py                # tables in esiti/TABELLE.md (ours are in results/TABELLE.md)
    python prova_A.py A1              # brightness to the side, esiti/TABELLE_A1.md
    python figura.py en

`traccia.py` checks itself as it runs: the 1 Hz DFT against a direct sum (relative error under 2e-8) and the incremental
looks against a direct rebuild (under 1e-12). It stops if either fails.

## Checked from scratch
On 2 December 2026 this package was unpacked into an empty folder and the short path was run as written above. The 114
downloaded tiles are byte-identical to the ones used on 1 December, the 4 tracking files give the same q vectors bit for
bit, and `esiti/TABELLE_A2bis.md` comes out identical to the A2-bis part of `results/TABELLE_RIFLETTORE.md`
(330 rows at amplitude 30: band at 32.75 m, 33.10 expected, 6.67 times the background). The whole test was not rerun.

## The 2 tests in words, to port them to another chain

**Brightness to the side (A1).** With rectangular masks and a 1 Hz shift, O is R minus 1 bin at the low edge plus 1 bin
at the high edge, and each 1 Hz bin is a sinusoid over the whole azimuth column. A static scatterer d rows away adds to
O - R a term whose phase turns by d/PRF cycles per pair, and the linear focus reads that as depth
z = s·d/(PRF·dt), with dt = T/B = 0.000204972 s per Hz and s = lambda·r·sin(theta)/(2·v_perp) = 2.17681 m·s at the
central look. On X50 that is 0.1003 m of depth per row, 1.53 m per metre to the side.
For every position x of a line, I(x, d) is the sum over the 32 range columns of the fine patch of |s(n0+d)|² + |s(n0-d)|²,
smoothed along d over PRF/W rows. The tomogram T(x, z) is compared with I(x, z/(0.1003·κ)) by Spearman correlation over
the cells with z ≥ 8 m, for κ from 0.5 to 2.0. Control: the brightness taken 200 range columns away.

**Planted row (A2, A2-bis).** Take the SLC strip that covers the line. For every range column put 1 point at the azimuth
row of the line in that column plus d rows, unit amplitude, random phase per column (seed 7). Band-limit the added rows
along azimuth to the useful band of the scene (|f| ≤ 0.373 cycles per sample), scale them so that the mean peak amplitude
is F times the rms amplitude of the strip, add them to the SLC, then run the bank, the tracking and the fit as usual.
The band is expected at z = 0.1003·d metres.
2 things to know before choosing d:
- the weight of the term is |sin(π·1773·d/PRF)|, zero every 59.73 rows. Multiples of 59.73 give no direct band;
- our vectors have the mean of 2 flanks at ±40 rows subtracted, and the flanks see the same reflector at d-40 and d+40
  rows, so copies of the band appear about 4 m above and below.
These numbers hold for the X50 geometry and a 1,772.85 Hz mask. On another scene PRF, dt, s and the mask width change.

## What the test does not say
The tracker is not linear, so the 0.1003 m per row is a nominal scale and the peak moves by 2 to 3 m with the flanks and
the coarse patch. The correlation of A1 is 0.25 to 0.32: brightness to the side accounts for part of the map. It is our
replica on 1 public scene. X33 and X13 are not public. It does not show that Seyfzadeh's bands come from reflectors to
the side.

## Glossary of the Italian names

| Italian | English |
|---|---|
| banco | filter bank (the K pairs) |
| coppia | pair (R and O) |
| finestra | window of W consecutive pairs |
| filtri | gates |
| fuoco, focalizzazione | depth focusing |
| lineare | linear focus |
| quota, profondità | depth |
| riga, righe | azimuth row(s) |
| colonna | range column |
| riquadro | patch (tracking) or box (target) |
| linea | line of positions |
| osiride L1, L2, L3 | the 3 levels of the Osiris Shaft |
| piana, piana sud | open ground, open ground south (controls) |
| reale, rumore, mescolato | real data, noise with the moduli kept, shuffled pairs |
| intera, prima, seconda | whole band, first spectral half, second spectral half |
| fianchi | flanks (the 2 side patches subtracted from the vectors) |
| riflettore | reflector |
| bersagli finti | decoy targets |
| pianta, segnale piantato | planted signal (the test ellipse) |
| celle accese | lit cells |
| regolazione primaria | primary setting |
| esito, esiti | outcome, results |
| previsione avverata / non avverata | prediction came true / did not |
| sigillo | seal |
| senza | without (the reflector) |

Pietro Canini, info@accadradinuovo.com
