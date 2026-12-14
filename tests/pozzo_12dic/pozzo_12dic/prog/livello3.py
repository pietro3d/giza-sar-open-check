"""Lettura esplorativa del massimo aperto del tratto dopo aver visto l'ablazione."""
from pathlib import Path
import numpy as np
from misura import Z, correggi, geometria, SCATOLE
from tracking import VEC, ROOT
from filtri import linea
from interno import salva_csv
q47=Path('ARCHIVIO/47_sweep_bshift_20261207/mappe')
rows=[]
def leggi(m,label,b,g,series,ba=''):
    # griglia costante 120–148 x 1,25–49,75
    assert m.shape==(29,98)
    i,j=np.unravel_index(m.argmax(),m.shape)
    p=i+120
    v=m[11:24][:,(Z>=28.2)&(Z<=33.5)]
    rows.append(dict(caso=label,B=b,serie=series,filtro=g,massimo=m[i,j],P=p if m.max() else '',z=Z[j] if m.max() else '',
                     dentro_L3=int(m.max()>0 and 131<=p<=143 and 28.2<=Z[j]<=33.5),max_L3=v.max(),media_L3=v.mean(),
                     P134_z2975=m[14,57],ba_max_pos=ba))
for b in (1,4,11,20,40,89):
    for series in ('c1','rumore','mescolato','manu'):
        with np.load(q47/f'L849_B{b}_{series}.npz') as f:
            leggi(f['aperta'][120:,2:100],'849',b,'aperto',series)
for tag,gap in [('A',2),('B',88.57),('G',2)]:
    for s in ('c1','c2','rumore','vera'):
        with np.load(VEC/f'{tag}_{s}.npz') as d:
            q=correggi(d['y'])[:,-29:]
        kz=geometria()[1][-29:]*(np.arange(len(q))-850)
        v,ba=linea(q,kz,Z,1300)
        m=np.maximum(0,v.max(axis=-1))
        leggi(m,'850 fine' if tag=='G' else '850',gap,'aperto',s,ba[14,57][v[14,57]>0].max(initial=0))
dest=ROOT/'esiti'/'livello3.csv'
if not dest.exists(): salva_csv(dest,rows)
else:
    import csv
    assert list(csv.DictReader(dest.open()))==[{k:str(v) for k,v in r.items()} for r in rows]
