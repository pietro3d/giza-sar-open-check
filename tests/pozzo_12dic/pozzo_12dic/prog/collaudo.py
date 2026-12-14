"""Verifiche della regola sintetica e della catena su un controllo indipendente."""
import numpy as np
from misura import supporto,lettura,fuoco,correggi,geometria,Z
from tracking import VEC, ROOT, Scena,prepara_spettro
from registrazione import registra
from funzioni import riquadri
from scipy import ndimage
import json

x=np.zeros((57,98))
assert lettura(x)['esito']==0
x[43:53,15:19]=1
assert lettura(supporto(x,10))['esito']==1
x[9:19,15:19]=.5
assert lettura(supporto(x,10))['esito']==1
x[9:19,15:19]=.501
assert lettura(supporto(x,10))['esito']==0
x[:]=0
x[43:53,15:18]=1
assert lettura(supporto(x,10))['esito']==0
g=np.random.default_rng(411)
x=g.random((57,98))>.1
for p in (1,5,10):
    assert np.array_equal(supporto(x,p),ndimage.binary_opening(x,np.ones((p,1))))
s=Scena('X50')
checks={}
for tag,b in [('A',2.),('B',88.57)]:
    path=VEC/f'{tag}_c1.npz'
    with np.load(path) as d:
        y=d['y']
        xy=d['centri']
        assert np.array_equal(xy[:-20],riquadri(s,-2100)['centro'][92:])
        assert np.array_equal(xy[-20:],riquadri(s,-2100)['f1'].reshape(-1,2))
    q=correggi(y)
    m=fuoco(q)
    # Verifica indipendente su due punti. Minimi quadrati e rapporto SVD.
    err=[]
    for pi,zi in [(0,13),(48,24)]:
        k=geometria()[1][pi,0]*(np.arange(1701)-850)
        M=np.exp(1j*Z[zi]*k)
        M=np.column_stack([M.real,M.imag])
        best=0.
        for j in range(402):
            obs=q[j:j+1300,pi]
            v=M[j:j+1300]
            beta=np.linalg.lstsq(v,obs,rcond=None)[0]
            sig=np.linalg.svd(beta,compute_uv=False)
            if sig[1]>.3*sig[0]:
                r=1-2599/2595*np.sum((obs-v@beta)**2)/np.sum((obs-obs.mean(axis=0))**2)
                best=max(best,r)
        err.append(abs(float(m[pi,zi])-best))
    # Sintesi diretta da un solo riquadro di controllo e 3 posizioni del banco.
    aa,rr=xy[0]
    slc=s.leggi(np.array([0,rr-64]),np.array([76182,rr+64]))
    cols=np.arange(aa-64,aa+64)
    delta=[]
    for j in (0,850,1700):
        pair=[]
        for sign in (-1,1):
            a,c,_=prepara_spettro(slc,s.prf,cols,j-850+sign*b/2-424.5,850)
            pair.append(a@c)
        y0=registra(*pair,np.array([[64,64]]))
        delta.append(np.abs(y0-y[j,0]).max())
    assert max(delta)<1.e-7 and max(err)<1.e-7
    checks[tag]=dict(errore_fit_svd=err,delta_tracking=delta)
checks['scala_mHz']=float(np.median(-2*np.pi/geometria()[1]))
(ROOT/'esiti'/'collaudo.json').write_text(json.dumps(checks,indent=2)+'\n')
print(checks)
