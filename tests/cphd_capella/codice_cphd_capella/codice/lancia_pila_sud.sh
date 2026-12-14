#!/bin/bash
# Pila della faccia sud: rientro da -1,0 a +5,0 m a passi di 0,2 (31 piani), passo in quota 5 m. Due piani alla volta, 14 processi l'uno.
# Solo immagini di intensita' a piena apertura (PASSO2_CATENA.md, paragrafi 9 e 10).
PY=/home/pietro/shorts/venv/bin/python
COD=/home/pietro/giza_sar_per_codex/18_capella_cphd_20261109/codice
LOG=/mnt/d/giza_sar_dati/capella/derivati/log
uno() { prlimit --as=21474836480 $PY -I $COD/passo2s_facce.py sud "$1" "$2" 14 tcq 5 > $LOG/facce_$2.log 2>&1; echo "$2 exit $?"; }
n=0
for i in $(seq -5 25); do
  d=$(awk -v i=$i 'BEGIN{printf "%.1f", i*0.2}')
  et=$(awk -v i=$i 'BEGIN{printf "sudP_%s%03d", (i<0?"m":"p"), (i<0?-i:i)*20}')
  uno "$d" "$et" &
  n=$((n+1)); if [ $((n%2)) -eq 0 ]; then wait; fi
done
wait
echo FINE
