"""Verifica di implementazione e analisi esplorativa, solo sullo storico 849 del 7/12."""
import numpy as np
from pathlib import Path
from tracking import ROOT, Scena, BASE
import json
from funzioni import geometric_median,punti_enu
from focalizzazione import FuocoGeometrico
from filtri import linea,apertura
from misura import Z
from interno import salva_csv
folder=Path('ARCHIVIO/47_sweep_bshift_20261207')
s=Scena('X50')
geo=FuocoGeometrico(s,json.loads((BASE/'ice/ice_slc.json').read_text())['properties'])
def kz_47():
    # 47 centra su k=850 con tempo del look a +0,5 Hz (K pari).
    scala=geo.scala(punti_enu(np.arange(149)),geo.tempo_orbita(np.array([.5])))
    return -2*np.pi*s.T/s.banda/scala*(np.arange(1700)-850)
def compute(name,b):
    f={'manu':'manu_reale_intera','c1':'c1_reale_intera','rumore':'manu_rumore_intera'}[name]
    with np.load(folder/'tracking'/f'L849_K1700_gap{b}_{f}.npz') as d:
        y=d['y_centro'][...,:2]
        side=geometric_median(d['y_f1'][...,:2])
    kz=kz_47()[:,:len(y)]
    assert len(y)==1701-b
    for how,c in [('F1',side.mean(1)),('nessuno',np.zeros_like(side[:,0])),('solo_N',side[:,0]),('solo_S',side[:,1])]:
        q=(y-c[:,None])*s.passo
        score,ba=linea(q,kz,Z,1300)
        val=np.max(score,axis=2,where=ba>.3,initial=0)
        for p in (1,5,10):
            m=np.where(apertura(val>0,p,0),val,0.)
            err=''
            if how=='F1':
                with np.load(folder/'mappe'/f'L849_B{b}_{name}.npz') as f1:
                    gold=f1[f'0.3_1_{p}'][:,2:100]
                err=np.max(abs(gold-m))
                assert err<1.e-6, (name,b,p,err)
            mass=np.convolve(m.astype(float).sum(axis=1),np.ones(29),'valid')
            a=m[120:]
            i,j=np.unravel_index(a.argmax(),a.shape)
            yield dict(serie=name,B=b,P=p,fianco=how,massa=mass[-1],altre_ge=(mass[:-1]>=mass[-1]).sum(),
                       migliore=mass.argmax(),picco=a.max(),pos=i+120 if a.max() else '',z=Z[j] if a.max() else '',
                       n=np.count_nonzero(a),err_max=err)
if __name__=='__main__':
    dest=ROOT/'esiti'/'fianchi47.csv'
    rows=[row for n in ('c1','rumore','manu') for b in (11,20,40,89) for row in compute(n,b)]
    if not dest.exists(): salva_csv(dest,rows)
    else:
        import csv
        assert list(csv.DictReader(dest.open()))==[{k:str(v) for k,v in r.items()} for r in rows]
