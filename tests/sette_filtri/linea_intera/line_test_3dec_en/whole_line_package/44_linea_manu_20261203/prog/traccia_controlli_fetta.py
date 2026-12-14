"""Tracking aggiunto DOPO la prova (3 dicembre 2026, sera), dichiarato in ../ADDENDUM_3_FETTA_MENO.md e sigillato prima di lanciarlo.
Le 2 linee di controllo e il rumore sul banco a meno 19.750 Hz. Chiama traccia_linea.main senza modificarlo: aggiunge solo i 3 nomi dei lavori.
Uso: traccia_controlli_fetta.py LAVORO K PROCESSI"""
import sys
import traccia_linea as tl

NUOVI = {"c1_reale_seconda": ("c1", "reale", "seconda"), "c2_reale_seconda": ("c2", "reale", "seconda"),
         "manu_rumore_seconda": ("manu", "rumore", "seconda")}
tl.LAVORI.update(NUOVI)

if __name__ == "__main__":
    assert sys.argv[1] in NUOVI, sys.argv[1]
    tl.main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
