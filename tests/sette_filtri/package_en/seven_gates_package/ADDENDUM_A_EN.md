# Addendum A to the protocol | The reflector-to-the-side hypothesis

*English translation, made on 2 December 2026. The sealed document is the Italian original `ADDENDUM_A.md`
(SHA-256 in `SIGILLO_ADDENDUM_A.sha256`, sealed at 2026-12-01T08:48:30Z). Where the two differ, the Italian text rules.*

Written on 1 December 2026 after the end of the tracking and BEFORE running any fit on the 3,360 pairs (the seal of the
protocol is intact, no map exists yet). It comes from a calculation made while checking the consistency between the long bank
and the short bank.

## The calculation
In the bank described in public, image O is image R with 1 bin of 1 Hz removed at the low edge of the mask and 1 added at the
high edge (R-O = 1 Hz). So O - R, on the patch, is the sum of only 2 sinusoids along azimuth:
(1/PRF)·[X(b)·exp(2πi·b·n/PRF) - X(a)·exp(2πi·a·n/PRF)], where X(f) is the transform of the WHOLE azimuth column (76,182 rows,
about 5 km) at frequency f. A 1 Hz bin is not local: every reflector of the column enters it with the same weight.
The shift measured between R and O is, to first order, a linear function of O - R. For a reflector at row m, seen from a patch
at row n0, X(f) is A·exp(-2πi·f·m/PRF): going from one pair to the next (f grows by 1 Hz) its phase turns by 2π·(n0-m)/PRF.
The series of vectors q(k) therefore contains a sinusoid with (n0-m)/PRF cycles per pair.
The fit looks precisely for sinusoids in k and calls their frequency "depth": with the linear focus, depth z corresponds to
z·dt/s cycles per pair (dt = T/B = 0.000204972 s per Hz, s = 2.17681 m·s). Setting them equal:

    z = s·Δn / (PRF·dt) = 0.1003 m per row of distance in azimuth   (PRF = 105,899.339 Hz)

With rows of 0.0656 m: **z = about 1.53 times the azimuth distance between the patch and the reflector.**
If the calculation is right, the "depth" axis of the tomogram is the azimuth distance from the strong reflectors of the same
range column, and a band at constant depth along a line is an alignment of reflectors (a wall, an edge) parallel to the line.
With rectangular masks the sidelobes do not die down, and that is why the rectangular bank lights more cells than Hamming
(27 November: 65% against 13%).
Limit of the calculation: the coupling between the sinusoid and the local image changes slowly with k (image R is renewed in
about 1,773 pairs), so the line is broadened; the sign of Δn cannot be told.

## Test A1, on the real data (no new tracking)
For the 5 real lines (L1, L2, L3, open ground, open ground south) and W = 1300 and 1990: map T(x, z) at P=1, b/a>0.10, Track 1,
sector whole, S open, mode open. Expected brightness: I(x, Δn) = sum, over the 32 range columns of the fine patch, of
|s(n0+Δn)|² + |s(n0-Δn)|², smoothed along Δn over PRF/W rows. T(x, z) is compared with I(x, z/(0.1003·κ)) by Spearman
correlation over the cells with z ≥ 8 m, line by line, for κ from 0.5 to 2.0 in steps of 0.1. Control: the same thing with the
brightness taken 200 range columns further away.
**Prediction:** the mean correlation over the 5 lines peaks for κ between 0.9 and 1.1, at κ=1 it exceeds 0.2, and with the
shifted control it stays under half of that value. If the peak falls elsewhere or the correlation is under 0.1 the hypothesis
is refuted.

## Test A2, reflector planted on the surface
In the SLC strip of the open ground line ("piana") a row of point reflectors is added, parallel to the line, 300 azimuth rows
away (19.7 m), over all the columns of the strip, with a random phase per column (seed 7) and amplitude equal to 3, 10 and 30
times the rms amplitude of the strip; the added row is band-limited like the scene (|f| ≤ 0.373·PRF). The K=3360 tracking of
the open ground line is redone, and the fit at W=1990 (b/a>0.10, Track 1, P=1 and P=8).
**Prediction:** a band appears at 30.1 m of "depth" (0.1003·300), within ±3 m, at all positions; the mean profile at that depth
is at least 3 times that of the open ground without the reflector already at amplitude 10. If the band does not appear or
appears at another depth the hypothesis is refuted.

## What it would change
If A1 and A2 confirm, the comparison with the controls (shaft, open ground, noise) has an explanation: every scene with
scattered reflectors lights cells at all depths, and the gates choose among sidelobes. It would not prove that there are no
voids under Giza: it would prove that this bank, as it is described, does not measure depth.
