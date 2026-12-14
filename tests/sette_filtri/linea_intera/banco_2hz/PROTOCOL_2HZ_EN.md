# Bank with a cut of 2 Hz and a step of 1 Hz on the line GCF5 to GCF6 (4 December 2026)

English translation of `PROTOCOLLO.md`. The hashed file is the Italian one (`SIGILLO.txt`), written and sealed before the 2 Hz tracking was launched. It answers Seyfzadeh's request under the video (comment of 3 December 2026, 22.28 UTC, edited at 22.54), to redo the same image of 3 December changing only the bank, "cut at 2 Hz and move 1 Hz", that is pairs overlapping by 50 percent, with the gates open.

## What changes, and only this
On 3 December pair number i was (look i, look i+1), a cut of 1 Hz between the 2 masks and a step of 1 Hz. Today pair i is (look i, look i+2), a cut of 2 Hz and a step of 1 Hz. The looks are the same 3,361 (rectangular masks of 1,772.85 Hz, 1 per Hz, no deramp), so the pairs become 3,359. My reading of his words, "cut" is the distance between the 2 masks of a pair, "leap" is the move from one pair to the next.

Everything else stays. ICEYE X50 scene, line GCF5 to GCF6 with its 149 positions, registration 128x128 then 24x32, flanks F1 (2 parallels at 5 m, geometric median) for the figure, window 1,990, 2 components, gates open (for each cell the highest score over the windows), linear wavenumbers of 3 December (the step between pairs does not change, and the half pair of difference is a constant that only rotates the basis of the fit).

Code, `traccia_gap.py`. Check done before the seal, with a cut of 1 Hz it gives back the tracking of 3 December on pairs 1000 to 1111 with a largest difference of 9e-16 pixels.

## Runs
Cut of 2 Hz, K = 3360 looks, 28 processes. His line on the central bank, control C1 (138 m north) on the central bank, his line at minus 19,750 Hz, his line at plus 19,750 Hz.

## What I read
1. Sum. For each position, the Pearson correlation along the pairs between the 2 Hz shift y2(i) and the sum y1(i)+y1(i+1) of the 3 December shifts (central patch, azimuth and range separately, raw pixels). I report median, minimum and maximum.
2. New map against the 3 December map (central bank, F1, window 1,990, gates open). Spearman over all cells from 0 to 100 m, from 8 to 100 m, and on the maps ranked per depth. The same for C1 and for the 2 slices.
3. New map against his X50 figure of 25 November read back from its colours, from 8 to 100 m, with the shifts along the line (same function as on 3 December, which gave 0.60).
4. The 4 statistics of the outline (`sagome.tutte`, outlines A, B, C) on the new map, for the 3 banks, with flanks F1 and F3, next to the same numbers recomputed on the 3 December maps.
5. Figure. The same 4 panels of 3 December with the new map, same colour scale as on 3 December, plus a figure with the 3 December map next to the new one.

## Prediction, written before
If the shift that the registration measures adds up from one pair to the next, the 2 Hz series is the sum of 2 neighbouring terms of the 1 Hz series. The oscillations the fit looks for have periods of tens or hundreds of pairs, so the sum doubles them without changing their shape, and the score, which is normalised, stays almost the same. I predict a correlation in point 1 with a median above 0.9, a Spearman in point 2 above 0.9 on the central bank, and outcomes in point 4 equal to those of 3 December. If it goes differently I will write it.

## What this is not
It does not redo the reading rule sealed on 3 December on P131 (40 variants, controls to the north and noise). It does not try larger cuts (he mentioned 88 Hz) or different steps. It does not change the gates.
