"""Confronto fra serie, stessa scala per ognuna delle 2 righe."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from matplotlib.ticker import FormatStrFormatter

D=Path(__file__).resolve().parents[1]
OUT=D/'esiti'
def figura():
    dati={}
    for fase in ('controlli','vera'):
        with np.load(OUT/f'interno_{fase}.npz') as f:
            dati.update({k:f[k] for k in f.files})
    fig,ax=plt.subplots(2,4,figsize=(14,7.7))
    fig.patch.set_facecolor('#f6f7f8')
    fig.subplots_adjust(left=.085,right=.92,bottom=.15,top=.81,wspace=.115,hspace=.28)
    fig.text(.028,.935,'Osiride  /  Il confronto oltre P100',weight='bold',size=21,color='#15283a')
    fig.text(.028,.879,'ICEYE X50   •   2 giugno 2025   /   850 Hz, passo 1 Hz, 1.701 coppie, W = 1.300, b/a > 0,30, supporto P = 10',size=12,color='#374b5e')
    for i,(tag,gap,vm) in enumerate([('A','2',.011),('B','88,57',.51)]):
        for j,(serie,tit) in enumerate([('vera','GCF5–GCF6'),('c1','C1   ·   138 m nord'),('c2','C2   ·   85 m nord'),('rumore','Fasi casuali   ·   seme 4')]):
            a=ax[i,j]
            v=dati[f'{tag}_{serie}_P10'][9:].T
            im=a.imshow(v,extent=[100.5,148.5,50,1],cmap='magma',interpolation='nearest',vmin=0,vmax=vm,aspect='auto')
            a.set_xticks([101,110,120,130,140,148])
            a.tick_params(labelsize=9,length=2,color='#445')
            a.set_yticks([1,10,20,30,40,50])
            if i==0: a.set_title(tit,fontsize=12,weight='bold',pad=10)
            if j: a.tick_params(labelleft=False)
            else: a.set_ylabel(f'B = {gap} Hz\nProfondità apparente (m)',fontsize=11,labelpad=10)
            for x in (121.5,127.5):
                a.axvline(x,ls=':',lw=.85,color='#88cbde')
            for x,y,z0,z1 in ((137,143,5.3,8.2),(134,143,19.3,22.1),(131,143,28.2,33.5)):
                a.add_patch(Rectangle((x-.5,z0),y-x+1,z1-z0,facecolor='none',edgecolor='#76efd8',lw=.8))
            a.set_xlim(100.5,148.5)
            if i: a.set_xlabel('Posizione lungo la linea',size=9)
        b=ax[i,3].get_position()
        ca=fig.add_axes([.935,b.y0,.012,b.height])
        cb=fig.colorbar(im,cax=ca,format=FormatStrFormatter('%.3f' if i==0 else '%.2f'))
        cb.ax.tick_params(labelsize=9)
        ca.set_title('R² agg.',fontsize=9)
    fig.text(.028,.052,'A sinistra del primo tratteggio il fondo P101–121, a destra del secondo il bersaglio P128–148. In verde i 3 livelli della figura 07.',size=11,color='#324e60')
    fig.text(.028,.019,'Scala comune entro ciascuna riga. Il nero vale 0 e comprende le celle escluse dai filtri.',size=10,color='#324e60')
    fig.savefig(OUT/'interno.png',dpi=145)
if __name__=='__main__': figura()
