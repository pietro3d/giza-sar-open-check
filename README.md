# Giza SAR, open-data check

Filippo Biondi and Corrado Malanga say that a radar satellite can reconstruct the inside of the pyramids of Giza from the vibrations it measures on their surface. Their method is called SAR Doppler tomography. If it works, the chambers we already know must show up where they are.

I rebuilt the method from the public documents and tested it on open radar data, with the rule for success written down before looking at the result. This repository holds every test, with its protocol, its code, its numbers and its limits.

The full account, test by test and with the figures, is on the Lab page of my site.

- English, https://www.accadradinuovo.com/Lab/giza_sar_verifica_en.html
- Italiano, https://www.accadradinuovo.com/Lab/giza_sar_verifica.html

Leggi questa pagina in italiano in [LEGGIMI.md](LEGGIMI.md).

## In short

From 3 September to 12 December 2026 the known chambers of the Great Pyramid of Khufu have never shown up in a repeatable way.

This does not say there is nothing under Giza. It says that the method, rebuilt and tested on public data, does not see the known chambers.

It is not Biondi's private program and not his COSMO-SkyMed data. It is a declared reconstruction on public data, and the result holds for that. I wrote to Filippo Biondi asking for his data and his program. If he sends them, I will run the tests again with those and publish them here, whatever the result.

## The tests, in date order

| When | What I tested | Outcome | Folder |
|---|---|---|---|
| 3-23 September | 101 tests on the variants of the method, from the first replication to the BiondiProtocol recipe | The chambers do not show up in a repeatable way. I withdrew the first tests of 4 September, and the catalogue explains why. | [tests/prova_camere/file](tests/prova_camere/file) |
| 23 September | The 4 known chambers on 2 Capella scenes, with the rules sealed before opening the images | 4 tests out of 7 fail, in the other 3 the calculation gives no value at the spot. No chamber shows up, not even the King's Chamber I calibrated the scale on. | [tests/prova_camere](tests/prova_camere) |
| November | Seyfzadeh's version 1.9, on 3 open scenes | The known chambers and the 3 levels of the Osiris Shaft stay average. The bands in depth show up the same over open ground and in noise. | [tests/replica_v19](tests/replica_v19) |
| November | The vibration in the raw radar pulses, before they become an image | On the west face of Khufu no motion above 60 microns. The micron the authors talk about is neither confirmed nor ruled out by these data. | [tests/cphd_capella](tests/cphd_capella) |
| 1-6 December | Seyfzadeh's 7 gates, the reflector to the side, his whole line and his 2 Hz and 1,700 Hz banks | The Osiris Shaft does not stand out against the controls in any of the 6,480 combinations. A static reflector to the side shows up as a band at depth. On the whole line there is a partial result in his favour, which however also passes at control spots and in noise. | [tests/sette_filtri](tests/sette_filtri) |
| 11 December | The 4 known chambers following the steps of the paper, on 3 Capella and ICEYE scenes | 0 chambers out of 4. 2 still points on the surface, 18 metres apart, give a peak at 80-100 metres of depth. | [tests/camere_dicembre](tests/camere_dicembre), figures only |
| 12 December | How their colour sections are made | They carry the mark of an average over blocks of about 12 by 4.5 metres. Under the drawn chambers the King's and Queen's Chambers do not stand out from the stone around them. The same sections appear in 2 versions of the paper that state 3.71 and 0.92 metres of resolution. | [tests/camere_dicembre/figura24_crop_outlines_offsets](tests/camere_dicembre/figura24_crop_outlines_offsets) |
| 12 December | The Osiris Shaft with the fine step and Campbell's Shaft | There was a flaw in my replica. With the flaw removed, the map reproduces Seyfzadeh's figure of 4 December and the cluster over the shaft comes back. The same rule also fires on 2 lines further north. On Campbell the map stays empty. | [tests/pozzo_12dic](tests/pozzo_12dic) |
| 13 December | My numbers next to Daniel Kravtsov's, on figure 24 and on the Khafre summit | On figure 24 the numbers agree. The vertical step is 18 or 22 pixels depending on the mean removed, the horizontal one is always 52. On the summit the 2 tests stay separate and neither limits the motion. | [tests/camere_dicembre/figura24_crop_outlines_offsets](tests/camere_dicembre/figura24_crop_outlines_offsets) |

## The results in favour of the method

They exist, and they are in the catalogue with the others.

- The first step of the method, measuring small movements from the satellite, gives a hint near the power stations at the Mosul dam.
- On the pyramid the order of the sub-images carries information, with a chance probability of 0.002. The same test also responds on a hill with no cavity and not on the body of the dam where the tunnel is, so that information comes from the shape of the surface.
- On 12 December, with a flaw removed from my replica, the map reproduces Seyfzadeh's figure of the Osiris Shaft. What produces that signal stays open.

## How a test is made

1. I write the protocol, with the rule that decides success or failure and the control positions.
2. Protocol and code are sealed with the SHA-256 of every file and the time, before the radar images are opened. The seal files are named `SIGILLO`.
3. The code runs. Each chamber or shaft is compared with the positions around it, with open ground and with noise.
4. The outcome is written as it comes, with what the test does not say.
5. When a later check finds an error of mine, the test is withdrawn or corrected and stays in the catalogue with the reason. The tests of 4 September and the flaw of 12 December are there.

