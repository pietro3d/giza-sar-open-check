import numpy as np, json
from leggi_figure import FIG, leggi
rng=np.random.default_rng(1)
def profilo(V,zmax,passo=0.5,zlim=None):
    n=int((zlim or zmax)/passo); h=V.shape[0]/zmax
    return np.array([V[int(i*passo*h):int((i+1)*passo*h)].mean() for i in range(n)])
def detrend(p,w=31):
    k=np.ones(w)/w; pad=np.pad(p,w//2,mode='edge'); return p-np.convolve(pad,k,'valid')
def nullcorr(a,b,n=4000):
    r=np.corrcoef(a,b)[0,1]; c=[np.corrcoef(a,np.roll(b,s))[0,1] for s in rng.integers(6,len(b)-6,n)]
    return r,float((np.array(c)>=r).mean())
D={}
for nome in FIG:
    V,bb,zmax,npos=leggi(nome); D[nome]=(V,zmax,npos)
    p=profilo(V,zmax); d=detrend(p)
    ac=[np.corrcoef(d[:-l],d[l:])[0,1] for l in range(1,int(30/0.5))]
    # massimi dell'autocorrelazione oltre i 4 m
    lag=[(l+1)*0.5 for l in range(len(ac))]
    pk=[(lag[i],ac[i]) for i in range(8,len(ac)-1) if ac[i]>ac[i-1] and ac[i]>ac[i+1] and ac[i]>0.15]
    # quote dei massimi del profilo
    mx=[(i+0.5)*0.5 for i in range(1,len(p)-1) if p[i]>p[i-1] and p[i]>p[i+1] and d[i]>d.std()*0.8]
    print(f'\n{nome}\n  quote dei massimi del profilo medio (m): '+' '.join(f'{x:.1f}' for x in mx))
    print('  ritardi con autocorrelazione alta (m, r): '+' '.join(f'{a:.1f}:{b:+.2f}' for a,b in pk[:8]))
    # meta ovest contro meta est della stessa linea
    w=V.shape[1]//2; a=detrend(profilo(V[:,:w],zmax)); b=detrend(profilo(V[:,w:],zmax)); r,pv=nullcorr(a,b)
    print(f'  meta sinistra contro meta destra della linea: r={r:+.2f}, quota di spostamenti casuali con r uguale o maggiore: {pv:.3f}')
print('\n== linee diverse, stessa ricetta (0-50 m, passo 0,5 m)')
k=list(FIG)
for i in range(len(k)):
    for j in range(i+1,len(k)):
        a=detrend(profilo(D[k[i]][0],D[k[i]][1],zlim=50)); b=detrend(profilo(D[k[j]][0],D[k[j]][1],zlim=50)); r,pv=nullcorr(a,b)
        print(f'  {k[i]:28s} x {k[j]:28s} r={r:+.2f}  p={pv:.3f}')
