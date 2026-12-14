# Centred bank K=1700, W=1300, on the line GCF5 to GCF6: Seyfzadeh's test redone, result (6 December 2026)

Protocol and predictions are in `PROTOCOLLO.md` (Italian, the hashed file), sealed at 2026-12-06T13:39:33Z before any tracking or map of this test (`SIGILLO.txt`). Code in `prog/`
(`tabelle_k1700.py` and `figure_k1700.py` were written after the seal and change no definition). Every table number comes from `esiti/LETTURE_k1700.json`.
Our replica, on X50, with our single-layer focus, flanks F1 (parallels at 5 m, my reading) and F3 (mine of 1 December).

## In short
1. **The centred K=1700 bank with a 1,772.85 Hz mask holds the same pairs as the 4 December bank** (pairs 830 to 2528 of the 4 December bank): largest difference 1.4e-13 pixels over 4 series.
   The difference from 4 December comes from W=1300, the choice of pairs and the gates, not from the tracking.
2. **We do not find the complex at P140 as he shows it.** With b/a 0.3, Track 1, F1, at P=10 the stretch P131-143 from 0 to 35 m is the 87th of 137 windows by mass (86 others do as well),
   at P=5 the 82nd. The 3 December position rule does not recognise it (91 and 84 of 136; limit 6). Our P=10 map against his figure (his depth plus 2.5 m): Spearman 0.02,
   52 of 134 shifts do as well, and of his lit cells we light 16% against 14% by chance. The complex touching P134-146 in our P=10 map is at 1.75-4.25 m of ours (72 cells; with 1,701 pairs at 6.75-8.75 m, 68 cells), at P=5 at P127-148 and 1.25-10.75 m (294 cells). His is at 7.75-20.25 m in his 2-layer depth, about 2.5 m more in ours (an assumption, see the limits). His brightest point (P29) lies inside his second component by mass, not the first (P127-147).
3. **Controls.** On the same map (b/a 0.3, P=10, F1) the mass of the stretch P131-143 on his line is matched or exceeded by 31 windows of C1, 76 of the noise with the moduli kept,
   13 and 25 of the 2 slices. With F3 at P=10 no lit cell is left between 0 and 35 m. Between 0 and 100 m his line has 1 component only, 22 cells at P130-140 and 61 m (outside his figure, which stops at 50 m); C1 has 2 components, the larger at P63-72 and 91 m. Our P=10 map does not have the stretch as its maximum (the best window starts at P61, mass 1.247 against 0.235).
4. **The depth rule passes on the open map.** On the open map (W=1300, F1) outline A passes: 4 of 230 (limit 5; on 3 and 4 December it was 57 and 63 at W 1990, the 3 December bank at W 1300 gave 50). With F3, 5 of 230. With the
   1,700 Hz mask (1,701 bins, variant B) it gives 8 of 230 on the open map and does not pass; it passes with the gates, 1 of 230 at P=5 and 0 of 230 at P=10, and it does not pass on C1 with the same mask (21 and 45 of 230). It does not pass on the gated maps of the
   1,772.85 Hz bank (72 and 29 of 230) nor on C1 (140 and 142). On the noise with the moduli kept it misses by 1 on the open map (6 of 230) and at P=5 gives 12 (6 on the raw map); the slice at plus 19,750 Hz at P=10 gives 6 of 230.
5. **After the seal: we do find his brightest point (P29, 29.75 m) in the central bank**, at the same window 9 times C1 and almost 6 times the noise (rank 3 of 136), not in the slices nor with the 1,700 Hz mask. But the noise has an equal block elsewhere (1.36 against 1.50) and on C1 the maximum of that band falls at P28. Section 10.
6. **Side brightness.** The open map follows the side brightness predicted from amplitude (Spearman 0.18, 0 of 134 shifts as high, F1); with the gates at P=10 it drops to 0.05 (5 of 134). On the noise it is minus 0.04.

## The hashed predictions
| n | prediction | outcome |
|---|---|---|
| 1 | tracking equal to pairs 830-2528 of 4 December, below 1e-9 pixel | held (largest 1.4e-13) |
| 2 | Spearman with the 4 December map between 0.55 and 0.90 (F1) and 0.55 and 0.95 (F3); with the 25 November figure between 0.40 and 0.65 and 0 of 133 shifts | held for the maps (0.63 and 0.67); **missed by 0.01 for the 25 November figure** (0.39, 0 of 133 held) |
| 3 | position rule not recognised at P=5 and P=10 with F1 | held (84 and 91 of 136; open map 55) |
| 4 | depth rule not recognised with F1, open and gated maps | **missed on the open map** (4 of 230); held on the gated maps (72 and 29) |
| 5 | a component touching P134-146 on his line, not on C1 at P=10, no component of 30 cells or more on noise and shuffled at P=10 | **missed in both control parts** (C1 at P=10 touches P134-146 with 30 cells, right on the limit, at 45.8-46.8 m; noise and shuffled have components of 282 and 105 cells elsewhere). Held only the part on his line (294 and 72 cells), which tells nothing apart |
| 6 | the stretch is not the maximum between line and controls | held (C1 31 windows, noise 76) |
| 7 | Spearman with his P=10 figure between 0.00 and 0.25 with at least 7 of 133 shifts as high, coverage below 0.5 | held (0.02; 52 of 134; 0.16) |
| 8 | variants B and C do not change the outcome of predictions 3 and 4 for F1 (the hashed text adds "B may change it": it contradicts itself, B is not judged) | C held on 3 and 4 (83 and 74 of 136; 5, 72 and 29 of 230). B holds 3 (31 and 50 of 136) and **changes the depth rule** (8, 1 and 0 of 230 against 4, 72 and 29) |

Note: the shifts for his figure are 134, not 133 as in the protocol (the sealed code uses `range(8, 142)`, the 133 was a writing error in the protocol).

## What this is not
As in the protocol, point 8. It does not redo the P131 rule with 40 variants. It does not reproduce his 2-layer focus (matched by hand with a 2.5 m shift in depth), nor his flanks, M, T, S.
The figure behind the link is at P=10, the text says P=5.
**Limits found by the reviewer.** (a) In his usage K is the number of pairs (K=50, 50 pairs) and the figure says 1,701: variant C is the closest to his reading; between the 2 readings only the depth of the component at P134-146 changes. (b) The depth conversion from 2 layers to 1 layer (plus 2.38 m with the boundary at 2 m of the figure, 2.86 m with the 2.4 m he gave on 1 December) holds only if our single layer equals his 3,124 m/s layer, which is not verified; with dz from minus 3 to plus 6 m the Spearman with his figure stays between minus 0.02 and 0.06. (c) The outcome depends on the mask width, which he did not state for this bank: with 1,700 Hz the depth rule passes with the gates. So "we do not find it" holds for our replica with the 1,772.85 Hz mask. It does not test the incidence angle: we have no data of our own on X33.


## 1. The tracking is that of 4 December

Largest difference in pixels between the K=1700 tracking and pairs 830-2528 of the 4 December tracking (K=3360), all vectors (centre, flanks). Scale: 1 pixel.

