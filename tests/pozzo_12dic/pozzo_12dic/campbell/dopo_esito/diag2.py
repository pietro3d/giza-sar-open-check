import sys, json
from pathlib import Path
import numpy as np
R = Path('.')
sys.path.insert(0, str(R / 'campbell'))
import prova_campbell as C
from filtri import linea, apertura
for tag in ('A', 'G'):
    F = sorted((R / 'campbell').glob(f'esiti_{tag}_*'))[-1]
    print('==', F.name)
    with np.load(F/'centrale.npz') as f: qc=f['q']
    casi=[('centrale',0,qc)]
    for x in (-120,-80,-40,40,80,120):
        with np.load(F/f'parallela_{x}.npz') as f: casi.append((f'par_{x}',x,f['q']))
    with np.load(F/'rumore.npz') as f: casi.append(('rumore',0,f['q']))
    for seed in range(1901,1911):
        o=np.random.default_rng(seed).permutation(len(qc)); casi.append((f'perm_{seed}',0,qc[o]))
    for nome,d,q in casi:
        s,b=linea(q,C.numeri_onda(d),C.Z,C.W)
        v=np.max(s,axis=2,where=b>C.BA,initial=0)
        out=[]
        for P in (10,5,3,1):
            m=np.where(apertura(v>0,P,0),v,0)
            out.append(f'P{P}: n{int((m>0).sum())} c{m[25:36].sum():.3f} o{m[3:14].sum():.3f} e{m[47:58].sum():.3f} tot{m.sum():.3f}')
        print(f'{nome:10}', ' | '.join(out))
        if nome=='centrale':
            m=np.where(apertura(v>0,5,0),v,0)
            for i in np.unique(np.argwhere(m>0)[:,0]):
                zz=C.Z[m[i]>0]; print(f'   P{i}: z {zz.min()}-{zz.max()} somma {m[i].sum():.3f}')
