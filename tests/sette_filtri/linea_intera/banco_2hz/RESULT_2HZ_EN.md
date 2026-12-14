# Bank with pairs cut at 2 Hz and moved by 1 Hz on the line GCF5 to GCF6, result (4 December 2026)

Seyfzadeh asked to see the same image as on 3 December with 1 change in the bank, pairs cut at 2 Hz and moved by 1 Hz, so that consecutive pairs overlap by half, with the gates open. I kept the same 3,361 looks and paired each look with the second one after it, 3,359 pairs. Everything else is as on 3 December. Protocol and predictions are in `PROTOCOL_2HZ_EN.md` (translation of `PROTOCOLLO.md`, the hashed file), sealed at 2026-12-04T07:06:43Z before the run (`SIGILLO.txt`). With a cut of 1 Hz the code gives back the tracking of 3 December on pairs 1000 to 1111, with a largest difference of 9e-16 pixels.

## In short
The image stays close to that of 3 December. On the central bank, with the parallels at 5 m, the 2 maps agree at 0.88, and the new map resembles Seyfzadeh's figure as before, 0.59 against 0.60. The scores are about 1.6 times higher, so on the colour scale of 3 December the new map looks brighter and the difference panel is mostly positive. On the central bank the 2 Hz range shift is the sum of the 2 neighbouring 1 Hz shifts (0.9997), in azimuth the correlation is 0.69. None of the 3 hashed predictions held in full. The first held in range only, the second gave 0.88 where I had written above 0.9, the third failed on 2 statistics. With the parallels at 5 m and both components the stretch P131 to 143 goes from 5 to 42 windows of 136, and the variant that passed on the central bank on 3 December, my flanks with both components, now gives 9 of 230. In the slice at minus 19,750 Hz with my flanks the test of the 3 levels together still gives 0 of 230.

Added after the run, outside the protocol. With my flanks the 2 maps agree at 0.97. With range only and the parallels at 5 m they agree at 0.96, and the stretch stays at 3 windows of 136. With my flanks and range only, another of the 40 variants, the central bank goes from 7 to 4 of 230 and passes. The northern control was rerun on the central bank only. The P131 rule of 3 December (40 variants, controls and noise in the slice) was not rerun with this bank.

## 1. Do the shifts add up

Pearson correlation along the 3,359 pairs between the 2 Hz shift and the sum of the 2 neighbouring 1 Hz shifts, central patch, for each of the 149 positions. Median, minimum and maximum over the positions. The last column is the ratio of the RMS shift at 2 Hz to that at 1 Hz.

| series | component | median | minimum | maximum | RMS ratio |
|---|---|---|---|---|---|
| his line, central bank | range | 0.9997 | 0.9992 | 0.9998 | 1.64 |
| his line, central bank | azimuth | 0.6887 | 0.6463 | 0.7853 | 2.17 |
| control 138 m north, central bank | range | 0.9997 | 0.9995 | 0.9998 | 1.66 |
| control 138 m north, central bank | azimuth | 0.7153 | 0.6340 | 0.7736 | 2.11 |
| his line, slice at minus 19,750 Hz | range | 0.9997 | 0.9989 | 0.9998 | 1.64 |
| his line, slice at minus 19,750 Hz | azimuth | 0.6720 | 0.5777 | 0.7932 | 2.46 |
| his line, slice at plus 19,750 Hz | range | 0.9997 | 0.9982 | 0.9998 | 1.66 |
| his line, slice at plus 19,750 Hz | azimuth | 0.6429 | 0.5803 | 0.8418 | 2.52 |

## 2. 2 Hz map against the 3 December map

Spearman over all cells, window 1990, gates open, both components. The last but one column is the median ratio of the scores, cell by cell, from 0 to 100 m. The protocol names only the parallels at 5 m. The rows with my flanks and the last column, the Spearman from 0 to 100 m of the range-only maps, were added after the run.

