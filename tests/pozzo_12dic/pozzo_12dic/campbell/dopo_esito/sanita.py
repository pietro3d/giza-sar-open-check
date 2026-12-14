"""Prova di sanita: catena di prova_campbell.py puntata su Osiride, linea di 61 m centrata su P135 di GCF5-GCF6."""
import sys, time, json
import numpy as np
R='.'
sys.path.insert(0,R+'/campbell')
import prova_campbell as C
from funzioni import pixel_linea, punti_enu
from filtri import linea, apertura
from funzioni import geometric_median
passo=float(sys.argv[1]); c0=int(sys.argv[2]) if len(sys.argv)>2 else 135
C.PASSO=passo
S=C.S
t=np.arange(c0-30,c0+31,dtype=float)
centro=np.rint(pixel_linea(t)).astype(int)
tf=np.linspace(t[0],t[-1],10)
e=punti_enu(tf)
d=punti_enu([147.685])[0]-punti_enu([0.])[0]; d[2]=0; d/=np.linalg.norm(d)
perp=np.array([-d[1],d[0],0.])
base=pixel_linea(tf)
f1=np.stack([np.rint(base+S.proietta(e+s*5.*perp)-S.proietta(e)).astype(int) for s in (+1,-1)])
centri=np.vstack([centro,f1.reshape(-1,2)])
print('centri az,range P30',centri[30],'flank0',centri[61],centri[71])
t0=time.time()
slc=C.striscia(centri[:,1].min()-64,centri[:,1].max()+64,False)
y,err,errfft=C.banca(slc,centri,C.SPAN)
del slc
print('tracking',round(time.time()-t0),'s',err,errfft)
side=geometric_median(y[:,61:,:2].reshape(-1,2,10,2)).mean(axis=1)
q=(y[:,:61,:2]-side[:,None])*S.passo
sc=C.GEOM.scala(punti_enu(t),C.GEOM.tempo_orbita(np.array([0.])))
kz=-2*np.pi*S.T/S.banda/sc*(np.arange(C.SPAN+1)-C.SPAN/2)
s,b=linea(q,kz,C.Z,C.W)
v=np.max(s,axis=2,where=b>C.BA,initial=0)
np.savez_compressed(f'campbell/dopo_esito/sanita_{passo}_{c0}.npz',y=y,q=q,v=v,s_open=s.max(2),centri=centri)
for P in (10,5):
    m=np.where(apertura(v>0,P,0),v,0)
    L=C.lettura(m)
    nz=np.argwhere(m>0)
    print('P',P,'celle',len(nz),json.dumps({k:L[k] for k in ('esito','somma_centrale','ovest','est','picco','posizione','z_m')}))
    if len(nz):
        pos=sorted(set(nz[:,0])); print('  posizioni accese (P assoluti)',[int(p+t[0]) for p in pos])
        zs=C.Z[sorted(set(nz[:,1]))]; print('  quote',zs.min(),zs.max(),len(zs))
