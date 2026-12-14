#!/bin/bash
# Tracking della prova del 6/12/2026: K=1700, scarto 2 Hz, passo 1 Hz, 28 processi, uno alla volta.
cd /home/pietro/giza_sar_per_codex/46_banco_k1700_20261206/prog
T=../tracking
date -u +%Y-%m-%dT%H:%M:%SZ > $T/AVVIO_TRACKING_UTC.txt
for job in manu_reale_intera c1_reale_intera manu_reale_seconda manu_reale_prima manu_rumore_intera; do
  echo "== $job K1700 gap 2 avvio $(date -u +%H:%M:%SZ)" >> $T/LOG.txt
  prlimit --as=$((20*1024**3)) /home/pietro/venv-sar/bin/python -B traccia_gap.py $job 1700 2 28 >> $T/LOG.txt 2>&1 || echo "FALLITO $job" >> $T/LOG.txt
done
for job in manu_reale_intera c1_reale_intera; do
  echo "== $job K1700 gap 2 maschera 1700 Hz avvio $(date -u +%H:%M:%SZ)" >> $T/LOG.txt
  SAR_LARGHEZZA=1700 prlimit --as=$((20*1024**3)) /home/pietro/venv-sar/bin/python -B traccia_gap.py $job 1700 2 28 >> $T/LOG.txt 2>&1 || echo "FALLITO $job L1700" >> $T/LOG.txt
done
date -u +%Y-%m-%dT%H:%M:%SZ > $T/FINE_TRACKING_UTC.txt
echo "TUTTO FINITO" >> $T/LOG.txt
