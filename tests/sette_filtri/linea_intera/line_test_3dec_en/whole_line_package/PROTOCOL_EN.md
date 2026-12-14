# Test on Seyfzadeh's GCF5-GCF6 line with the gates open (3 December 2026)

English translation of `PROTOCOLLO.md`. The Italian file is the one that was hashed before the run (`SIGILLO_1.sha256`, 2026-12-03 18:02:12 UTC). If the 2 differ, the Italian one counts.

Written and sealed before computing anything on his 149 positions and on the control lines.
Hashes and time in `SIGILLO_1.sha256` and `SIGILLO_1_UTC.txt`.

## 1. What he asked
Message of 3 December 2026, 14:05 UTC (`../43_manu_20261203/manu_risposta_20261203_1405.txt`).
- Run the whole line as he did, to see whether the basic procedure gives a recognizable signal of the 3 upper levels of the Osiris Shaft, by shape, by position, by depth or by all 3.
- All gates open.
- He also uses a negative control line on the north limit of the Khufu quarry, the triangle between the causeway and the road that goes down to the Sphinx.
- Work only on 3 modules, that is registration, flank correction and depth focus.

## 2. What I already know and what I do not
- I have seen his X50 figure of 25 November (fig. 07, "Range Only, Native grid") and measured it on 26 November (`../35_risposta_seyfzadeh_20261126/ESITO.md`). There the column P131-143 is the brightest window of 13 positions between 0 and 35 m, and the 3-level shape does not depend on depth (88 depth shifts of 140 do as well or better).
- On 1 December I worked on 3 lines of my own parallel to range, which pass 3 to 11 m north of his, and on 2 control lines of my own. On those 5 lines the map follows the side brightness of the image with a Spearman correlation between 0.145 and 0.316 at window 1,990 (`../42_sette_filtri_20261201/esiti/TABELLE_A1.md`).
- On his 149 positions and on the 2 control lines of this test I have computed nothing. The code has been tried only on a dummy line, 3,300 azimuth pixels north of his, with 24 pairs, in a scratch folder.
- I have looked at the image amplitude to place the control line (`fig/slc_scelta_controllo.png`, `fig/slc_zoom_controllo.png`). The side brightness map along his line I have not computed yet. It is computed after this seal and sealed in turn before the tracking (section 9).
- I do not know K, window and flank layout of his X50 figure. I do not know the pixels of his control line.

## 3. Data and bank
- ICEYE X50, product 4806740, TIFF rows 12,800 to 14,335 (range) over all 76,182 columns (azimuth). Spacing 0.065632 m in azimuth and 0.09762 m in range.
- Primary bank K = 3,360 pairs, rectangular masks of 1,772.85 Hz, R and O 1 Hz apart, step 1 Hz, O reused as the next R, no deramp, bank centre at 0 Hz. These are the values he declared for Osiris scan 3. My choice.
- Secondary bank K = 295, window 175 (the values of his scan 1).
- Complex registration on 128 x 128 at a step of 0.01 pixel, then on the 24 x 32 core at a step of 0.0001. It is the code of 1 December, imported unchanged (`prog/traccia_linea.py` imports `bordi`, `spettro_1hz`, `blocco` from `../42_sette_filtri_20261201/traccia.py`).

## 4. Positions
- 149 positions, P0 to P148, 1 per metre starting from GCF5. Pixel = his pixels of the 2 ends interpolated on a straight line and rounded. GCF5 azimuth 40,164 and range 14,140, GCF6 azimuth 40,359 and range 13,381, length 147.685 m.
- Our own projection of the same points (ellipsoidal heights 75.855 and 61.905 m, interpolated) falls within 0.18 pixel in azimuth and 0.48 in range of his (`prog/geometria.py`).
- Control line C1 = the same line shifted 2,100 azimuth pixels north (138 m), between the road and the rim of the quarry. It is my reading of his description, I do not have his pixels.
- Control line C2 = the same line shifted 1,300 azimuth pixels north (85 m), on open ground inside the triangle.
- All 487 patches of each line lie inside the strip I hold locally.