| series | pairs | largest difference |
|---|---|---|
| his line, central bank | 1699 | 5.5e-14 |
| control C1, 138 m north | 1699 | 5.2e-14 |
| his line, slice at minus 19,750 Hz | 1699 | 6.5e-14 |
| his line, slice at plus 19,750 Hz | 1699 | 1.4e-13 |

## 2. Open map (K=1700, W=1300) against the maps of 4 and 3 December

Spearman over all cells from 0 to 100 m, from 8 to 100 m, and on the maps ranked per depth. Comparison maps: 4 December (K=3360 bank at 2 Hz, W 1990), 3 December (1 Hz bank, K=3360, W 1990 and W 1300).

| series | flanks | against | 0-100 m | 8-100 m | ranked | score ratio |
|---|---|---|---|---|---|---|
| his line, central bank | parallels at 5 m | 4 Dec W1990 | 0.63 | 0.64 | 0.62 | 0.83 |
| his line, central bank | my flanks of 1 December | 4 Dec W1990 | 0.67 | 0.67 | 0.65 | 0.71 |
| control C1, 138 m north | parallels at 5 m | 4 Dec W1990 | 0.70 | 0.71 | 0.68 | 0.84 |
| control C1, 138 m north | my flanks of 1 December | 4 Dec W1990 | 0.66 | 0.67 | 0.64 | 0.73 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | 4 Dec W1990 | 0.70 | 0.71 | 0.69 | 0.81 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | 4 Dec W1990 | 0.68 | 0.70 | 0.67 | 0.79 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | 4 Dec W1990 | 0.69 | 0.70 | 0.68 | 0.92 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | 4 Dec W1990 | 0.63 | 0.64 | 0.63 | 0.91 |
| his line, central bank | parallels at 5 m | 3 Dec W1990 | 0.58 | 0.59 | 0.56 | 1.38 |
| his line, central bank | my flanks of 1 December | 3 Dec W1990 | 0.65 | 0.66 | 0.64 | 1.28 |
| control C1, 138 m north | parallels at 5 m | 3 Dec W1990 | 0.63 | 0.64 | 0.60 | 1.36 |
| control C1, 138 m north | my flanks of 1 December | 3 Dec W1990 | 0.64 | 0.64 | 0.62 | 1.38 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | 3 Dec W1990 | 0.63 | 0.65 | 0.62 | 1.37 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | 3 Dec W1990 | 0.67 | 0.68 | 0.65 | 1.40 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | 3 Dec W1990 | 0.66 | 0.67 | 0.65 | 1.46 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | 3 Dec W1990 | 0.61 | 0.62 | 0.60 | 1.48 |
| his line, central bank | parallels at 5 m | 3 Dec W1300 | 0.56 | 0.57 | 0.54 | 0.62 |
| his line, central bank | my flanks of 1 December | 3 Dec W1300 | 0.57 | 0.58 | 0.55 | 0.52 |
| control C1, 138 m north | parallels at 5 m | 3 Dec W1300 | 0.63 | 0.63 | 0.61 | 0.59 |
| control C1, 138 m north | my flanks of 1 December | 3 Dec W1300 | 0.61 | 0.61 | 0.59 | 0.50 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | 3 Dec W1300 | 0.60 | 0.60 | 0.59 | 0.51 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | 3 Dec W1300 | 0.62 | 0.63 | 0.61 | 0.54 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | 3 Dec W1300 | 0.61 | 0.62 | 0.60 | 0.61 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | 3 Dec W1300 | 0.60 | 0.60 | 0.59 | 0.63 |

## 3. Against Seyfzadeh's X50 figure of 25 November

Spearman from 8 to 100 m, central bank, and how many shifts along the line do as well.

| map | flanks | Spearman | shifts as high | best shift |
|---|---|---|---|---|
| K=1700, W=1300 | parallels at 5 m | 0.39 | 0 of 133 | 0.10 |
| 4 Dec, W1990 | parallels at 5 m | 0.59 | 0 of 133 | 0.12 |
| 3 Dec, W1300 | parallels at 5 m | 0.55 | 0 of 133 | 0.11 |
| K=1700, W=1300 | my flanks of 1 December | 0.21 | 0 of 133 | 0.14 |
| 4 Dec, W1990 | my flanks of 1 December | 0.36 | 0 of 133 | 0.15 |
| 3 Dec, W1300 | my flanks of 1 December | 0.38 | 0 of 133 | 0.13 |

## 4. The stretch P131-143 (and P134-146) along the line

Mass = sum of the scores in the 13-position window, from 0 to 35 m. Rank = how many of the other 136 windows do as well (0 = the best). Cells = lit cells in the window. Maps not ranked. The 3 December position rule is in table 5.

