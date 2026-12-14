# Figure 24 of Biondi and Malanga 2022, crop, chamber outlines and comparison offsets

Files behind the 12 December 2026 section of https://www.accadradinuovo.com/Lab/giza_sar_verifica_en.html
Coordinates are pixels with the origin at the top left, starting from 0. Boxes are x start, y start, x end, y end, with the end excluded.

## The 2 PDFs
`pdf.sha256` holds the SHA-256 of the 2 files. `biondi_mdpi_final.pdf` is the journal version (Remote Sensing 14, 5231, 46 pages).
`paper_2022_RemoteSensing.pdf` is the arXiv preprint 2208.00811v1 (37 pages), in spite of its name.
`fonti.csv` lists the image streams I compared, with page, object number, size and SHA-256 of the stream and of the decoded RGB.
Journal figure 24 (page 24) and preprint figure 18 (page 16) are the same 2720 x 1244 JPEG stream.

## The crop
`ritagli.json`, key `campi`. Figure 24b, the colour section, is the box 1572, 180, 2581, 1081 of that 2720 x 1244 image, so 1009 columns by 901 rows.
The colour bar is read from columns 2606 to 2632, rows 179 to 1083 of the same image. Each pixel takes the value of the nearest bar colour, from 0 at the bottom to 1 at the top.
`campo24.npz` holds the result. `v` is the value, `d` the RGB distance from the nearest bar colour, `valido` is False where ink, labels or drawn outlines cover the colours (8.6% of the crop).
`campo25.npz`, `campo26.npz` and `campo27.npz` hold the enlargements 25c, 26c and 27b, read the same way from their boxes in `ritagli.json`, in pixels of their own figure, and with the same keys. Their bar is the same strip of figure 24 without the copied end values (`scala` in `campi.py`).

## The 52 and 18 pixel minima
`check_dips.py` reproduces them from `campo24.npz` alone. I take the first differences along one axis, remove the mean of each transition,
leave out the masked cells and compute the normalised autocorrelation of the differences. The minimum is at lag 52 horizontally (-0.123)
and at lag 18 vertically (-0.086). The vertical minimum is broad. The curve is -0.075 at 17, -0.086 at 18, -0.083 at 19, -0.059 at 20,
-0.047 at 21, -0.042 at 22 and -0.027 at 23. If the drawn outlines are left in, the vertical minimum disappears, so the mask matters.
The normalisation matters too. With one global mean in place of the mean of each transition the horizontal minimum stays at lag 52 (-0.130)
and the bottom of the vertical one moves to lag 22 (-0.057), with -0.047 at lag 18.
With the mean of each transition removed, the enlargements give the same step once scaled back to 24b. Figure 25c gives 52.00 x 18.00, 26c gives 51.88 x 17.77, 27b gives 52.07 x 17.90 (`trama.json`). With one global mean 25c gives 18.00 and 27b 21.57 vertically, the same as 24b on the same area (18 and 22), and the minimum of 26c is not stable. The enlargements repeat the same drawing, so they do not choose between 18 and 22. The horizontal 52 holds in all of them.
The 3 areas of 24b that match the enlargements come from `registro.json`, key `dettagli`, `x0_y0_sx_sy`, with the start rounded up and the end rounded down, in pixels of the 24b crop, as x start, y start, x end, y end with the end excluded. 25c is 378, 269, 595, 409, 26c is 449, 407, 667, 511, 27b is 274, 415, 781, 727. Add 1572 to x and 180 to y for the full image. With lags from 2 to 40 pixels the vertical minimum, with one global mean and then with the mean of each transition, is 18 and 18 in the 25c area, 18 and 18 in the 26c area, 22 and 18 in the 27b area. With the corners rounded to the nearest pixel instead, the 26c area becomes 448, 406, 667, 512 and gives 18 and 21, so that area is not stable either.
For 26c `trama.py` searches the vertical lags from round(3/sy) to round(75/sy), that is rows 16 to 401 of 26c, or 2.99 to 75.02 pixels of 24b, with sy = 0.187082. With the plain estimator (lagged sums divided by the zero lag sum) with one global mean and then a fraction f of the mean of each transition removed, the minimum is at row 135 (25.26 pixels of 24b) for f = 0, at row 171 (31.99) from f = 0.104 and at row 95 (17.77) for f = 1. None falls on the edge of the window.