## 5. Flank correction
The raw displacements of all patches are saved and the corrections are applied afterwards, so every variant starts from the same data.
- **F1, primary.** His layout as he described it to Dan for X50. 10 patches of 128 x 128 per side on 2 parallels to the line at 5 m on the ground (76 azimuth pixels and 2 to 3 of range), spread from P0 to P148. For each pair the geometric median of the 10 vectors of each side, then the mean of the 2 sides. 1 vector C(k) per pair, subtracted from all positions. Then the conversion to metres.
- F1m. As F1 with the arithmetic mean of the 10 vectors instead of the geometric median (he writes "geometrically averaged" and "geometric mean", the geometric median is what the replica of v1.9 used).
- F2. As F1 with the 2 parallels at 42 azimuth pixels.
- F3. Ours of 1 December. Flanks at 40 azimuth pixels for each position, geometric median of 3 neighbouring positions per side, mean of the 2 sides.
- F0. No correction.

## 6. Focus and map
- Linear focus, kz(k) = minus 2 pi k dt / s, with k counted from the centre of the bank, dt = T/B, s = lambda r sin theta / (2 v perp) at the central look, lambda 0.0807 m. On his line 1 azimuth pixel is worth 0.1003 m of depth. It is our focus, cumulative from the centre of the bank. His is incremental and I do not have the formula with the numbers.
- Fit with cosine and sine without intercept on the 2 components, adjusted R squared (n = 2W, p = 4), on every window of W consecutive pairs. Depths from 0.25 to 149.75 m in steps of 0.5.
- Primary window W = 1,990 (scan 3, my choice). Sensitivity at 1,300, 2,500 and 3,360.
- **Open-gate map** = for each position and depth, the highest score over all windows, with zero as the minimum. No threshold on the ratio b/a, persistence 1, neighbours 1, free start, free modes, the whole bank.
- Variants. Threshold b/a above 0.10 (his minimum). Only the range component (his X50 figure is "range only").
- **Normalised map** = each cell becomes its percentile rank among the 149 positions at the same depth. It removes the bands that run along the whole line and makes depths comparable. The statistics of the shape are computed on the normalised map. The version without normalisation goes into sensitivity.

## 7. The 2 readings and how they are measured
### 7.1 His reading. The 3 levels of the shaft can be recognized
Shape A, primary, as he drew it on the X50 figure. Level 1 from P137 to P143 between 5.3 and 8.2 m. Level 2 from P134 to P143 between 19.3 and 22.1 m. Level 3 from P131 to P143 between 28.2 and 33.5 m.
Shape B, as drawn on the X33 figures (9.4-11.9, 23.2-26.0, 32.4-34.7 m). Shape C, the model with depths from the floor of the passage (6.97-9.62, 20.75-23.55, 29.77-34.27 m, level 2 up to P144, level 3 up to P142). B and C in sensitivity.

Value of the shape = mean of the 3 level means. It is compared with the same shape shifted.
- **Depth** (primary). The shape in its place against the same shape shifted only in depth, from 5 m up to 115 m down in steps of 0.5 m, excluding shifts under 3 m. 230 comparisons.
- **Depth with free position** (primary). He writes that the position over the void counts less than shape and depths. So the maximum along the line of the shape at the right depths (137 positions) against the maximum along the line at the shifted depths. 230 comparisons.
- Position. The column P131-143 between 0 and 35 m against the other 136 windows of 13 positions.
- 2 dimensions. The shape in its place against all shifts in position and depth that are not close (32,885).

Recognized = fewer than 2.5% of the comparisons do as well or better, in at least 1 of the 2 primary statistics. With 2 statistics the risk of a false recognition is around 5%. On 200 smoothed random maps the criterion recognized 16. A shape planted at 3 standard deviations is recognized 30 times of 30 in its place and 28 of 30 when moved by 20 positions.

