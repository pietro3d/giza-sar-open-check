#!/bin/bash
# Pila della faccia ovest sugli stessi pixel (8 rientri) piu' il piano del pavimento. Due piani alla volta, 14 processi l'uno.
PY=/home/pietro/shorts/venv/bin/python
COD=/home/pietro/giza_sar_per_codex/18_capella_cphd_20261109/codice
LOG=/mnt/d/giza_sar_dati/capella/derivati/log
uno() { prlimit --as=21474836480 $PY -I $COD/passo2s_facce.py "$1" "$2" "$3" 14 tcq > $LOG/facce_$3.log 2>&1; echo "$3 exit $?"; }
uno suoloL 0 suoloL_q0 & uno ovestL 0 ovL_r0p00 & wait
uno ovestL 0.75 ovL_r0p75 & uno ovestL 1.5 ovL_r1p50 & wait
uno ovestL 2.25 ovL_r2p25 & uno ovestL 3.0 ovL_r3p00 & wait
uno ovestL 3.75 ovL_r3p75 & uno ovestL 4.5 ovL_r4p50 & wait
uno ovestL -0.75 ovL_rm0p75 & wait
echo FINE
