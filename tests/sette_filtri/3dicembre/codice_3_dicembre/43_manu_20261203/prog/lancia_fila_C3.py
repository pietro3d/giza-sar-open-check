"""Lancia traccia_riflettore.main del 42 (codice non modificato) salvando in 43/C3. Uso: lancia_fila_C3.py FATTORE N_PROCESSI RIGHE"""
import sys
from pathlib import Path
D42 = Path("/home/pietro/giza_sar_per_codex/42_sette_filtri_20261201")
sys.path.insert(0, str(D42))
import traccia_riflettore as TR
TR.HERE = Path("/home/pietro/giza_sar_per_codex/43_manu_20261203/C3")
TR.main(float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
