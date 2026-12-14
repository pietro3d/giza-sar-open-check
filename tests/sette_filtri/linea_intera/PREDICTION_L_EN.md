# What the image amplitude alone predicts for the GCF5-GCF6 line (3 December 2026)

English translation of `PREVISIONE_L.md`. The Italian file is the one that was hashed before the tracking (`SIGILLO_2.sha256`, 2026-12-03 18:05:22 UTC). If the 2 differ, the Italian one counts.

Written after seal 1 (18:02:12 UTC) and before the tracking. There is no measured displacement in here.
The side brightness L comes only from the amplitude of the X50 image (`prog/analisi.py L`, files `esiti/L_K3360.npz` and `esiti/L_K295.npz`), the numbers from `prog/previsione_L.py` (`esiti/PREVISIONE_L_K3360.json`, `esiti/PREVISIONE_L_K295.json`, figures `fig/L_K3360.png` and `fig/L_K295.png`).
All values are on the map of L normalised per depth, with kappa = 1.

## 1. Bank K = 3,360, window 1,990
### True line
- If the map is the image of the side reflectors, the brightest area of the first 35 m is near the shaft. The brightest windows of 13 positions start at P127, P126 and P128 (values 0.834, 0.821, 0.820). The column P131-143 is worth 0.758 and has 9 windows of 136 as good or better.
- The 4 largest patches of L between 0 and 100 m (cells in the brightest 5% of their own depth). P34-51 between 33.2 and 76.2 m. P66-77 between 72.2 and 97.2 m. P127-138 between 15.8 and 42.8 m. P138-146 between 0.2 and 15.2 m.
- Shape A on L alone is not recognized. Depth 75 of 230, depth with free position 92 of 230. The same for B (68 and 135) and C (59 and 110).

### Control lines
- C1. Column P131-143 with 1 window of 136 as good or better. Shape A not recognized (59 and 138 of 230), B 39 and 113, C 37 and 107.
- C2. Column P131-143 with 5 of 136. On L alone the depth statistic recognizes shape B (0 of 230) and C (4 of 230), and A comes close (14 of 230). There is no shaft under it. If the map of C2 shows the shape, it is the side brightness.

## 2. Bank K = 295, window 175
With this window L is smoothed over 605 azimuth pixels, that is 60 m of apparent depth.
- True line. The column P131-143 is among the brightest of the whole line in the first 35 m. Only 1 window of 136 does as well or better, the one starting at P130. L alone recognizes shape A in depth (0 of 230), and B and C (5 of 230).
- C1 and C2. Shapes not recognized.
- Note, not blind. In his X50 figure of 25 November the column P131-143 is the brightest window between 0 and 35 m, and P130-142 beats it by little (`../35_risposta_seyfzadeh_20261126/ESITO.md`). It is the same column that the amplitude alone puts on top with this bank. The comparison in numbers between his figure and L is already in the sealed code (`analisi.py statistiche`, entry `figura07`).

## 3. Predictions I put to the test (map of the true line, flanks F1, 2 components, open gates)
They are checked with `prog/verifica_previsione.py`, sealed with this file.
1. **Matrix.** The map of each line is correlated with its own L more than with the L of the other 2 lines. It holds for all 3 lines at K = 3,360.
2. **Cells pointed out by the amplitude.** On the 5% of cells that L marks as brightest from 8 m down, the normalised map of the true line has a mean of at least 0.60 (0.50 by chance), and fewer than 5% of the shifts of the mask along the line do as well or better.
3. **Patches.** In at least 3 of the 4 patches of the true line listed above the normalised map has a mean of at least 0.60.
4. **Column.** At K = 3,360 the column P131-143 has at most 20 windows of 136 as good or better, and the best window starts between P120 and P134. At K = 295 at most 14 of 136.
5. **Shape.** At K = 3,360 shape A is not recognized on the true line (already written in the protocol). At K = 295 it may be in depth, because the amplitude alone already recognizes it. In that case point 3 of the reading rule applies.

Predictions 2 and 3 are the most exposed. The expected correlation is between 0.10 and 0.40, so a patch can be missing.