### 7.2 My reading. The map is the image of the reflectors beside the line
Side brightness L = for each position and depth z, the image power over the 32 range columns of the core, at z / 0.1003 azimuth pixels from the position, summed over the 2 sides and smoothed over PRF / W pixels. It is the function of test A1 of 1 December (`prova_A.luminosita`), imported unchanged. It depends only on the image amplitude.
- **Correlation** (primary). Spearman between the open-gate map and L over the cells from 8 m down, with scale kappa = 1. It is compared with the same correlation after sliding L along the line by at least 8 positions (134 shifts) and with L taken 200 and 400 range columns nearer.
- Scale. The same correlation with kappa from 0.5 to 2.0. If the map is the side image the maximum falls at kappa between 0.9 and 1.1.
- Confirmed = fewer than 5% of the shifts do as well or better and the maximum falls between 0.9 and 1.1.

### 7.3 If both hold
- The shape is also measured on L alone (what side brightness predicts for the 3 levels) and on the residual, that is the normalised map minus the part that the least-squares line attributes to normalised L.

## 8. Controls
- Shuffled pairs (seed 1901) and noise with preserved moduli (seed 4) on the true line. The 2 halves of the spectrum (centres at plus and minus 19,750 Hz). The 2 control lines C1 and C2 with the shape at the same positions and depths.
- Comparison with his figure 07 read back from its colours (148 positions, 0 to 100 m). Spearman between our map and his, and between his and L with kappa from 0.5 to 2.0, with the same shifts. This comparison is not blind because I know his figure.
- Exploratory, decides nothing. The shape with its depths multiplied by a factor from 0.5 to 2.0, to see whether a focus with another scale would make it appear.

## 9. Order of the steps
1. Seal 1 on this file and on the code (now).
2. `analisi.py L` computes the side brightness on the 3 lines. I write `PREVISIONE_L.md` with what L predicts for the shape and for the lit areas. Seal 2 on the L file and on the prediction.
3. Tracking. K = 3,360 on the true line (real, noise, 2 halves), on C1 and on C2. K = 295 on the true line (real, noise), on C1 and on C2.
4. `analisi.py mappe`, `analisi.py statistiche`, figures (colour scale from percentiles 2 and 99.5 of the map of the true line, the same for the controls).
5. Adversarial reviewer, then independent review, then the draft of the reply.

## 10. Reading rule, fixed now
Deciding map = true line, flanks F1, 2 components, W = 1,990, open gates, normalised, shape A.
1. **The 3 levels are recognized** if the shape is recognized (7.1).
2. **The procedure does not produce them** if the same statistic is not recognized on the shuffled pairs and on the noise, and in the 2 halves of the spectrum fewer than 20% of the comparisons do as well or better.
3. **They do not come from the side reflectors** if the same statistic stays recognized on the residual and is not recognized on L alone.

Possible outcomes and how I write them.
- 1, 2 and 3 true. On his line the 3 levels are seen and side brightness does not explain them. I write it so, and it is a result against my reading on this line.
- 1 and 2 true, 3 false. They are seen, and the image amplitude alone predicts them too.
- 1 true, 2 false. The shape also comes out without signal or does not repeat in the 2 halves.
- 1 false. With the gates open the 3 levels are not recognized, neither in their place nor elsewhere along the line.
In every case I report separately the outcome of 7.2 and the numbers of the control lines. A shape recognized on C1 or on C2 counts as a false recognition of the criterion.

Everything else is sensitivity and is reported in full, whatever it says. Flanks F1m, F2, F3, F0. Range only. W 1,300, 2,500, 3,360. Threshold b/a 0.10. Without normalisation. Shapes B and C. K = 295 with W = 175.

## 11. What I expect
- Correlation with side brightness at kappa 1 between 0.10 and 0.40, with fewer than 5% of the shifts as good or better and the maximum between 0.9 and 1.1.
- Shape A not recognized in either of the 2 primary statistics.
- On the column P131-143 I make no prediction before having seen L. I write it in step 2.

## 12. Limits
- The flank layout on his line is not public. F1 is my reading of what he wrote to Dan.
- The focus is ours. If his has another form, and not only another scale, this test does not reproduce it.
- K and window of his X50 figure he has not given.
- C1 is my reading of his control line.
- His figure 07 is read from its colours.
- A negative outcome on this line says that our replica does not show the 3 levels where he drew them. It does not say that there is nothing below.
