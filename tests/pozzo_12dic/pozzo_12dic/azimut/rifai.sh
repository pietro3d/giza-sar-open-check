#!/usr/bin/env bash
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR="$D" MPLCONFIGDIR="$D/.mpl"
for script in sorgenti storico varia_griglia taratura; do
    prlimit --as=$((20*1024**3)) python -B "$D/$script.py"
done