| series | flanks | map | mass P131-143 | rank P131-143 | cells | rank P134-146 | mass of the best | start of the best |
|---|---|---|---|---|---|---|---|---|
| his line, central bank | parallels at 5 m | open | 2.075 | 52 | 614 | 24 | 3.255 | 57 |
| his line, central bank | parallels at 5 m | b/a 0.3 P5 | 0.631 | 81 | 220 | 78 | 2.366 | 62 |
| his line, central bank | parallels at 5 m | b/a 0.3 P10 | 0.235 | 86 | 86 | 94 | 1.247 | 61 |
| his line, central bank | parallels at 5 m | b/a 0.3 Track10 P10 | 0.057 | 103 | 27 | 117 | 0.935 | 60 |
| his line, central bank | parallels at 5 m | b/a 0.1 P10 | 1.016 | 94 | 278 | 76 | 2.471 | 57 |
| his line, central bank | my flanks of 1 December | open | 2.980 | 26 | 517 | 23 | 3.769 | 58 |
| his line, central bank | my flanks of 1 December | b/a 0.3 P5 | 0.064 | 56 | 23 | 31 | 0.337 | 71 |
| his line, central bank | my flanks of 1 December | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, central bank | my flanks of 1 December | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, central bank | my flanks of 1 December | b/a 0.1 P10 | 0.151 | 96 | 29 | 86 | 1.137 | 27 |
| control C1, 138 m north | parallels at 5 m | open | 0.884 | 98 | 615 | 113 | 2.228 | 64 |
| control C1, 138 m north | parallels at 5 m | b/a 0.3 P5 | 0.275 | 89 | 166 | 108 | 1.087 | 42 |
| control C1, 138 m north | parallels at 5 m | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.898 | 41 |
| control C1, 138 m north | parallels at 5 m | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.843 | 41 |
| control C1, 138 m north | parallels at 5 m | b/a 0.1 P10 | 0.070 | 116 | 37 | 127 | 1.643 | 39 |
| control C1, 138 m north | my flanks of 1 December | open | 1.113 | 74 | 546 | 96 | 2.703 | 45 |
| control C1, 138 m north | my flanks of 1 December | b/a 0.3 P5 | 0.036 | 41 | 29 | 80 | 0.240 | 37 |
| control C1, 138 m north | my flanks of 1 December | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| control C1, 138 m north | my flanks of 1 December | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| control C1, 138 m north | my flanks of 1 December | b/a 0.1 P10 | 0.415 | 43 | 143 | 76 | 0.803 | 44 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | open | 1.612 | 71 | 482 | 118 | 2.844 | 29 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.3 P5 | 0.125 | 62 | 33 | 100 | 1.052 | 35 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.414 | 26 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.170 | 22 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.1 P10 | 0.569 | 47 | 150 | 86 | 1.847 | 35 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | open | 2.160 | 24 | 617 | 48 | 3.437 | 0 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.3 P5 | 0.034 | 45 | 31 | 45 | 0.200 | 54 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.1 P10 | 0.365 | 25 | 86 | 39 | 0.635 | 34 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | open | 2.663 | 18 | 820 | 25 | 3.706 | 1 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.3 P5 | 0.950 | 11 | 324 | 12 | 1.355 | 37 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.3 P10 | 0.348 | 13 | 95 | 15 | 0.588 | 37 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.3 Track10 P10 | 0.238 | 1 | 59 | 4 | 0.239 | 132 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.1 P10 | 1.660 | 18 | 524 | 17 | 2.374 | 36 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | open | 1.525 | 97 | 667 | 127 | 4.070 | 1 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.3 P5 | 0.116 | 57 | 66 | 71 | 0.948 | 33 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.697 | 32 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.553 | 32 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.1 P10 | 0.252 | 86 | 107 | 110 | 2.135 | 37 |
| his line, noise with the moduli kept | parallels at 5 m | open | 3.259 | 16 | 795 | 14 | 3.664 | 112 |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.3 P5 | 0.580 | 95 | 176 | 100 | 2.186 | 35 |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 1.684 | 35 |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 1.440 | 35 |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.1 P10 | 1.714 | 71 | 447 | 61 | 3.101 | 35 |
| his line, noise with the moduli kept | my flanks of 1 December | open | 2.426 | 73 | 770 | 75 | 3.903 | 55 |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.3 P5 | 0.009 | 108 | 8 | 136 | 0.278 | 49 |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.1 P10 | 0.010 | 131 | 8 | 134 | 1.942 | 52 |
| his line, pairs shuffled | parallels at 5 m | open | 0.749 | 33 | 455 | 20 | 1.022 | 77 |
| his line, pairs shuffled | parallels at 5 m | b/a 0.3 P5 | 0.529 | 3 | 247 | 2 | 0.585 | 133 |
| his line, pairs shuffled | parallels at 5 m | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, pairs shuffled | parallels at 5 m | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, pairs shuffled | parallels at 5 m | b/a 0.1 P10 | 0.004 | 111 | 5 | 136 | 0.229 | 82 |
| his line, pairs shuffled | my flanks of 1 December | open | 0.421 | 109 | 320 | 117 | 1.240 | 92 |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.3 P5 | 0.000 | 136 | 0 | 136 | 0.115 | 26 |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.1 P10 | 0.004 | 101 | 2 | 136 | 0.141 | 76 |
| his line, 1,700 Hz mask | parallels at 5 m | open | 2.804 | 13 | 776 | 6 | 3.130 | 46 |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P5 | 1.354 | 17 | 415 | 18 | 1.937 | 58 |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P10 | 0.454 | 39 | 103 | 26 | 1.418 | 62 |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.3 Track10 P10 | 0.324 | 31 | 58 | 25 | 0.755 | 62 |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.1 P10 | 2.036 | 25 | 552 | 20 | 2.489 | 47 |
| his line, 1,700 Hz mask | my flanks of 1 December | open | 2.695 | 13 | 483 | 11 | 3.397 | 63 |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P5 | 0.151 | 48 | 21 | 42 | 0.425 | 63 |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.012 | 63 |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.1 P10 | 0.787 | 13 | 80 | 5 | 0.919 | 136 |
| C1, 1,700 Hz mask | parallels at 5 m | open | 0.952 | 89 | 644 | 103 | 2.663 | 41 |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P5 | 0.271 | 69 | 197 | 70 | 1.491 | 39 |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P10 | 0.032 | 63 | 20 | 64 | 1.090 | 39 |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.829 | 39 |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.1 P10 | 0.461 | 85 | 265 | 105 | 2.191 | 39 |
| C1, 1,700 Hz mask | my flanks of 1 December | open | 1.228 | 70 | 597 | 106 | 4.157 | 44 |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P5 | 0.132 | 39 | 68 | 43 | 0.736 | 43 |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P10 | 0.023 | 32 | 13 | 35 | 0.170 | 39 |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.038 | 39 |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.1 P10 | 0.536 | 41 | 218 | 54 | 2.000 | 44 |
| his line, 1,701 pairs | parallels at 5 m | open | 2.088 | 51 | 614 | 24 | 3.255 | 57 |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.3 P5 | 0.643 | 80 | 224 | 78 | 2.367 | 62 |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.3 P10 | 0.319 | 78 | 112 | 86 | 1.247 | 61 |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.3 Track10 P10 | 0.057 | 108 | 27 | 118 | 0.935 | 60 |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.1 P10 | 1.026 | 94 | 278 | 76 | 2.472 | 57 |
| his line, 1,701 pairs | my flanks of 1 December | open | 2.996 | 26 | 519 | 22 | 3.770 | 58 |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.3 P5 | 0.064 | 56 | 23 | 31 | 0.337 | 71 |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.1 P10 | 0.152 | 96 | 29 | 86 | 1.137 | 27 |
| C1, 1,701 pairs | parallels at 5 m | open | 0.887 | 98 | 617 | 113 | 2.229 | 64 |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.3 P5 | 0.276 | 89 | 166 | 108 | 1.088 | 42 |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.898 | 41 |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.843 | 41 |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.1 P10 | 0.070 | 116 | 37 | 127 | 1.645 | 39 |
| C1, 1,701 pairs | my flanks of 1 December | open | 1.118 | 74 | 547 | 96 | 2.711 | 45 |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.3 P5 | 0.036 | 41 | 29 | 80 | 0.241 | 37 |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.3 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.3 Track10 P10 | 0.000 | 136 | 0 | 136 | 0.000 | 0 |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.1 P10 | 0.415 | 43 | 143 | 76 | 0.805 | 44 |

## 5. Outline A of the 3 levels (position and depth)

Maps ranked per depth (as on 3 and 4 December) and, beside them, raw. Position = windows of 13 doing as well as the stretch P131-143 from 0 to 35 m (limit 6 of 136). Depth = depth shifts doing as well (limit 5 of 230). Levels 1, 2, 3 = map mean over the box.

