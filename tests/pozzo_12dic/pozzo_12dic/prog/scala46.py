"""Confronto sulla griglia esatta della misura pubblicata in 46, con la traslazione storica."""
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
from interno import OUT,salva_csv
base=Path('ARCHIVIO/46_banco_k1700_20261206')
with np.load(base/'sua_figura/matrice_P10.npz') as f:
    b=f['M'][:,:88].astype(float)
b[b<.02*.0254]=0
b[:,0]=0
rows=[]
for serie in ('intera','1701','L1700','fine850'):
    if serie=='fine850':
        with np.load(OUT/'intera_vera.npz') as f:
            a=f['replica'][:,3:91]
            assert (f['z'][[3,90]]==[2.75,46.25]).all()
        n=1701
    else:
        with np.load(base/f'mappe/manu_{serie}_F1_W1300.npz') as f:
            a=f['0.3_1_10'][:,5:93]
            n=int(f['coppie'])
    assert a.shape==b.shape==(149,88)
    rb=rankdata(b)
    ra=rankdata(a).reshape(a.shape)
    def rho(j): return np.corrcoef(rb,np.roll(ra,j,axis=0).ravel())[0,1]
    obs=rho(0)
    others=np.array([rho(j) for j in range(8,142)])
    rows.append(dict(serie=serie,coppie=n,rho=obs,ge=int(sum(others>=obs)),su=len(others),migliore=others.max(),
                     accese_manu=np.count_nonzero(b),accese_replica=np.count_nonzero(a),
                     comuni=np.count_nonzero((a>0)&(b>0)),unione=np.count_nonzero((a>0)|(b>0))))
salva_csv(OUT/'scala46.csv',rows)
