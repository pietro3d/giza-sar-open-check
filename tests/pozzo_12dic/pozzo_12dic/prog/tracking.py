"""Solo vettori. Non calcola mappe né mostra valori della linea vera."""
import os, sys, json, time, multiprocessing as mp
from pathlib import Path
import numpy as np
from scipy import fft
from concurrent.futures import ProcessPoolExecutor
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'prog/base'
sys.path.insert(0,str(BASE))
from scene import Scena
from funzioni import riquadri, spettro_1hz, rumore
from registrazione import registra
VEC=ROOT/'vettori'
SHIFT={'c1':-2100,'c2':-1300,'rumore':0,'vera':0}
BANCHI={'A':(2.,850,1,1701),'B':(88.57,850,1,1701)}
G={}
def prepara_spettro(slc, prf, az, f0, n):
    freqs=f0+np.arange(n)
    sp,err=spettro_1hz(slc,freqs,prf)
    b=np.exp(2j*np.pi*np.outer(az,freqs)/prf)/prf
    return b,sp,err

def iniziale(dati,i):
    b,s,_=dati
    return b[:,i:i+G['L']]@s[i:i+G['L']]

def avanza(x,dati,i):
    b,s,_=dati
    end=i+G['L']
    x-=np.outer(b[:,i],s[i])
    x+=np.outer(b[:,end],s[end])

def blocco(estremi):
    a,z=estremi
    centri=G['rel']
    y=np.empty((z-a,len(centri),5))
    r,o=G['ro']
    i=a*G['leap']
    ref,mob=iniziale(r,i),iniziale(o,i)
    for k in range(a,z):
        y[k-a]=registra(ref,mob,centri,G['passo'])
        if k+1<z:
            for j in range(G['leap']):
                avanza(ref,r,i)
                avanza(mob,o,i)
                i+=1
    err=0.
    for x,dati in [(ref,r),(mob,o)]:
        check=iniziale(dati,i)
        err=max(err,float(np.linalg.norm(x-check)/np.linalg.norm(check)))
    return a,y,err

def tracking(serie,tag,config,workers=24,prima=92,passo=.01):
    file=VEC/f'{tag}_{serie}.npz'
    if file.exists(): return
    gap,L,leap,n=config
    t=time.monotonic()
    scena=Scena('X50')
    g=riquadri(scena,SHIFT[serie])
    centri=np.vstack([g['centro'][prima:],g['f1'].reshape(-1,2)])
    a=centri.min(0)-64
    z=centri.max(0)+64
    assert (a>=scena.limiti[0]).all() and (z<=scena.limiti[1]).all()
    slc=scena.leggi(np.array([0,a[1]]),np.array([scena.limiti[1,0],z[1]]))
    assert np.isfinite(slc).all()
    if serie.startswith('rumore'):
        sp=fft.fft2(slc,workers=4,overwrite_x=True)
        del slc
        noise=rumore(sp,seed=4)
        del sp
        slc=fft.ifft2(noise,workers=4,overwrite_x=True)
        del noise
    span=(n-1)*leap
    start=-(span+L-1)/2.
    ro=[prepara_spettro(slc,scena.prf,np.arange(a[0],z[0]),start+sign*gap/2,L+span) for sign in (-1,1)]
    del slc
    G.update(rel=centri-a,L=L,ro=ro,leap=leap,passo=passo)
    y=np.empty((n,len(centri),5))
    cut=np.linspace(0,n,workers+1).astype(int)
    err=0.
    with ProcessPoolExecutor(max_workers=workers,mp_context=mp.get_context('fork')) as pool:
        for i,u,e in pool.map(blocco,zip(cut[:-1],cut[1:])):
            y[i:i+len(u)]=u
            err=max(err,e)
    assert err<1e-10 and np.isfinite(y).all()
    tmp=file.with_suffix('.tmp.npz')
    np.savez_compressed(tmp,y=y,centri=centri,prima=prima,L=L,leap=leap,B=gap,n=n,passo=passo,
                        errore_dft=max(x[2] for x in ro),errore_look=err)
    tmp.replace(file)
    G.clear()
    print(time.strftime('%FT%TZ',time.gmtime()),file.name,round(time.monotonic()-t,1),'s',flush=True)

if __name__=='__main__':
    VEC.mkdir(exist_ok=True)
    for s in SHIFT:
        for k,c in BANCHI.items():
            tracking(s,k,c)
