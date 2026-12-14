"""Confronto diretto con i rettangoli di lettura 46."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
D=Path(__file__).resolve().parents[1]
OUT=D/'esiti'
base=Path('ARCHIVIO/46_banco_k1700_20261206')
with np.load(base/'sua_figura/matrice_P10.npz') as f:
    b=f['M'][:,:88].astype(float)
b[b<.02*.0254]=0
b[:,0]=0
with np.load(OUT/'intera_vera.npz') as f:
    a=f['replica'][:,3:91]
with np.load(base/'mappe/manu_intera_F1_W1300.npz') as f:
    old=f['0.3_1_10'][:,5:93]
fig,axes=plt.subplots(3,1,figsize=(12,9))
fig.patch.set_facecolor('#f6f7f8')
fig.subplots_adjust(left=.085,right=.963,bottom=.15,top=.825,hspace=.45)
fig.text(.032,.94,'Osiride  /  La stessa figura, lungo tutta la linea',weight='bold',size=20,color='#15283a')
fig.text(.032,.895,'X50   •   2 Hz, passo 1 Hz, W = 1.300, b/a > 0,30, P = 10. Alle quote della figura corrispondono quote della replica più profonde di 2,5 m.',size=10,color='#374b5e')
for n,(ax,m,t) in enumerate(zip(axes,[b,old,a],['Manu   /   4 dicembre, valori letti dai colori','Replica del 6 dicembre   /   1.772,85 Hz, 1.699 coppie, primo passo 0,01 pixel','Replica del 12 dicembre   /   850 Hz, 1.701 coppie, primo passo 0,0001 pixel'])):
    im=ax.imshow(m.T,extent=[-.5,148.5,44,0],cmap='magma',interpolation='nearest',vmin=0,vmax=m.max(),aspect='auto')
    ax.set_xticks([0,10,20,29,40,50,60,70,80,90,101,110,120,130,140,148])
    ax.set_yticks([0,10,20,30,40])
    ax.set_title(t,fontsize=11.5,weight='bold',loc='left',pad=8)
    ax.set_ylabel('Quota (m)',fontsize=10)
    ax.axvline(100.5,ls=':',lw=1,color='#88cbde')
    ax.tick_params(labelsize=9,length=2,color='#445')
    if n==2: ax.set_xlabel('Posizione su GCF5–GCF6',size=10)
fig.text(.032,.054,'Il tratteggio divide P0–100 e P101–148. Scala di colore da 0 al massimo di ciascuna mappa. Il confronto riguarda forma e posizione.',size=10.4,color='#324e60')
fig.text(.032,.024,'Ritaglio di 46   /   149 × 88 celle, quote di Manu 0,25–43,75 m, quote della replica 2,75–46,25 m. La correzione verticale è ipotetica.',size=10.4,color='#324e60')
fig.savefig(OUT/'intera.png',dpi=122)
