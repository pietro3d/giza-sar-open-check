# Osiris Shaft with the fine step and Campbell's Shaft, 12 December 2026

ICEYE X50 image of 2 June 2025, open archive. The radar data and the displacement vectors are not in the package because of their size. The package holds the protocols with their hashes, the programs, the tables and the final maps. File names and the texts of the protocols are in Italian.

## Osiris Shaft
- PROTOCOLLO_INTERNO.md, the test sealed at 08:37:37 UTC (coarse step in the first pass). At P = 10 it failed.
- ADDENDUM_GRIGLIA.md, the addition on the fine step, written at 08:48:42 UTC after seeing that result.
- ADDENDUM_INTERA.md, the comparison with Seyfzadeh's figure of 4 December along the whole line.
- PROTOCOLLO_LEAP.md, the test on the step between pairs.
- SIGILLO_*.txt, the sha256 hashes of texts and programs.
- esiti/, tables and maps. griglia_vera.csv and griglia_controlli.csv are the internal rule with the fine step. scala46.csv and intera_vera.csv are the comparison with his figure. leap_*.csv is the test on the step between pairs.
- azimut/, the test on the flaw in the first alignment pass (see LEGGIMI.md in that folder).
- prog/, the programs. prog/base/registrazione.py is the 2-pass alignment, prog/griglia.py redoes it with the fine step, prog/misura.py holds the internal rule.
- regola_traslata/, the same rule moved along the whole line in 102 starts (PROTOCOLLO.md, ESITO.md, traslata.csv).
- pozzo_it.png and pozzo_en.png, the figure on the page.

## Campbell's Shaft
- campbell/PROTOCOLLO.md and ADDENDUM.md, sealed before the computation, with SIGILLO.txt.
- campbell/ESITO.md, the summary.
- campbell/esiti_A_* (coarse step) and esiti_G_* (fine step), with controlli.json written before centrale.json.
- campbell/dopo_esito/, the tests made after the result, among them the same chain pointed at the Osiris Shaft.

Glossary. vera = true line. C1, C2 = control lines 138 and 85 m further north. rumore = noise. permutazione = shuffle of the pairs. quota = depth. esito = result (1 passes, 0 does not). T = mass in the stretch of the shaft (P128-148). Q = mass in the quiet zone (P101-121). passo = step.

Depths are those of the replica, with 1 layer. In the comparison with Seyfzadeh's figure the depth of the replica is his plus 2.5 metres, which is an assumption about his 2-layer focus.