| series | flanks | map | position | depth | levels (ranked) | raw position | raw depth |
|---|---|---|---|---|---|---|---|
| his line, central bank | parallels at 5 m | open | 55 of 136 | 4 of 230 | 0.90, 0.60, 0.25 | 52 of 136 | 2 of 230 |
| his line, central bank | parallels at 5 m | b/a 0.3 P5 | 84 of 136 | 72 of 230 | 0.74, 0.34, 0.35 | 81 of 136 | 15 of 230 |
| his line, central bank | parallels at 5 m | b/a 0.3 P10 | 91 of 136 | 29 of 230 | 0.65, 0.42, 0.43 | 86 of 136 | 15 of 230 |
| his line, central bank | my flanks of 1 December | open | 59 of 136 | 5 of 230 | 0.84, 0.52, 0.36 | 26 of 136 | 5 of 230 |
| his line, central bank | my flanks of 1 December | b/a 0.3 P5 | 62 of 136 | 203 of 230 | 0.45, 0.50, 0.48 | 56 of 136 | 230 of 230 |
| his line, central bank | my flanks of 1 December | b/a 0.3 P10 | 136 of 136 | 212 of 230 | 0.50, 0.50, 0.50 | 136 of 136 | 230 of 230 |
| control C1, 138 m north | parallels at 5 m | open | 92 of 136 | 155 of 230 | 0.41, 0.53, 0.47 | 98 of 136 | 190 of 230 |
| control C1, 138 m north | parallels at 5 m | b/a 0.3 P5 | 86 of 136 | 140 of 230 | 0.36, 0.42, 0.61 | 89 of 136 | 176 of 230 |
| control C1, 138 m north | parallels at 5 m | b/a 0.3 P10 | 136 of 136 | 142 of 230 | 0.47, 0.45, 0.48 | 136 of 136 | 230 of 230 |
| control C1, 138 m north | my flanks of 1 December | open | 76 of 136 | 182 of 230 | 0.51, 0.46, 0.40 | 74 of 136 | 158 of 230 |
| control C1, 138 m north | my flanks of 1 December | b/a 0.3 P5 | 42 of 136 | 103 of 230 | 0.49, 0.50, 0.50 | 41 of 136 | 82 of 230 |
| control C1, 138 m north | my flanks of 1 December | b/a 0.3 P10 | 136 of 136 | 166 of 230 | 0.50, 0.50, 0.50 | 136 of 136 | 230 of 230 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | open | 92 of 136 | 48 of 230 | 0.38, 0.47, 0.51 | 71 of 136 | 49 of 230 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.3 P5 | 77 of 136 | 50 of 230 | 0.46, 0.47, 0.56 | 62 of 136 | 61 of 230 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.3 P10 | 136 of 136 | 93 of 230 | 0.49, 0.50, 0.50 | 136 of 136 | 230 of 230 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | open | 46 of 136 | 40 of 230 | 0.51, 0.54, 0.64 | 24 of 136 | 67 of 230 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.3 P5 | 34 of 136 | 75 of 230 | 0.53, 0.50, 0.48 | 45 of 136 | 82 of 230 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.3 P10 | 136 of 136 | 192 of 230 | 0.50, 0.50, 0.50 | 136 of 136 | 230 of 230 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | open | 13 of 136 | 37 of 230 | 0.66, 0.60, 0.76 | 18 of 136 | 79 of 230 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.3 P5 | 11 of 136 | 21 of 230 | 0.66, 0.41, 0.87 | 11 of 136 | 22 of 230 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.3 P10 | 16 of 136 | 6 of 230 | 0.61, 0.50, 0.76 | 13 of 136 | 10 of 230 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | open | 85 of 136 | 190 of 230 | 0.24, 0.46, 0.60 | 97 of 136 | 197 of 230 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.3 P5 | 47 of 136 | 67 of 230 | 0.43, 0.48, 0.65 | 57 of 136 | 13 of 230 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.3 P10 | 136 of 136 | 230 of 230 | 0.45, 0.50, 0.50 | 136 of 136 | 230 of 230 |
| his line, noise with the moduli kept | parallels at 5 m | open | 19 of 136 | 6 of 230 | 0.77, 0.64, 0.52 | 16 of 136 | 11 of 230 |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.3 P5 | 109 of 136 | 12 of 230 | 0.51, 0.35, 0.51 | 95 of 136 | 6 of 230 |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.3 P10 | 136 of 136 | 202 of 230 | 0.40, 0.43, 0.42 | 136 of 136 | 230 of 230 |
| his line, noise with the moduli kept | my flanks of 1 December | open | 45 of 136 | 58 of 230 | 0.62, 0.46, 0.49 | 73 of 136 | 118 of 230 |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.3 P5 | 109 of 136 | 143 of 230 | 0.45, 0.48, 0.49 | 108 of 136 | 40 of 230 |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.3 P10 | 136 of 136 | 111 of 230 | 0.50, 0.50, 0.50 | 136 of 136 | 230 of 230 |
| his line, pairs shuffled | parallels at 5 m | open | 35 of 136 | 58 of 230 | 0.43, 0.63, 0.65 | 33 of 136 | 18 of 230 |
| his line, pairs shuffled | parallels at 5 m | b/a 0.3 P5 | 9 of 136 | 27 of 230 | 0.46, 0.72, 0.64 | 3 of 136 | 9 of 230 |
| his line, pairs shuffled | parallels at 5 m | b/a 0.3 P10 | 136 of 136 | 73 of 230 | 0.50, 0.50, 0.50 | 136 of 136 | 230 of 230 |
| his line, pairs shuffled | my flanks of 1 December | open | 109 of 136 | 47 of 230 | 0.43, 0.49, 0.35 | 109 of 136 | 45 of 230 |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.3 P5 | 136 of 136 | 101 of 230 | 0.50, 0.50, 0.49 | 136 of 136 | 230 of 230 |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.3 P10 | 136 of 136 | 230 of 230 | 0.50, 0.50, 0.50 | 136 of 136 | 230 of 230 |
| his line, 1,700 Hz mask | parallels at 5 m | open | 12 of 136 | 8 of 230 | 0.96, 0.57, 0.61 | 13 of 136 | 5 of 230 |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P5 | 31 of 136 | 1 of 230 | 0.91, 0.46, 0.64 | 17 of 136 | 0 of 230 |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P10 | 50 of 136 | 0 of 230 | 0.88, 0.49, 0.46 | 39 of 136 | 0 of 230 |
| his line, 1,700 Hz mask | my flanks of 1 December | open | 77 of 136 | 24 of 230 | 0.86, 0.44, 0.24 | 13 of 136 | 5 of 230 |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P5 | 77 of 136 | 209 of 230 | 0.48, 0.46, 0.46 | 48 of 136 | 230 of 230 |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P10 | 136 of 136 | 179 of 230 | 0.50, 0.50, 0.50 | 136 of 136 | 230 of 230 |
| C1, 1,700 Hz mask | parallels at 5 m | open | 72 of 136 | 193 of 230 | 0.47, 0.34, 0.63 | 89 of 136 | 224 of 230 |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P5 | 58 of 136 | 21 of 230 | 0.63, 0.40, 0.67 | 69 of 136 | 103 of 230 |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P10 | 69 of 136 | 45 of 230 | 0.50, 0.45, 0.56 | 63 of 136 | 65 of 230 |
| C1, 1,700 Hz mask | my flanks of 1 December | open | 65 of 136 | 176 of 230 | 0.49, 0.37, 0.51 | 70 of 136 | 168 of 230 |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P5 | 36 of 136 | 174 of 230 | 0.49, 0.50, 0.49 | 39 of 136 | 114 of 230 |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P10 | 32 of 136 | 230 of 230 | 0.50, 0.45, 0.50 | 32 of 136 | 230 of 230 |
| his line, 1,701 pairs | parallels at 5 m | open | 55 of 136 | 5 of 230 | 0.90, 0.60, 0.25 | 51 of 136 | 2 of 230 |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.3 P5 | 83 of 136 | 72 of 230 | 0.75, 0.34, 0.35 | 80 of 136 | 15 of 230 |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.3 P10 | 74 of 136 | 29 of 230 | 0.65, 0.42, 0.43 | 78 of 136 | 15 of 230 |
| his line, 1,701 pairs | my flanks of 1 December | open | 58 of 136 | 5 of 230 | 0.84, 0.52, 0.36 | 26 of 136 | 5 of 230 |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.3 P5 | 61 of 136 | 203 of 230 | 0.45, 0.50, 0.48 | 56 of 136 | 230 of 230 |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.3 P10 | 136 of 136 | 212 of 230 | 0.50, 0.50, 0.50 | 136 of 136 | 230 of 230 |
| C1, 1,701 pairs | parallels at 5 m | open | 92 of 136 | 153 of 230 | 0.42, 0.53, 0.47 | 98 of 136 | 187 of 230 |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.3 P5 | 86 of 136 | 139 of 230 | 0.36, 0.42, 0.61 | 89 of 136 | 176 of 230 |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.3 P10 | 136 of 136 | 141 of 230 | 0.47, 0.45, 0.48 | 136 of 136 | 230 of 230 |
| C1, 1,701 pairs | my flanks of 1 December | open | 75 of 136 | 181 of 230 | 0.51, 0.46, 0.40 | 74 of 136 | 158 of 230 |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.3 P5 | 42 of 136 | 101 of 230 | 0.49, 0.50, 0.50 | 41 of 136 | 84 of 230 |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.3 P10 | 136 of 136 | 160 of 230 | 0.50, 0.50, 0.50 | 136 of 136 | 230 of 230 |

