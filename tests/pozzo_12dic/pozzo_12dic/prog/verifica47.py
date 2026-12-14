"""Ricostruzione delle masse da tutte le mappe di 47, prima del nuovo test."""
from pathlib import Path
import numpy as np
import csv

root = Path(__file__).resolve().parents[1]
src = Path('ARCHIVIO/47_sweep_bshift_20261207')
rows = []
for m, gaps in [('L849',[1,4,11,20,40,89]),('L1773',list(range(1,21))+[30,40,60,80,89]),
                ('L1701x2',[1,4,11,20,40,89]), ('L1701',[2,8,40,80]),('L601',[20,40,89]),('L1201',[20,40,89])]:
    for gate in ['0.3_1_10','0.3_1_5','0.3_1_1','0.1_1_1','aperta']:
        for name in ['manu','c1','rumore','mescolato']:
            for gap in gaps:
                path = src/('mappe_addendum1' if m in ('L601','L1201') else 'mappe')/f'{m}_B{gap}_{name}.npz'
                if not path.exists(): continue
                with np.load(path) as f:
                    if gate not in f.files: continue
                    a = f[gate][:,2:100].astype(float)
                assert a.shape==(149,98)
                mass = np.convolve(a.sum(axis=1),np.ones(29),'valid')
                r=a[120:]
                i,j=np.unravel_index(r.argmax(), r.shape)
                rows.append(dict(mask=m,gate=gate,name=name,B=gap,target=mass[-1],other_ge=int((mass[:-1]>=mass[-1]).sum()),
                                 max_nonoverlap=mass[:92].max(),best_start=mass.argmax(),total=a.sum(),
                                 cells=np.count_nonzero(r),peak=r.max(),P=120+i if r.max() else '',z=1.25+.5*j if r.max() else '',
                                 P124z40=a[122:127,75:81].max(),npz=path.name))
with (root/'esiti'/'masse47.csv').open('w') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0])
    writer.writeheader()
    writer.writerows(rows)
for m in ['L849','L1773','L1701x2']:
    for gate in ['0.3_1_10','0.3_1_5']:
        for name in ['manu','c1','rumore','mescolato']:
            a = [r for r in rows if (r['mask'],r['gate'],r['name'])==(m,gate,name)]
            slope = [r for r in a if r['B'] in (4,11,20,40,89) and r['target']>0]
            print(m,gate,name,'diminuzioni',sum(np.diff([r['target'] for r in a])<0),'su',len(a)-1,'pendenza',round(np.polyfit(*[np.log([r[k] for r in slope]) for k in ['B','target']],1)[0],4) if len(slope)==5 else 'nd')
            if m=='L849':
                print('massa',np.round([r['target'] for r in a],4),'ge',[r['other_ge'] for r in a])
