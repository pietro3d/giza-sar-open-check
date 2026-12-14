"""Confronto a coordinate nominali con l'immagine X50 letta in 46."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import rankdata
D=Path(__file__).resolve().parents[1]
OUT=D/'esiti'
src=Path('ARCHIVIO/46_banco_k1700_20261206/sua_figura/matrice_P10.npz')
def carica(d,k):
    with np.load(OUT/f'{d}.npz') as f:
        return f[k][9:]
with np.load(src) as f:
    M=f['M'][101:,2:]
M=np.where(M>=.02*.0254,M,0.)
g=carica('griglia_vera','G_vera_P10')
a=carica('interno_vera','A_vera_P10')
for step in [0,5]:
    r=rankdata(g[:,step:step+93])
    v=rankdata(M[:,:93])
    print('Spearman',step/2,np.corrcoef(r,v)[0,1])
maps=[M,a,g,*(carica('griglia_controlli',f'G_{s}_P10') for s in ('c1','c2','rumore'))]
tit=['Manu  /  4 dicembre','Replica  /  passo 0,01 px','Replica  /  passo 0,0001 px',
    'C1   ·   138 m nord','C2   ·   85 m nord','Fasi casuali   ·   seme 4']
fig,axes=plt.subplots(2,3,figsize=(12,8))
fig.patch.set_facecolor('#f6f7f8')
fig.subplots_adjust(left=.08,right=.904,bottom=.15,top=.8,wspace=.10,hspace=.38)
fig.text(.032,.93,'Osiride  /  Il gruppo ritrovato a 2 Hz',weight='bold',size=21,color='#15283a')
fig.text(.032,.874,'X50   •   GCF5–GCF6   /   1.701 coppie, leap 1 Hz, W = 1.300, b/a > 0,30, P = 10. Maschera della replica 850 Hz.',size=11,color='#374b5e')
for n,(ax,m,t) in enumerate(zip(axes.ravel(),maps,tit)):
    im=ax.imshow(m.T,extent=[100.5,148.5,50,1],cmap='magma',interpolation='nearest',vmin=0,vmax=.012,aspect='auto')
    ax.set_xticks([101,110,120,130,140,148])
    ax.set_yticks([1,10,20,30,40,50])
    ax.set_title(t,fontsize=12,weight='bold',pad=10)
    if n%3: ax.tick_params(labelleft=False)
    else: ax.set_ylabel('Profondità apparente (m)',fontsize=11)
    if n>=3: ax.set_xlabel('Posizione lungo la linea',size=9)
    for x in (121.5,127.5):
        ax.axvline(x,ls=':',lw=.85,color='#88cbde')
    ax.tick_params(labelsize=9,length=2,color='#445')
ca=fig.add_axes([.925,.305,.014,.37])
fig.colorbar(im,cax=ca,format='%.3f')
ca.set_title('Valore',fontsize=9)
fig.text(.032,.060,'Quote senza traslazione. In alto a sinistra la lettura dei colori, con fuoco a 2 strati. Le 5 repliche hanno 1 strato.',size=10.5,color='#324e60')
fig.text(.032,.026,'I controlli in basso usano il passo fine. I tratteggi separano il fondo P101–121 e il bersaglio P128–148 dalla fascia centrale.',size=10.5,color='#324e60')
assert max(m.max() for m in maps)<=.012
fig.savefig(OUT/'raffronto.png',dpi=128)
