"""Tomogramma della replica e misura prefissata, senza I/O di report."""
import json
import numpy as np
from scipy import ndimage
from functools import lru_cache
from tracking import BASE, Scena
from focalizzazione import FuocoGeometrico
from funzioni import geometric_median, punti_enu
from filtri import linea, apertura

Z=np.arange(1.25,50.,.5)
P0=92
SCATOLE=((137,143,5.3,8.2),(134,143,19.3,22.1),(131,143,28.2,33.5))

@lru_cache
def geometria():
    s=Scena('X50')
    geo=FuocoGeometrico(s,json.loads((BASE/'ice/ice_slc.json').read_text())['properties'])
    scala=geo.scala(punti_enu(np.arange(P0,149)),geo.tempo_orbita(np.array([0.])))
    return s.passo, -2*np.pi*s.T/s.banda/scala

def correggi(y, fianchi=True):
    assert y.shape[1]==149-P0+20
    lato=geometric_median(y[:,-20:,:2].reshape(-1,2,10,2)).mean(axis=1)
    return (y[:,:-20,:2]-(lato[:,None] if fianchi else 0))*geometria()[0]

def fuoco(q,leap=1,w=1300,z=Z,ba=.30):
    kz=geometria()[1]*leap*(np.arange(len(q))-(len(q)-1)/2.)
    s,b=linea(q,kz,z,w)
    score=np.max(s,axis=2,where=(b>ba),initial=0)
    return score

def supporto(score,p):
    return np.where(apertura(score>0,p,0),score,0.)

def lettura(score, z=Z):
    m=score.astype(float)
    assert m.shape==(149-P0,len(z)) and np.isfinite(m).all() and (m>=0).all()
    target=m[128-P0:]
    quiet=m[101-P0:122-P0]
    assert len(quiet)==len(target)==21
    T,Q=target.sum(),quiet.sum()
    i,j=np.unravel_index(m[101-P0:].argmax(),m[101-P0:].shape)
    i+=101
    peak=m[i-P0,j]
    rows=np.array([])
    frac=0.
    if peak>0 and i>=128:
        labels,n=ndimage.label(target>0,np.ones((3,3)))
        group=labels==labels[i-128,j]
        rows=z[group.any(axis=0)]
        frac=target[group].sum()/T
    levels=[m[a-P0:b+1-P0,(z>=c)&(z<=d)].sum() for a,b,c,d in SCATOLE]
    ok=T>0 and T>=2*Q and 135<=i<=145 and frac>=.5 and len(rows)>=4
    return dict(esito=int(ok),T=T,Q=Q,celleT=np.count_nonzero(target),celleQ=np.count_nonzero(quiet),
                picco=peak,pos=i if peak else '',z=z[j] if peak else '',frazione=frac,
                z_min=rows[0] if rows.size else '',z_max=rows[-1] if rows.size else '',n_quote=len(rows),
                L1=levels[0],L2=levels[1],L3=levels[2],livelli_accesi=np.count_nonzero(levels))