## 6. The complex around P140: connected components

Lit cells (positive score after b/a, Track and P) joined by 4 neighbours, depths to 100 m. For each map: lit cells in percent from 0 to 100 m, number of components, the most massive one and the most massive one touching P134-146 (to 100 m).

| series | flanks | map | lit % | components | the most massive | the one touching P134-146 |
|---|---|---|---|---|---|---|
| his line, central bank | parallels at 5 m | b/a 0.3 P5 | 27.6 | 99 | P44-106, 3.2-28.8 m, 1483 cells | P127-148, 1.2-10.8 m, 294 cells |
| his line, central bank | parallels at 5 m | b/a 0.3 P10 | 10.2 | 49 | P45-93, 87.2-93.8 m, 338 cells | P127-139, 1.8-4.2 m, 72 cells |
| his line, central bank | my flanks of 1 December | b/a 0.3 P5 | 4.5 | 47 | P72-79, 84.8-90.8 m, 74 cells | P129-140, 56.2-63.8 m, 118 cells |
| his line, central bank | my flanks of 1 December | b/a 0.3 P10 | 0.1 | 1 | P130-140, 60.8-61.2 m, 22 cells | P130-140, 60.8-61.2 m, 22 cells |
| control C1, 138 m north | parallels at 5 m | b/a 0.3 P5 | 19.4 | 95 | P38-61, 9.2-28.8 m, 490 cells | P129-141, 40.8-47.2 m, 128 cells |
| control C1, 138 m north | parallels at 5 m | b/a 0.3 P10 | 5.8 | 31 | P38-61, 10.2-20.8 m, 326 cells | P132-141, 45.8-46.8 m, 30 cells |
| control C1, 138 m north | my flanks of 1 December | b/a 0.3 P5 | 2.2 | 33 | P63-73, 90.2-95.2 m, 76 cells | P128-135, 10.8-11.8 m, 23 cells |
| control C1, 138 m north | my flanks of 1 December | b/a 0.3 P10 | 0.1 | 2 | P63-72, 90.8-90.8 m, 10 cells | - |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.3 P5 | 12.8 | 78 | P43-75, 75.8-86.2 m, 342 cells | P127-137, 87.8-96.8 m, 158 cells |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.3 P10 | 2.9 | 17 | P70-86, 90.8-98.8 m, 224 cells | P128-137, 91.8-93.8 m, 50 cells |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.3 P5 | 2.4 | 31 | P77-87, 57.8-64.2 m, 105 cells | P138-143, 3.2-5.8 m, 31 cells |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.3 P10 | 0.1 | 2 | P77-86, 57.8-57.8 m, 10 cells | - |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.3 P5 | 17.5 | 102 | P74-104, 47.2-64.8 m, 617 cells | P131-148, 26.8-34.8 m, 189 cells |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.3 P10 | 5.3 | 23 | P54-70, 93.2-99.8 m, 192 cells | P132-148, 28.8-31.8 m, 94 cells |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.3 P5 | 4.0 | 30 | P30-48, 2.2-10.8 m, 232 cells | P143-147, 71.2-74.2 m, 35 cells |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.3 P10 | 1.2 | 5 | P30-48, 2.8-9.2 m, 195 cells | - |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.3 P5 | 29.6 | 125 | P29-64, 27.8-48.8 m, 882 cells | P136-145, 30.2-35.8 m, 81 cells |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.3 P10 | 11.6 | 64 | P29-48, 4.2-13.2 m, 282 cells | - |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.3 P5 | 4.4 | 48 | P81-94, 66.2-80.8 m, 218 cells | - |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.3 P10 | 0.3 | 4 | P81-92, 71.2-72.8 m, 46 cells | - |
| his line, pairs shuffled | parallels at 5 m | b/a 0.3 P5 | 7.8 | 61 | P32-39, 18.2-28.8 m, 148 cells | P139-146, 26.8-38.8 m, 166 cells |
| his line, pairs shuffled | parallels at 5 m | b/a 0.3 P10 | 1.3 | 8 | P69-82, 60.8-64.8 m, 105 cells | - |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.3 P5 | 1.2 | 16 | P93-102, 41.8-48.2 m, 100 cells | - |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.3 P10 | 0.0 | 0 | - | - |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P5 | 27.2 | 86 | P43-88, 47.8-85.8 m, 1694 cells | P132-145, 1.8-12.2 m, 191 cells |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P10 | 10.5 | 42 | P44-88, 67.8-77.2 m, 519 cells | P132-145, 6.2-9.2 m, 89 cells |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P5 | 4.3 | 45 | P43-48, 54.2-60.8 m, 81 cells | P138-145, 1.8-3.8 m, 31 cells |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P10 | 0.2 | 3 | P66-76, 59.2-60.8 m, 41 cells | - |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P5 | 18.5 | 103 | P27-56, 9.2-28.2 m, 721 cells | P128-140, 77.2-87.2 m, 172 cells |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P10 | 5.0 | 29 | P27-55, 13.8-25.2 m, 467 cells | P128-140, 81.8-84.8 m, 72 cells |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P5 | 3.1 | 34 | P38-57, 19.2-30.8 m, 229 cells | P127-138, 15.2-20.2 m, 70 cells |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P10 | 0.3 | 2 | P38-53, 19.8-21.8 m, 76 cells | P127-137, 18.8-19.2 m, 21 cells |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.3 P5 | 27.6 | 99 | P44-106, 3.2-28.8 m, 1484 cells | P127-148, 1.2-10.8 m, 298 cells |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.3 P10 | 10.4 | 48 | P45-93, 84.2-93.8 m, 428 cells | P131-146, 6.8-8.8 m, 68 cells |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.3 P5 | 4.5 | 47 | P72-79, 84.8-90.8 m, 74 cells | P129-140, 56.2-63.8 m, 118 cells |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.3 P10 | 0.1 | 1 | P130-140, 60.8-61.2 m, 22 cells | P130-140, 60.8-61.2 m, 22 cells |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.3 P5 | 19.6 | 96 | P38-61, 9.2-28.8 m, 490 cells | P129-141, 40.8-47.2 m, 128 cells |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.3 P10 | 5.9 | 31 | P38-61, 10.2-20.8 m, 326 cells | P132-141, 45.8-46.8 m, 30 cells |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.3 P5 | 2.2 | 34 | P63-73, 90.2-95.2 m, 76 cells | P128-135, 10.8-11.8 m, 23 cells |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.3 P10 | 0.1 | 2 | P63-72, 90.8-90.8 m, 10 cells | - |