Ties. Some colours repeat along the bar, and some pixels are equally close to 2 or more of its positions. On 24b this happens for 264,137 of the 831,025 valid pixels, on 25c for 148,193, on 26c for 185,660, on 27b for 228,756. `campi.py` keeps the index returned by `cKDTree.query`, which follows no stated rule. With SciPy 1.18.1 on my Linux build it reproduces every saved value of the 4 fields, and on 24b it is the lowest tied index in 121,939 of those pixels. With the macOS tie order, found by Kravtsov, 417,723 valid values change. The lags of 24b stay 52, 22 and 18, and 4 r values rounded to 3 decimals change in the last digit, -0.124 at 52 with f = 1, -0.058 at 22 with f = 0, -0.046 at 21 and -0.043 at 22 with f = 1. With the lowest tied index, or with the mean of the tied indices, the lags stay the same on the whole of 24b, on the 3 areas with the inward boxes and on the 3 enlargements at f = 0 and f = 1, and the r values given above for 24b change by less than 0.002. The f at which 26c goes from row 135 to row 171 moves, 0.103251 with the tree (the 0.104 above, on a 0.001 grid), 0.043184 with the lowest index, 0.085970 with the mean. In the 26c area, at f = 1, one added row at the top or at the bottom takes 18 to 21 with the tree and leaves 18 with the other 2 rules, and the rounded box 448, 406, 667, 512 gives 21 with the tree and the mean and 18 with the lowest index.

`autocorrelazioni.npz` holds the same curves after resampling 24b to 979 columns by 250 rows, a grid I assumed from the colour steps
and from figure 37. On that grid the minima are at 50 columns and 5 rows in the whole crop and in each half.

## Chamber outlines
`poligoni.json` holds the interiors I traced by hand on the drawing 24a, in pixels of the full 2720 x 1244 image.
Before the fit the code subtracts the corner of the box `misti` 24 of `ritagli.json` (0, 87, 1307, 1156), so 0 from x and 87 from y. The outlines of the other figures work the same way, each with its own box.
For the Grand Gallery I took the central stretch. `registro.json` holds the fit that carries 24a onto 24b, x_b = -2.864 + 0.769528 x_a.
The scale comes from the 50 m bar of 24a, about 274 pixels. On 24b that is 4.22 pixels per metre horizontally and 3.98 vertically. These are metres on their drawing.
`integrata.npz` is the 24b field with the ink filled from the enlargements 25c, 26c, 27b and from a frame of the TVCITY video that shows 24b without labels.
`fonte` says where each pixel comes from, 24, 25, 26, 27 or 0 for the video.

## The 24 comparison offsets
For each chamber I take the mean value inside the outline and in the same outline moved 8 m up and 8 m down. The score is inside minus the mean of the 2 bands.
The 24 copies are the same triple moved by -8, -4, 0, +4, +8 m along the section and -8, -4, 0, +4, +8 m in height, without the 0, 0 case.
`vani.csv` holds the result for each outline and source. `copie_piu_scure` counts the copies with a score equal or lower, out of `n_copie`.
A second set uses 9 offsets of -2, 0, +2 m on both axes (`minimo_2m`, `massimo_2m`).
Rows tagged `prova49` use the chamber positions from Petrie's survey instead of the drawing.

## Code
`code/` holds the scripts as they ran. `estrazione.py` pulls the image streams from the PDFs, `campi.py` reads the colours, `trama.py` measures the steps,
`registro.py` fits 24a to 24b, `vani.py` scores the outlines. `vani.py` also imports 2 modules of my radar chain that are not included. Comments are in Italian.
