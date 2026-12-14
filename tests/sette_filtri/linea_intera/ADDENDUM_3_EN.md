# Addendum 3 to the test on the line GCF5-GCF6. The bank at minus 19,750 Hz on the control lines (3 December 2026, evening)

Translation of `44_linea_manu_20261203/ADDENDUM_3_FETTA_MENO.md`. The Italian file is the hashed one (`SIGILLO_3.sha256`, 20:21:08 UTC).

Written after seeing the results of the test and the reports of the 2 reviewers, and before launching the computation described here.
This file, the 2 new programs and the reference file are sealed in `SIGILLO_3.sha256` before the tracking.

## 1. Why
In the bank at minus 19,750 Hz, with flanks F3 (ours of 1 December), window 1,990 and the gates open, shape A on the true line passes the depth statistic. No shift of 230 does as well or better, the 3 levels are at 0.748, 0.698 and 0.671, and the result stays with the side brightness taken out. In that bank 12 variants of 40 recognize the shape. In the central bank 1, in the one at plus 19,750 Hz none.
It is the datum most in favour of Seyfzadeh's reading in the whole test, and I cannot explain it. Both reviewers point to it as the point the test leaves open.
On the control lines and on noise that bank was never computed. So I do not know whether that result belongs to the place of the shaft or to that bank.

## 2. What I compute
3 new trackings at K = 3,360 on the bank centred at minus 19,750 Hz, with the sealed code of the test. `prog/traccia_controlli_fetta.py` calls `prog/traccia_linea.py` without changing it and only adds the 3 names.
- Control line C2, 85 m north.
- Control line C1, 138 m north.
- Noise with the same moduli on the true line, seed 4, the same as in the test.

Then the 40 open-gate maps of each (5 flank layouts, 2 choices of components, 4 windows), with `analisi.lavoro_mappa` unchanged.

## 3. What I measure
Program `prog/addendum_fetta.py`. Shape A at the same positions and depths as on the true line.
- **J**, the measure that decides. It is the number of the 40 variants in which shape A, at the fixed position, passes the depth statistic (fewer than 2.5% of the shifts, that is at most 5 of 230) with all 3 levels at 0.60 or more. The 0.60 cutoff is the one already used for the patches in the sealed prediction.
- **Where it fires along the line.** At how many starting positions of 137 the depth statistic fires when the shape is moved along the line, with F1 and with F3.
- The variant F3 with 2 components and W = 1,990 in detail. Depth, depth with free position, the 3 levels, depth on the residual with the side brightness taken out, position along the line out of 125.
- How many of the 40 variants recognize shape A with the rule of the protocol, and the correlation with the side brightness.

## 4. Reference, computed first with the same program on the 6 series I already have
File `esiti/ADDENDUM_3_RIFERIMENTO_K3360.json`, sealed with this one.

| Series | J of 40 | Recognize A | Fires along the line, F1 and F3 of 137 |
|---|---|---|---|
| True line, minus 19,750 Hz | 6, all with F3 | 12 | 12 and 19 |
| True line, central bank | 0 | 1 | 3 and 8 |
| True line, plus 19,750 Hz | 0 | 0 | 14 and 16 |
| C1, central bank | 0 | 0 | 5 and 11 |
| C2, central bank | 0 | 9 | 1 and 0 |
| Noise, central bank | 0 | 0 | 9 and 3 |

Along the line the statistic fires in stretches in almost all the maps. With F3 in the 6 series it fires at 57 starts of 822, 7%. At the fixed position J is different from 0 in 1 series of 6.

## 5. Reading rule, fixed now
I look at the 2 control lines. The noise I report separately.
- **It repeats on the controls.** J is at least 1 on C1 or on C2. Then that bank gives the same 3-level pattern also where I know of no shaft, and the result of the true line in that bank does not single out the shaft.
- **It does not repeat, and the bank does not fire along the line either.** J is 0 on both, and with F3 the statistic fires at no more than 5 starts of 137 on both. Then the result of the true line in that bank stays unexplained, and I write it as a datum in favour of his reading.
- **It does not repeat at the fixed position, but the bank fires in stretches.** J is 0 on both, and with F3 the statistic fires at 10 or more starts of 137 on at least 1 of the 2. Then the result of the true line is compatible with 1 of those stretches having fallen on the shaft, and I write it with the fraction of starts at which it fires.
- **In between** in the other cases. I report the numbers and do not conclude.

## 6. What I expect
J equal to 0 on both control lines, because at a fixed position the statistic fires at about 1 start in 10. And with F3 at least 10 starts of 137 on at least 1 of the 2 lines, because on the true line the 2 side banks fire at 16 and 19 starts and the central one at 8. So I expect the third outcome. On noise J equal to 0.

## 7. Limits
- It is a check decided after seeing the data. It says something only about this bank and these 2 lines.
- 2 control lines with 1 fixed position each are few. If the bank fires at 1 start in 10, J stays 0 on both in about 8 cases of 10 even when the result of the true line is chance. That is why where it fires along the line counts too.
- C1 and C2 are mine, I do not know his control line. Under C2 I do not know whether there is a void.
- The cutoffs of 5 and 10 starts I chose looking at the reference above.
- The bank at plus 19,750 Hz on the controls I do not compute.