## 7. The mass of the stretch P131-143 on his line against the windows of the controls

For each control, how many of its 137 windows of 13 positions (0 to 35 m, same map) have a mass equal to or larger than that of the stretch on his line, and the mass of its best window.

| flanks | map | true mass | control | windows as high | mass of its best | mass at P131 |
|---|---|---|---|---|---|---|
| parallels at 5 m | b/a 0.3 P5 | 0.631 | control C1, 138 m north | 17 of 137 | 1.087 | 0.275 |
| parallels at 5 m | b/a 0.3 P5 | 0.631 | his line, noise with the moduli kept | 80 of 137 | 2.186 | 0.580 |
| parallels at 5 m | b/a 0.3 P5 | 0.631 | his line, pairs shuffled | 0 of 137 | 0.585 | 0.529 |
| parallels at 5 m | b/a 0.3 P5 | 0.631 | his line, slice at minus 19,750 Hz | 31 of 137 | 1.052 | 0.125 |
| parallels at 5 m | b/a 0.3 P5 | 0.631 | his line, slice at plus 19,750 Hz | 25 of 137 | 1.355 | 0.950 |
| parallels at 5 m | b/a 0.3 P5 | 0.631 | C1, 1,700 Hz mask | 28 of 137 | 1.491 | 0.271 |
| parallels at 5 m | b/a 0.3 P5 | 0.631 | C1, 1,701 pairs | 18 of 137 | 1.088 | 0.276 |
| parallels at 5 m | b/a 0.3 P10 | 0.235 | control C1, 138 m north | 31 of 137 | 0.898 | 0.000 |
| parallels at 5 m | b/a 0.3 P10 | 0.235 | his line, noise with the moduli kept | 76 of 137 | 1.684 | 0.000 |
| parallels at 5 m | b/a 0.3 P10 | 0.235 | his line, pairs shuffled | 0 of 137 | 0.000 | 0.000 |
| parallels at 5 m | b/a 0.3 P10 | 0.235 | his line, slice at minus 19,750 Hz | 13 of 137 | 0.414 | 0.000 |
| parallels at 5 m | b/a 0.3 P10 | 0.235 | his line, slice at plus 19,750 Hz | 25 of 137 | 0.588 | 0.348 |
| parallels at 5 m | b/a 0.3 P10 | 0.235 | C1, 1,700 Hz mask | 36 of 137 | 1.090 | 0.032 |
| parallels at 5 m | b/a 0.3 P10 | 0.235 | C1, 1,701 pairs | 31 of 137 | 0.898 | 0.000 |
| my flanks of 1 December | b/a 0.3 P5 | 0.064 | control C1, 138 m north | 28 of 137 | 0.240 | 0.036 |
| my flanks of 1 December | b/a 0.3 P5 | 0.064 | his line, noise with the moduli kept | 63 of 137 | 0.278 | 0.009 |
| my flanks of 1 December | b/a 0.3 P5 | 0.064 | his line, pairs shuffled | 13 of 137 | 0.115 | 0.000 |
| my flanks of 1 December | b/a 0.3 P5 | 0.064 | his line, slice at minus 19,750 Hz | 27 of 137 | 0.200 | 0.034 |
| my flanks of 1 December | b/a 0.3 P5 | 0.064 | his line, slice at plus 19,750 Hz | 68 of 137 | 0.948 | 0.116 |
| my flanks of 1 December | b/a 0.3 P5 | 0.064 | C1, 1,700 Hz mask | 51 of 137 | 0.736 | 0.132 |
| my flanks of 1 December | b/a 0.3 P5 | 0.064 | C1, 1,701 pairs | 28 of 137 | 0.241 | 0.036 |
| my flanks of 1 December | b/a 0.3 P10 | 0.000 | control C1, 138 m north | 137 of 137 | 0.000 | 0.000 |
| my flanks of 1 December | b/a 0.3 P10 | 0.000 | his line, noise with the moduli kept | 137 of 137 | 0.000 | 0.000 |
| my flanks of 1 December | b/a 0.3 P10 | 0.000 | his line, pairs shuffled | 137 of 137 | 0.000 | 0.000 |
| my flanks of 1 December | b/a 0.3 P10 | 0.000 | his line, slice at minus 19,750 Hz | 137 of 137 | 0.000 | 0.000 |
| my flanks of 1 December | b/a 0.3 P10 | 0.000 | his line, slice at plus 19,750 Hz | 137 of 137 | 0.697 | 0.000 |
| my flanks of 1 December | b/a 0.3 P10 | 0.000 | C1, 1,700 Hz mask | 137 of 137 | 0.170 | 0.023 |
| my flanks of 1 December | b/a 0.3 P10 | 0.000 | C1, 1,701 pairs | 137 of 137 | 0.000 | 0.000 |

## 8. Against the P=10 figure he posted on 4 December

His figure is read from its colours (0 to 50 m). His depth z corresponds to our z plus dz. Spearman over cells, fraction of his lit cells that we also light (and the fraction of lit cells in our map, that is chance), and how many of the 133 circular shifts along the line do as well. Primary dz = 2.5 m. Last column, the dz with the highest Spearman between 0 and 6 m.

