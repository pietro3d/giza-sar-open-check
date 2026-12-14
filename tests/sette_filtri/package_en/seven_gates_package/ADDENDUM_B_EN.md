# Addendum B | After the first outcome of A2: why the band is not at 30.1 m, and the cross-check

*English translation, made on 2 December 2026. The sealed document is the Italian original `ADDENDUM_B.md`
(SHA-256 in `SIGILLO_ADDENDUM_B.sha256`, sealed at 2026-12-01T09:22:47Z). Where the two differ, the Italian text rules.*

Written on 1 December 2026 at about 10:30 local time (UTC time in the seal), after seeing A2 and the main test, before A1 and
A2-bis.

## What A2 gave (reflector at 300 rows, 19.7 m to the side)
The prediction of addendum A was: 1 band at 30.1 ± 3 m, at least 3 times the profile without the reflector already at
amplitude 10.
**It did not come true in that form.** At 30.1 m the profile has a minimum. The bands appear at 24 to 29 m (peak at 26 to 27 m)
and at 33 to 37 m (peak at 35 to 36 m), with a ratio of 1.35 at amplitude 10 and 2.1 to 2.7 at amplitude 30. An object on the
surface shows up as 2 bands at depth, but not where I had predicted.

## Proposed explanation (made AFTER seeing the data, so to be put to the test)
1. O - R does not weigh all reflectors the same way: the 2 swapped bins are 1,773 Hz apart, so the contribution of a reflector
   d rows away is 2·|sin(π·1773·d/PRF)|/PRF. It goes to zero every PRF/1773 = 59.73 rows. 300 rows = 5.02 x 59.73: I had planted
   the reflector almost exactly on a zero (weight 0.07 out of 1).
2. The mean of the 2 flanks, taken at ±40 rows, is subtracted from the vectors. The flanks see the same reflector at 260 and
   340 rows (weights 0.90 and 0.82), that is at 26.1 and 34.1 m: they are the 2 bands observed (the second is 1.5 m deeper than
   the calculation).

## A2-bis, cross-check with predictions fixed now
Same method as A2 (open ground line, row of reflectors parallel to the line, band-limited, K=3360, W=1990, b/a>0.10, Track 1,
P=1):
- **330 rows** (21.7 m to the side; direct weight 1.00; expected depth 0.1003·330 = 33.1 m), amplitudes 10 and 30.
  Prediction: at amplitude 30 the peak of the mean profile (z ≥ 8 m) falls at 33.1 ± 2 m, and the mean within 33.1 ± 1.5 m is
  at least 2 times the one without the reflector. At amplitude 10 the mean in the same band is at least 1.3 times.
- **927 rows** (60.8 m to the side; weight 1.00; expected depth 93.0 m), amplitude 30.
  Prediction: peak of the profile at 93.0 ± 2 m, mean within 93.0 ± 1.5 m at least 2 times the one without the reflector.
If the bands fall elsewhere, the explanation in points 1 and 2 is wrong and only the fact of A2 remains.

## Related exploratory analysis (not preregistered, declared as such)
If point 1 is right, in a uniform scene the mean depth profile is modulated with a period of s/(1772.85·dt) = 5.99 m. We look
at the spectral peak of the mean profiles at W=1990 and 2300 over all the series.

## Note on A1
The control "200 columns further away" is taken towards near range (-200): at +200 the open ground lines fall outside the part
of the scene we have on disk.