| series | flanks | 0-100 m | 8-100 m | ranked per depth | score ratio | range only, 0-100 m |
|---|---|---|---|---|---|---|
| his line, central bank | parallels at 5 m | 0.88 | 0.89 | 0.87 | 1.58 | 0.96 |
| his line, central bank | my flanks of 1 December | 0.97 | 0.97 | 0.97 | 1.71 | 0.99 |
| control 138 m north, central bank | parallels at 5 m | 0.89 | 0.89 | 0.88 | 1.55 | 0.95 |
| control 138 m north, central bank | my flanks of 1 December | 0.96 | 0.96 | 0.95 | 1.80 | 0.98 |
| his line, slice at minus 19,750 Hz | parallels at 5 m | 0.91 | 0.92 | 0.90 | 1.65 | 0.94 |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | 0.97 | 0.98 | 0.96 | 1.69 | 0.98 |
| his line, slice at plus 19,750 Hz | parallels at 5 m | 0.93 | 0.93 | 0.92 | 1.51 | 0.97 |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | 0.97 | 0.97 | 0.97 | 1.62 | 0.98 |

## 3. Against Seyfzadeh's X50 figure of 25 November

Spearman from 8 to 100 m, central bank, and how many shifts along the line do as well.

| map | flanks | Spearman | shifts as high | best shift |
|---|---|---|---|---|
| 2 Hz | parallels at 5 m | 0.59 | 0 of 133 | 0.12 |
| 3 December, 1 Hz | parallels at 5 m | 0.60 | 0 of 133 | 0.13 |
| 2 Hz | my flanks of 1 December | 0.36 | 0 of 133 | 0.15 |
| 3 December, 1 Hz | my flanks of 1 December | 0.37 | 0 of 133 | 0.15 |

## 4. The outline of the 3 levels as drawn on the X50 figure (outline A)

Position is the number of windows of 13 positions doing as well as the stretch P131 to 143 from 0 to 35 m. Depth is the number of depth shifts doing as well, the limit is 5 of 230. In brackets, 3 December. The range-only rows and the column of the levels were added after the run.

| series | flanks | components | position of 136 | depth of 230 | levels 1, 2, 3 |
|---|---|---|---|---|---|
| his line, central bank | parallels at 5 m | both | 42 (5) | 63 (57) | 0.81, 0.53, 0.36 (0.83, 0.63, 0.50) |
| his line, central bank | parallels at 5 m | range only | 3 (3) | 75 (81) | 0.71, 0.66, 0.51 (0.62, 0.67, 0.52) |
| his line, central bank | my flanks of 1 December | both | 45 (35) | 9 (4) | 0.93, 0.61, 0.36 (0.91, 0.63, 0.39) |
| his line, central bank | my flanks of 1 December | range only | 40 (37) | 4 (7) | 0.94, 0.62, 0.36 (0.90, 0.62, 0.37) |
| control 138 m north, central bank | parallels at 5 m | both | 33 (33) | 79 (95) | 0.46, 0.74, 0.59 (0.51, 0.77, 0.50) |
| control 138 m north, central bank | parallels at 5 m | range only | 56 (45) | 123 (112) | 0.49, 0.65, 0.46 (0.54, 0.68, 0.48) |
| control 138 m north, central bank | my flanks of 1 December | both | 41 (38) | 81 (99) | 0.71, 0.59, 0.50 (0.69, 0.59, 0.49) |
| control 138 m north, central bank | my flanks of 1 December | range only | 47 (43) | 96 (98) | 0.71, 0.56, 0.46 (0.70, 0.57, 0.48) |
| his line, slice at minus 19,750 Hz | parallels at 5 m | both | 70 (55) | 16 (28) | 0.61, 0.58, 0.49 (0.57, 0.62, 0.50) |
| his line, slice at minus 19,750 Hz | parallels at 5 m | range only | 53 (57) | 13 (25) | 0.70, 0.64, 0.50 (0.60, 0.64, 0.51) |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | both | 12 (8) | 0 (0) | 0.74, 0.67, 0.65 (0.75, 0.70, 0.67) |
| his line, slice at minus 19,750 Hz | my flanks of 1 December | range only | 8 (8) | 0 (0) | 0.77, 0.71, 0.67 (0.74, 0.71, 0.67) |
| his line, slice at plus 19,750 Hz | parallels at 5 m | both | 26 (21) | 82 (95) | 0.58, 0.51, 0.71 (0.56, 0.56, 0.73) |
| his line, slice at plus 19,750 Hz | parallels at 5 m | range only | 29 (27) | 77 (91) | 0.59, 0.54, 0.68 (0.56, 0.55, 0.71) |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | both | 71 (74) | 152 (145) | 0.41, 0.38, 0.59 (0.42, 0.40, 0.58) |
| his line, slice at plus 19,750 Hz | my flanks of 1 December | range only | 78 (76) | 151 (145) | 0.42, 0.37, 0.56 (0.41, 0.40, 0.56) |