| series | flanks | map | Spearman | shifts as high | his lit, lit by us | chance | shifts, coverage | best dz |
|---|---|---|---|---|---|---|---|---|
| his line, central bank | parallels at 5 m | b/a 0.3 P10 | 0.02 | 52 of 134 | 0.16 | 0.14 | 62 of 134 | 5.5 m: 0.05 |
| his line, central bank | parallels at 5 m | b/a 0.3 P5 | -0.01 | 63 of 134 | 0.30 | 0.33 | 66 of 134 | 0.0 m: 0.05 |
| his line, central bank | my flanks of 1 December | b/a 0.3 P10 | nan | 0 of 134 | 0.00 | 0.00 | 134 of 134 | 0.0 m: nan |
| his line, central bank | my flanks of 1 December | b/a 0.3 P5 | -0.05 | 114 of 134 | 0.01 | 0.04 | 115 of 134 | 6.0 m: 0.00 |
| control C1, 138 m north | parallels at 5 m | b/a 0.3 P10 | 0.04 | 38 of 134 | 0.10 | 0.06 | 40 of 134 | 5.0 m: 0.07 |
| control C1, 138 m north | parallels at 5 m | b/a 0.3 P5 | 0.09 | 6 of 134 | 0.31 | 0.21 | 5 of 134 | 0.0 m: 0.10 |
| control C1, 138 m north | my flanks of 1 December | b/a 0.3 P10 | nan | 0 of 134 | 0.00 | 0.00 | 134 of 134 | 0.0 m: nan |
| control C1, 138 m north | my flanks of 1 December | b/a 0.3 P5 | 0.00 | 37 of 134 | 0.02 | 0.02 | 38 of 134 | 3.5 m: 0.01 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.3 P10 | -0.04 | 134 of 134 | 0.00 | 0.02 | 134 of 134 | 0.0 m: -0.00 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.3 P5 | -0.02 | 80 of 134 | 0.09 | 0.11 | 77 of 134 | 6.0 m: 0.00 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.3 P10 | nan | 0 of 134 | 0.00 | 0.00 | 134 of 134 | 0.0 m: nan |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.3 P5 | 0.05 | 17 of 134 | 0.06 | 0.03 | 15 of 134 | 1.0 m: 0.06 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.3 P10 | -0.04 | 109 of 134 | 0.01 | 0.03 | 110 of 134 | 4.0 m: -0.02 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.3 P5 | 0.01 | 51 of 134 | 0.19 | 0.18 | 52 of 134 | 2.0 m: 0.02 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.3 P10 | -0.05 | 134 of 134 | 0.00 | 0.02 | 134 of 134 | 5.5 m: -0.02 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.3 P5 | -0.04 | 110 of 134 | 0.03 | 0.06 | 114 of 134 | 4.0 m: -0.03 |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.3 P10 | 0.01 | 58 of 134 | 0.17 | 0.16 | 62 of 134 | 4.5 m: 0.03 |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.3 P5 | -0.04 | 99 of 134 | 0.28 | 0.36 | 115 of 134 | 0.0 m: 0.01 |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.3 P10 | nan | 0 of 134 | 0.00 | 0.00 | 134 of 134 | 0.0 m: nan |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.3 P5 | -0.03 | 102 of 134 | 0.02 | 0.04 | 101 of 134 | 0.0 m: 0.00 |
| his line, pairs shuffled | parallels at 5 m | b/a 0.3 P10 | -0.02 | 134 of 134 | 0.00 | 0.00 | 134 of 134 | 0.0 m: -0.02 |
| his line, pairs shuffled | parallels at 5 m | b/a 0.3 P5 | 0.03 | 10 of 134 | 0.13 | 0.10 | 15 of 134 | 3.5 m: 0.05 |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.3 P10 | nan | 0 of 134 | 0.00 | 0.00 | 134 of 134 | 0.0 m: nan |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.3 P5 | 0.05 | 28 of 134 | 0.03 | 0.01 | 28 of 134 | 0.0 m: 0.07 |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P10 | -0.01 | 68 of 134 | 0.08 | 0.09 | 67 of 134 | 0.0 m: 0.03 |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P5 | 0.01 | 51 of 134 | 0.29 | 0.28 | 53 of 134 | 0.0 m: 0.05 |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P10 | -0.01 | 134 of 134 | 0.00 | 0.00 | 134 of 134 | 0.0 m: 0.03 |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P5 | 0.00 | 73 of 134 | 0.05 | 0.04 | 74 of 134 | 3.0 m: 0.02 |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P10 | -0.08 | 134 of 134 | 0.00 | 0.06 | 134 of 134 | 6.0 m: -0.02 |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P5 | 0.03 | 37 of 134 | 0.22 | 0.18 | 34 of 134 | 0.0 m: 0.07 |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P10 | 0.01 | 44 of 134 | 0.01 | 0.01 | 47 of 134 | 0.0 m: 0.04 |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P5 | 0.09 | 7 of 134 | 0.10 | 0.04 | 7 of 134 | 2.5 m: 0.09 |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.3 P10 | 0.02 | 53 of 134 | 0.16 | 0.15 | 65 of 134 | 5.5 m: 0.05 |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.3 P5 | -0.01 | 63 of 134 | 0.30 | 0.33 | 67 of 134 | 0.0 m: 0.05 |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.3 P10 | nan | 0 of 134 | 0.00 | 0.00 | 134 of 134 | 0.0 m: nan |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.3 P5 | -0.05 | 114 of 134 | 0.01 | 0.04 | 115 of 134 | 6.0 m: 0.00 |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.3 P10 | 0.04 | 38 of 134 | 0.10 | 0.06 | 40 of 134 | 5.0 m: 0.07 |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.3 P5 | 0.09 | 6 of 134 | 0.31 | 0.21 | 5 of 134 | 0.0 m: 0.09 |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.3 P10 | nan | 0 of 134 | 0.00 | 0.00 | 134 of 134 | 0.0 m: nan |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.3 P5 | -0.00 | 37 of 134 | 0.02 | 0.02 | 38 of 134 | 3.5 m: 0.01 |

## 9. Side brightness

Spearman between the map and the side brightness predicted from amplitude alone (W=1300, kappa 1, cells from 8 m down) and how many of the shifts along the line do as well.

