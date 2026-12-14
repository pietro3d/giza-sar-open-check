"""Verifica esplorativa, sempre lo stesso ritaglio della figura di Manu, senza adattare le quote."""
import numpy as np
from pathlib import Path
from scipy.stats import spearmanr
from interno import OUT, salva_csv
from misura import lettura
S=Path('ARCHIVIO/46_banco_k1700_20261206/sua_figura/matrice_P10.npz')
with np.load(S) as data:
    M=data['M'].astype(float)
M[M<.02*.0254]=0 # regola archiviata 46/prog/letture_k1700.py:20–35
fig=M[92:,2:]
salva_csv(OUT/'figura4_interno.csv',[lettura(fig)])
rows=[]
for tag,filename in [('A','interno'),('G','griglia')]:
    for fase in ('controlli','vera'):
        with np.load(OUT/f'{filename}_{fase}.npz') as data:
            for s in (['c1','c2','rumore']+list(range(1901,1911)) if fase=='controlli' else ['vera']):
                replica=data[f'{tag}_{s}_P10']
                for k in (0,5):
                    a=replica[9:,k:k+93]
                    b=fig[9:,:93]
                    assert a.shape==b.shape==(48,93)
                    cm=(a>0)&(b>0)
                    un=(a>0)|(b>0)
                    rows.append(dict(banco=tag,serie=s,dz=k*.5,n=a.size,
                                     accese_manu=np.count_nonzero(b),accese_replica=np.count_nonzero(a),
                                     comuni=cm.sum(),unione=un.sum(),Jaccard=cm.sum()/un.sum(),
                                     rho=spearmanr(a.ravel(),b.ravel()).statistic if a.any() else ''))
salva_csv(OUT/'confronto4.csv',rows)
