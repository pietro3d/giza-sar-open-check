#!/bin/bash
cd /home/pietro/giza_sar_per_codex/45_banco_2hz_20261204/prog
T=../tracking
date -u +%Y-%m-%dT%H:%M:%SZ > $T/AVVIO_TRACKING_UTC.txt
for job in manu_reale_intera c1_reale_intera manu_reale_seconda manu_reale_prima; do
  echo "== $job gap 2 avvio $(date -u +%H:%M:%SZ)" >> $T/LOG.txt
  prlimit --as=$((20*1024**3)) /home/pietro/venv-sar/bin/python -B traccia_gap.py $job 3360 2 28 >> $T/LOG.txt 2>&1 || echo "FALLITO $job" >> $T/LOG.txt
done
date -u +%Y-%m-%dT%H:%M:%SZ > $T/FINE_TRACKING_UTC.txt
echo "TUTTO FINITO" >> $T/LOG.txt
