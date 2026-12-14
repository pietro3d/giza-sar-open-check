"""Leap a B costante. Sostituisce le somme dei bin con prodotti di blocchi.
Sulle 3 linee reali cambiano soltanto le basi dell'inversione locale.
"""
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import time
from tracking import VEC, Scena, riquadri, SHIFT, prepara_spettro, registra, rumore, fft

LEAPS=(20,40,80)
G={}
def campiona(job):
    start,stop=job
    L,t=G['L'],G['t']
    ru,ou=G['ro']
    def init(d,i):
        b,s,_=d
        return b[:,i:i+L]@s[i:i+L]
    def step(x,d,i):
        b,s,_=d
        x-=b[:,i:i+t]@s[i:i+t]
        x+=b[:,i+L:i+L+t]@s[i+L:i+L+t]
    i=t*start
    ref,mob=init(ru,i),init(ou,i)
    ys=[]
    for j in range(start,stop):
        ys.append(registra(ref,mob,G['rel']))
        if j+1<stop:
            step(ref,ru,i)
            step(mob,ou,i)
            i+=t
    err=0
    for a,d in [(ref,ru),(mob,ou)]:
        check=init(d,i)
        err=max(err,np.linalg.norm(check-a)/np.linalg.norm(check))
    return start,np.stack(ys),err

def loop(names):
    scena=Scena('X50')
    g=riquadri(scena,0)
    centri=np.vstack([g['centro'][92:],g['f1'].reshape(-1,2)])
    a,z=centri.min(0)-64,centri.max(0)+64
    slc=scena.leggi(np.array([0,a[1]]),np.array([76182,z[1]]))
    if names==['rumore']:
        noise=rumore(fft.fft2(slc,workers=4,overwrite_x=True),seed=4)
        del slc
        slc=fft.ifft2(noise,workers=4,overwrite_x=True)
        del noise
    gap=88.57
    for t in LEAPS:
        L=40*t
        if all((VEC/f'V{t}_{name}.npz').exists() for name in names): continue
        t0=time.monotonic()
        # Estensione dei centri = 80t. L = 40t. Valuto esattamente i 120t bin per lato.
        f0=-(120*t-1)/2.
        sp=[prepara_spettro(slc,scena.prf,np.arange(1),f0+sign*gap/2,120*t) for sign in (-1,1)]
        for name in names:
            dest=VEC/f'V{t}_{name}.npz'
            if dest.exists(): continue
            shift=SHIFT[name]
            az=np.arange(a[0]+shift,z[0]+shift)
            ro=[]
            for sign,(_,s,er) in zip((-1,1),sp):
                f=f0+sign*gap/2+np.arange(120*t)
                ro.append((np.exp(2j*np.pi*np.outer(az,f)/scena.prf)/scena.prf,s,er))
            G.update(ro=ro,rel=centri-a,t=t,L=L)
            n=81
            y=np.empty((n,len(centri),5))
            cut=np.linspace(0,n,10).astype(int)
            err=0.
            with ProcessPoolExecutor(max_workers=9,mp_context=mp.get_context('fork')) as pool:
                for i,u,e in pool.map(campiona,zip(cut[:-1],cut[1:])):
                    y[i:i+len(u)]=u
                    err=max(err,e)
            assert np.isfinite(y).all() and err<1.e-10
            temp=dest.with_suffix('.tmp.npz')
            np.savez_compressed(temp,y=y,centri=centri+[shift,0],prima=92,L=L,leap=t,B=gap,n=n,passo=.01,
                                errore_dft=max(x[2] for x in ro),errore_look=err)
            temp.replace(dest)
            print(time.strftime('%FT%TZ',time.gmtime()),dest.name,round(time.monotonic()-t0,1),flush=True)
            G.clear()
            del ro
        del sp
if __name__=='__main__':
    loop(['c1','c2','vera'])
    loop(['rumore'])
