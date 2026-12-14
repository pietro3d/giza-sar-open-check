# Protocol | ICEYE X50, long bank K=3360 and Seyfzadeh's 7 gates

*English translation, made on 2 December 2026. The sealed document is the Italian original `PROTOCOLLO.md`
(SHA-256 in `SIGILLO.sha256`, sealed at 2026-12-01T08:12:43Z). Where the two differ, the Italian text rules. Paths that point
outside this package are left as they are in the original or described in words.*

Written on 1 December 2026 before running any fit on the 3,360 pairs. The tracking (the measurement of the shifts) started while
I was writing: it contains no choices beyond the bank described below, and none of its results had been looked at.

## Why this test
On 30 November 2026 Seyfzadeh listed in public the 7 gates he applies before the depth focusing and invited us to try them over
a range of values: window length W, mode M, b/a ratio, same start S, Track T, sub-aperture sector, support from neighbouring
pixels P (his reply of 30 November under the video SjJTRVgr9Mw). His public definitions are in `seyfzadeh_sui_filtri.txt`
(his replies to Dan, @coder-au, under the same video) and in a private email of 27 November.

Our test of 27 November used K=295 pairs at a 1 Hz step: the whole bank spans about 60 ms, and over that duration the model
completes 1 full cycle only below 36 m (10,620/W metres: 61 m at W=175). The 3 levels of the shaft (7 to 34 m) were all under
1 cycle. For Osiris Scan 2 and 3 Seyfzadeh states K=3360 at 1 Hz (about 0.69 s, 1 full cycle every 3.2 m over the whole bank).
This test uses that bank. It is the first time we run it with rectangular masks.

## Data and bank
- ICEYE X50, product 4806740 of 2 June 2025, same geometry, same lines and same positions as the test of 27 November
  (the rectangular-bank run of that day): 3 lines on levels L1, L2, L3 of the Osiris Shaft (65 positions 1 m apart), open
  ground ("piana") and open ground south ("piana sud") (61 positions).
- Bank: K=3360 pairs, rectangular masks 1,772.85 Hz wide, R-O 1 Hz, step 1 Hz, O reused as the next R, no deramp,
  exact azimuth DFT at 1 Hz (ZoomFFT), centre at 0 Hz. With an even K the look centres are integers and every mask holds
  1,773 bins (1,772 with K=295). Complex registration 128x128 then 24x32 with a step of 0.0001 pixel, subtraction of the
  flanks and conversion to metres: code of 27 November, unchanged (`replica/`). `traccia.py` splits the pairs into parallel
  blocks; on K=295 it gives back the q vectors of the 27 November archive exactly (checked before writing this protocol).
- Series: real shaft (L1, L2, L3), the same lines with the pairs shuffled (seed 1901), noise with the spectral moduli kept
  (seed 4), 2 real spectral halves (banks centred at +19,750 and -19,750 Hz), real open ground and open ground south.
- Main focus `lineare` (linear: step T/B, s at the central look), lambda = 0.0807 m, depth 0.25 to 149.75 m in steps of 0.5 m.
  Sensitivity with `per_look` only at the primary setting.

## The fit and the 7 gates, as we translated them
Fit of 27 November: for every position, depth z and window of W consecutive pairs, regression of the vectors (azimuth, range)
on cos(kz·z) and sin(kz·z) with no intercept; adjusted R² with n=2W and p=4; b/a is the ratio of the semi-axes of the ellipse
of the coefficients. `finestre_native.cpp` returns the score and b/a of every window; checked against `fuoco()` of 27 November
(largest difference 4e-9, same lit cells: 64.73% at K=295 W=175).

A window "qualifies" at a depth if adjusted R² > 0 and it passes the gates below. Where the public text does not fix the
definition, we say so.
1. **W**, window length: 1000, 1300, 1600, 1900, 1990, 2300. (1990 is the Osiris label in v1.9; 1900 the one of the western
   cemetery.)