| series | flanks | map | Spearman | shifts as high |
|---|---|---|---|---|
| his line, central bank | parallels at 5 m | open | 0.18 | 0 of 134 |
| his line, central bank | parallels at 5 m | b/a 0.3 P5 | 0.09 | 0 of 134 |
| his line, central bank | parallels at 5 m | b/a 0.3 P10 | 0.05 | 5 of 134 |
| his line, central bank | my flanks of 1 December | open | 0.17 | 0 of 134 |
| his line, central bank | my flanks of 1 December | b/a 0.3 P5 | 0.06 | 6 of 134 |
| his line, central bank | my flanks of 1 December | b/a 0.3 P10 | -0.02 | 96 of 134 |
| control C1, 138 m north | parallels at 5 m | open | 0.14 | 3 of 134 |
| control C1, 138 m north | parallels at 5 m | b/a 0.3 P5 | 0.09 | 40 of 134 |
| control C1, 138 m north | parallels at 5 m | b/a 0.3 P10 | 0.06 | 63 of 134 |
| control C1, 138 m north | my flanks of 1 December | open | 0.23 | 0 of 134 |
| control C1, 138 m north | my flanks of 1 December | b/a 0.3 P5 | 0.07 | 31 of 134 |
| control C1, 138 m north | my flanks of 1 December | b/a 0.3 P10 | 0.03 | 21 of 134 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | open | 0.26 | 0 of 134 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.3 P5 | 0.11 | 0 of 134 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | b/a 0.3 P10 | 0.06 | 0 of 134 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | open | 0.26 | 0 of 134 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.3 P5 | 0.01 | 80 of 134 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | b/a 0.3 P10 | 0.00 | 99 of 134 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | open | 0.15 | 0 of 134 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.3 P5 | 0.03 | 33 of 134 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | b/a 0.3 P10 | 0.03 | 61 of 134 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | open | 0.14 | 0 of 134 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.3 P5 | 0.03 | 20 of 134 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | b/a 0.3 P10 | -0.01 | 86 of 134 |
| his line, noise with the moduli kept | parallels at 5 m | open | -0.04 | 121 of 134 |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.3 P5 | -0.03 | 114 of 134 |
| his line, noise with the moduli kept | parallels at 5 m | b/a 0.3 P10 | -0.04 | 116 of 134 |
| his line, noise with the moduli kept | my flanks of 1 December | open | -0.03 | 123 of 134 |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.3 P5 | -0.07 | 131 of 134 |
| his line, noise with the moduli kept | my flanks of 1 December | b/a 0.3 P10 | -0.02 | 100 of 134 |
| his line, pairs shuffled | parallels at 5 m | open | 0.02 | 47 of 134 |
| his line, pairs shuffled | parallels at 5 m | b/a 0.3 P5 | 0.01 | 72 of 134 |
| his line, pairs shuffled | parallels at 5 m | b/a 0.3 P10 | 0.04 | 37 of 134 |
| his line, pairs shuffled | my flanks of 1 December | open | -0.07 | 127 of 134 |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.3 P5 | -0.00 | 81 of 134 |
| his line, pairs shuffled | my flanks of 1 December | b/a 0.3 P10 | nan | 0 of 134 |
| his line, 1,700 Hz mask | parallels at 5 m | open | 0.20 | 0 of 134 |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P5 | 0.12 | 0 of 134 |
| his line, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P10 | 0.08 | 0 of 134 |
| his line, 1,700 Hz mask | my flanks of 1 December | open | 0.22 | 0 of 134 |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P5 | 0.07 | 0 of 134 |
| his line, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P10 | 0.00 | 71 of 134 |
| C1, 1,700 Hz mask | parallels at 5 m | open | 0.19 | 10 of 134 |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P5 | 0.13 | 28 of 134 |
| C1, 1,700 Hz mask | parallels at 5 m | b/a 0.3 P10 | 0.11 | 31 of 134 |
| C1, 1,700 Hz mask | my flanks of 1 December | open | 0.19 | 0 of 134 |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P5 | 0.05 | 6 of 134 |
| C1, 1,700 Hz mask | my flanks of 1 December | b/a 0.3 P10 | -0.04 | 97 of 134 |
| his line, 1,701 pairs | parallels at 5 m | open | 0.18 | 0 of 134 |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.3 P5 | 0.09 | 0 of 134 |
| his line, 1,701 pairs | parallels at 5 m | b/a 0.3 P10 | 0.06 | 0 of 134 |
| his line, 1,701 pairs | my flanks of 1 December | open | 0.17 | 0 of 134 |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.3 P5 | 0.06 | 6 of 134 |
| his line, 1,701 pairs | my flanks of 1 December | b/a 0.3 P10 | -0.02 | 96 of 134 |
| C1, 1,701 pairs | parallels at 5 m | open | 0.14 | 3 of 134 |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.3 P5 | 0.09 | 39 of 134 |
| C1, 1,701 pairs | parallels at 5 m | b/a 0.3 P10 | 0.07 | 62 of 134 |
| C1, 1,701 pairs | my flanks of 1 December | open | 0.23 | 0 of 134 |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.3 P5 | 0.07 | 32 of 134 |
| C1, 1,701 pairs | my flanks of 1 December | b/a 0.3 P10 | 0.03 | 15 of 134 |

## 10. Added after the seal, not predicted: the brightest spot of his figure
The brightest spot of his figure is at P29 and 29.75 m (our depth about 32 m), inside his second component by mass (P6-35, 26-34 m), not the first (P127-147, 8-20 m). Our maps have a bright streak around P30-35 and 27-40 m (figure `fig/filtrate_P10_en.png`).
Mass of the window P25-37 from 26 to 42 m, b/a 0.3, F1 (`prog/dopo_il_sigillo_massimo.py`, `esiti/DOPO_IL_SIGILLO_massimo.json`). The window was chosen looking at his figure and ours (`fig/filtrate_P10_en.png`), no probability above it.

| series | P=10 mass | P=10 rank of 136 | P=5 mass | P=5 rank |
|---|---|---|---|---|
| his line, central bank | 1.388 | 3 | 1.568 | 2 |
| C1 | 0.152 | 5 | 0.278 | 15 |
| noise | 0.245 | 53 | 0.324 | 90 |
| pairs shuffled | 0.000 | 136 | 0.099 | 28 |
| slice minus 19,750 Hz | 0.000 | 136 | 0.076 | 84 |
| slice plus 19,750 Hz | 0.000 | 136 | 0.000 | 136 |
| his line, 1,700 Hz mask | 0.000 | 136 | 0.276 | 76 |

So we do find his brightest point in the central bank (at the same window mass 9.1 times that of C1 and 5.7 times that of the noise, and no window of the controls in that band reaches it), not in the slices, not with the 1,700 Hz mask, not with the pairs shuffled.
But (reviewer, `smontatore/sez10b.py`) without choosing the window, the heaviest block of 13 positions by 16 m is worth 1.504 on his line (P23-35, 29.75-45.75 m) and 1.358 on the noise (elsewhere, 0.90); on C1 the maximum of the band falls at P28, at the same place. The single-cell maximum is at P9 and 98.75 m (P=10) and at P7 and 100.25 m (P=5); by mass over 13 positions by 16 m the maximum of our P=10 map is instead there, P23-35. We have not tested whether the P30 feature follows the side brightness.

## 11. Addendum after the reviewer (6 December 2026)
Variant C (1,701 pairs) used a kz with 1,700 columns: the library read 1 value past the end. Fixed in `prog/analisi_k1700.py` (the sealed original stays in `analisi_k1700.v1_sigillata.py`, the old maps in `mappe_v1_variante_C_kz_corto/`, the old readings in `esiti/LETTURE_k1700.v1_prima_dell_addendum_kz.json`), maps and readings redone. Third digits change, outcomes do not. Reviewer's report in `smontatore/RAPPORTO.md`.
