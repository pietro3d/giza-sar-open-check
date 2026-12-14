# Capella pulse-history tests on Khufu, November 2026

These are my tests on the raw pulses (CPHD) of the open Capella pass over Giza of 4 October 2024. They ask one question. How small a vibration of the stone can this kind of data show, and does the west face of Khufu show one?

Pietro Canini, accadradinuovo.com. The notes are in Italian, as I wrote them while working. This page is the short guide in English.

## What is here

- `codice_cphd_capella.zip`, 67 Python scripts and 2 shell scripts. They read the CPHD, build the image by back-projection, plant fake targets in the raw pulses and measure what comes back.
- `PROTOCOLLO.md` and `SIGILLO.json`, the rules written and sealed on 9 November 2026, before reading any sample of the signal.
- `PASSO1_INTESTAZIONE.md`, what the header says. 335,149 pulses, and a pulse rate that changes in steps every 0.5 s.
- `PASSO2_CATENA.md`, the chain from the raw pulses and every control on it, in 23 sections. Each one was written before the run it describes.
- `SIGILLO2.md` and `SIGILLO2.json`, the second seal, before opening the real band on the pyramid.
- `PASSO3_RISULTATI.md` and `PASSO3_ESITO.json`, the result and the check of the result.

## The control with the planted target

It is section 23 of `PASSO2_CATENA.md`, script `passo2zd_cheope.py`.

A fake body is built from the full-aperture image of the west face and projected back into raw pulses, pulse by pulse, with a known motion at 3.3, 4.7 and 7.3 Hz. Those pulses are added to the real ones. Then the same estimator runs on the sum, with the real band (1.6 to 3.0 Hz) removed from the series before anyone looks.

- The fake image correlates with the real one at 0.9989.
- On the north edge of the west face a sinusoid of 100 microns comes back 19 times out of 20 at 3.3 Hz on strips N2 and N3. With all the north strips together the threshold is 60 to 80 microns.
- A single point added to the raw pulses on the ground gives back 100 microns only when it is 50 dB above the rock (section 21).
- A region that moves alone answers about 10 times more than the same region inside a body that moves as a whole (section 15). A target planted only under the weights overstates the sensitivity.

## The result on the real band

On the north edge of the west face, between 2.06 and 2.60 Hz, there is no motion above 60 microns for a sinusoid or 150 microns for narrow-band noise. Between 2.0 and 31 Hz no strip shows a peak.

This is an upper limit. It says nothing about motions of 1 micron, which is the size other methods claim to read.

## A mistake of mine, left in the notes

I first read a peak at 1.95 Hz as a possible vibration. It was fixed structure. It sits at 76 rows, where the strip of 78 rows ends, and between the two halves of the radio band it moves the way a still reflector moves. I had measured it against a background that is not valid below 2.0 Hz. The correction is at the end of `PASSO3_RISULTATI.md`.

## Limits

- Only the pass of 4 October 2024. For the pass of 16 September 2024 I read the header and nothing else.
- Only Khufu, west face, edge strips. Khafre and Menkaure were never measured.
- 4 scripts contain paths of my own machine. Change them to yours.
- The data are the open Capella files. They are not in this folder.
