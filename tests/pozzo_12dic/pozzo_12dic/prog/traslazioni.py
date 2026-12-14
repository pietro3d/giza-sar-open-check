"""Specificità lungo le mappe di 47 con le stesse finestre, dopo l'esito principale."""
from pathlib import Path
import numpy as np
from misura import lettura
import csv
root=Path(__file__).resolve().parents[1]
src=Path('ARCHIVIO/47_sweep_bshift_20261207/mappe')
rows=[]
for b in (4,11,20,40,89):
    for p in (10,5):
        for name in ('c1','rumore','mescolato','manu'):
            with np.load(src/f'L849_B{b}_{name}.npz') as f: m=f[f'0.3_1_{p}'][:,2:100]
            esiti=[]
            for a in range(102):
                # Si usa la mappa completa già filtrata. La regola parte dalla riga 9 della vista.
                x=np.vstack((np.zeros((9,98)),m[a:a+48]))
                if lettura(x)['esito']: esiti.append(a)
            rows.append(dict(B=b,P=p,serie=name,scatti=len(esiti),su=102,esito101=int(101 in esiti),
                            n_0_33=sum(i<=33 for i in esiti),n_34_67=sum(34<=i<=67 for i in esiti),
                            n_68_101=sum(i>=68 for i in esiti),partenze=' '.join(map(str,esiti))))
with (root/'esiti'/'traslazioni.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0])
    w.writeheader()
    w.writerows(rows)