Of the 101 tests of September, 44 are on real radar data, 22 on synthetic data, 15 are code and calculation checks, 20 are readings of the sources. In 45 of them the rule for success was written down before seeing the results.

## How the work is done

I design each test and decide its rule. The code is written and run with AI coding agents, OpenAI Codex and Claude Code, on my own computer.

Each agent gets the other's work with one task, to break it. Codex ran the blind replication of 3 September (test P13), the review that made me withdraw the tests of 4 September (P22) and the run of 11 December on the known chambers. The audit of 14 September (P90) is by Claude, and it showed that the favourable results of that week were artefacts of the calculation.

Nothing goes on the Lab page before the other agent has tried to take it apart.

## What is in this repository

```
tests/
  prova_camere/          23 September, the 4 known chambers with sealed rules
    file/                protocol, seal, outcome, code, the catalogue of the 101 tests
  cphd_capella/          November, the vibration in the raw Capella pulses
  replica_v19/           November, Seyfzadeh's version 1.9
  sette_filtri/          1-6 December, the 7 gates and the reflector to the side
    3dicembre/           the fake wall through the gates in series
    linea_intera/        his whole line, with the 2 Hz and 1,700 Hz banks
  camere_dicembre/       11-13 December, the chambers by the steps of the paper, figure 24
  pozzo_12dic/           12 December, the Osiris Shaft with the fine step, Campbell's Shaft
  rapporto_sar_giza.pdf  the report of 4 September, superseded
  replica/               the independent replication of 4 September, superseded
DATA.md                  where the radar data come from and how to get them
NOTICE.md                licences, third-party material, what differs from the files on the site
```

About 730 files, 253 of them Python. Protocols and outcomes are partly in Italian. The folders with an English guide have a `README_EN.md`, a `PROTOCOL_EN.md` or a `RESULT_EN.md`. The numbers and the code do not depend on the language.

`CATALOGO_PROVE.md` in `tests/prova_camere/file` lists the 101 tests of September one by one, with the variant used, the criterion, the outcome and the corrections made afterwards.

## Running the code

The code is Python 3 with numpy and scipy, rasterio to read the scenes and matplotlib for the figures. A few packages have a small C++ helper, built by the script that uses it.

The radar scenes are not in this repository. They are open data and [DATA.md](DATA.md) says where to download them. Each package says which scene it needs and where it expects to find it.

Two things to know before starting.

- The code of 23 September uses some Capella data readers from my archive, which are not included.
- The code of the 11 December test on the chambers is not here yet. Its figures are, and its results are on the Lab page.
- The scripts were written to answer one question each, on one machine. Paths are set at the top of each script.

The fastest check does not need any radar data. `check_dips.py` in `tests/camere_dicembre/figura24_crop_outlines_offsets` reproduces the 52 and 18 pixel steps of figure 24 from the file `campo24.npz` alone.

## Others who tried

Other independent researchers tested the method with their own reconstructions, different from one another, and published code and results. None of them finds the structures.

| Who | What they did | Where |
|---|---|---|
| Hassanforeman | Rebuilt from the paper and the patent on Umbra and Capella data, 6 sites. Gets on Giza the same peak, at the same depth in resolution cells, as on an open-pit mine in Utah and on central Cairo. | github.com/Hassanforeman/subsurface-sar-tomo |
| ResonarSat | Full chain, including the patent version. The tracking does not recover a fake vibration injected on purpose. | github.com/teoAmico/ResonarSat |
| Simone Pomposi | Pyramid against desert over 240 runs, and the pyramid does not emerge in any of them. | Zenodo, 10.5281/zenodo.19574701 |
| ejhong | Known synthetic scenes and a few real ones, and no validated depth reconstruction. | github.com/ejhong/sar |

## If you find an error

Open an issue. Say which test, which file and which number. If the error is mine the test gets corrected or withdrawn, here and on the Lab page, with your name if you want it there.

A criticism of the kind "the real chain is different" is fair until the real chain is public. If you have the parameters, send them and I run the test again.

## Sources

Biondi F., Malanga C., "Synthetic Aperture Radar Doppler Tomography Reveals Details of Undiscovered High-Resolution Internal Structure of the Great Pyramid of Giza", Remote Sensing 14(20) 5231, 2022, DOI 10.3390/rs14205231, retracted. Review report, mdpi.com/2072-4292/14/20/5231/review_report. Retraction notice, Remote Sensing 18(16) 2679, 2026, DOI 10.3390/rs18162679. arXiv preprint 2208.00811.

Petrie W. M. F., The Pyramids and Temples of Gizeh, 1883, for the chamber heights.

The complete list is at the bottom of the Lab page.

## Author and licence

Pietro Canini, author of the trilogy "Accadrà di nuovo" (It Will Happen Again). https://www.accadradinuovo.com

Code under the MIT licence. Texts, tables and my figures under CC BY 4.0. Details and third-party material in [NOTICE.md](NOTICE.md).