2. **b/a** greater than: 0.10 (his stated minimum), 0.20, 0.30, 0.40, 0.50, 0.60.
3. **Sector**: the whole bank; only windows entirely inside the central 3/5 of the bank (his "central sector gate": "force
   windows to match to the central 3/5 of the K-bank"); only the others ("flanks"). Our choice: "inside" means the whole window
   between K/5 and 4K/5. With W=2300 no window fits and the central sector is empty.
4. **Track T**: the window must qualify for T consecutive starts at the same depth ("must be frame-shifted at least 9 times
   and each time still qualify at that mode", T=10). Values: 1 (off), 10, 50. Our choice: "same mode" = same depth cell.
5. **S**, shared start: open (support from the neighbours is judged on the cell, whatever the start) or same (the P neighbouring
   positions must qualify at the same start). This is the reading reported in a private email.
6. **P**: at least P contiguous positions lit at the same depth: 1, 3, 8.
7. **Mode M**: number of cycles the model completes in a window of W pairs at depth z (M = z·W·mean step of kz / 2π).
   Gates: open; M≥1; 1≤M≤6; 1≤M≤10. Our choice: in our fit depth is continuous, so M is a function of depth and W, and the
   gate is applied as a mask on the final map. At W=1990 one cycle is about 5.3 m: L1 sits at 1.3 to 1.8 cycles, L2 at 3.9
   to 4.4, L3 at 5.6 to 6.4.
Value of the cell: the highest score among the windows left ("top score takes all"), 0 if none is left.
Combinations: 6 W x 6 b/a x 3 sectors x 3 Track x 5 S/P pairs (open with P=1, 3, 8; same with P=3, 8) x 4 modes = 6,480.

**Primary setting** (the closest to what he stated for Osiris Scan 2 and 3): W=1990, b/a>0.10, Track 10, P=8, S open,
mode open, sector whole ("in the later experiments I tended to leave it open like the M-gate").

## Measures
- **Criteria of `valuta.py`** (the same as on 27 November), for every level, depth from the floor of the passage at 44.799 m
  (L1 6.97 to 9.62 m, L2 20.75 to 23.55 m, L3 29.77 to 34.27 m): contrast D = mean inside the box minus mean in the ring at
  2 to 8 m. The level is POSITIVE if D>0, it beats the shuffled pairs, it beats the noise, it beats all 24 local shifts (up
  to ±12 m), it beats open ground and open ground south, and it is positive and beats all the shifts in each of the 2 spectral
  halves. A single failure gives NEGATIVE. All the controls go through the same combination of gates as the target. At the
  primary setting the road datum is reported too.
- **Decoy targets**: the same 3 boxes moved in depth by +50, +70, +90 and +110 m (12 boxes), where no source places chambers.
  Same 7 criteria, same combinations. They measure how often the criteria give POSITIVE by chance when 6,480 settings are tried.
- **Lit cells** (%) on shaft L1, open ground and noise, at the primary setting and as b/a varies.
- **Planted signal** (positive control, on the method's own model): to the real vectors of line L2, at the positions of the L2
  box, an ellipse is added, q = A·(cos φ·u + 0.5·sin φ·v), φ = kz·z0, z0 = 62.15 m from the floor (the centre of the decoy
  target L2 +40 m, that is the box 60.75 to 63.55 m), u at 30° from azimuth, v perpendicular. A = 0.25, 0.5, 1 and 2 times the
  rms of the modulus of the vectors of the line. The same signal goes into the 2 spectral halves, not into the noise nor into
  the open ground lines. The box 60.75 to 63.55 m is evaluated with the 7 criteria at W=1990 and W=1300, for all the other
  combinations. It says how strong a true oscillation would have to be to pass.

## Predictions, fixed before the computation
1. At the primary setting none of the 3 levels is POSITIVE (as in the Hamming K=3360 W=1990 and rectangular K=295 tests).
2. Over the 6,480 combinations some isolated POSITIVES will appear, but the true levels will not have more than the decoys.
3. With the same gates the percentage of lit cells on shaft, open ground and noise will differ by less than 5 points.
4. On the planted signal we make no prediction.

## Reading rule, fixed beforehand
"The shaft stands out" if at least one of these 2 holds:
(a) at the primary setting at least 2 levels out of 3 are POSITIVE;
(b) there is at least one combination where all 3 levels are POSITIVE and at most 1 of the 12 decoys is, AND the fraction
    of POSITIVE outcomes on the true levels (over all the combinations) is at least 3 times that on the decoys.
Otherwise "it does not stand out". An isolated POSITIVE among 6,480 combinations does not count as confirmation.
If the planted signal does not pass even at A=2, the test has no power and the negative outcome says nothing: it has to be
written that way.

## What this test cannot say
It is not Seyfzadeh's code: the gates are our translation of his sentences. It does not use X33 or X13, which are not public.
The depth scale is his (lambda = 0.0807 m) and we have not verified it. A negative outcome holds for this scene, this bank and
these definitions.
