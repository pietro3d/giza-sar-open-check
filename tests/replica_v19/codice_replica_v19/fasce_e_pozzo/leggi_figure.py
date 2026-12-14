"""Legge le figure pubblicate da Seyfzadeh/Grassi (archivio del 22/11) e le riporta a matrici valore(profondita, posizione).
Valori ricavati dai colori con la barra della figura stessa: lettura approssimata, non i dati originali."""
import numpy as np
from PIL import Image
A='/home/pietro/giza_sar_per_codex/28_seyfzadeh_validazione_20261122/archivio_pubblicato_20261122/'
FIG={ # nome: (file, zmax m, n posizioni, vmax barra)
 'osiride_1_K295_W175_P8':('MAnu-OS-1-1.png',50,149,0.3022),
 'osiride_2_K3360_W1990_P1':('Manu-OS-2-1.jpeg',100,149,0.0088),
 'osiride_3_K3360_W1990_P8':('Manu-OS-3-1.jpeg',100,149,0.0088),
 'chefren_est_K295_W175_P8':('Khafre_East_K295_W175_P8_OwnScale.png',50,217,None),
 'chefren_ovest_K295_W175_P7':('Khafre_West_K295_W175_P7_OwnScale.png',50,217,None),
}
def bbox(im):
    dark=im.sum(2)<150
    H,W=dark.shape
    # il riquadro del grafico: la piu grande fascia di colonne/righe quasi tutte scure
    cf=dark.mean(0); rf=dark.mean(1)
    cols=np.where(cf>0.45)[0]; rows=np.where(rf>0.45)[0]
    # tiene il blocco contiguo piu lungo
    def lungo(ix):
        best=(0,0); s=ix[0]; p=ix[0]
        for v in ix[1:]:
            if v!=p+1:
                if p-s>best[1]-best[0]: best=(s,p)
                s=v
            p=v
        if p-s>best[1]-best[0]: best=(s,p)
        return best
    x0,x1=lungo(cols); y0,y1=lungo(rows)
    return x0,x1+1,y0,y1+1
def barra(im,x1,y0,y1):
    H,W,_=im.shape
    for x in range(x1+8,W-6):
        col=im[y0+6:y1-6,x,:]; n=len(col)
        if col[:n//20].mean()>170 and col[-n//20:].mean()<45 and 60<col[n//2-5:n//2+5].mean()<200 and col[n//2-5:n//2+5,0].mean()>col[n//2-5:n//2+5,1].mean()+40:
            return x+14
    raise SystemExit('barra dei colori non trovata: bbox %s'%((x1,y0,y1),))
def leggi(nome):
    f,zmax,npos,vmax=FIG[nome]
    im=np.asarray(Image.open(A+f).convert('RGB')).astype(float)
    x0,x1,y0,y1=bbox(im); bx=barra(im,x1,y0,y1)
    bar=im[y0+2:y1-2,bx,:]; lut=bar[::3]; lv=np.linspace(1,0,bar.shape[0])[::3]
    P=im[y0:y1,x0:x1,:]; V=np.empty(P.shape[:2])
    for r in range(0,P.shape[0],48):
        b=P[r:r+48]; d=((b[:,:,None,:]-lut[None,None,:,:])**2).sum(-1); V[r:r+48]=lv[d.argmin(-1)]
    V-=V.min()
    V=np.clip(V,0,None)
    return V,(x0,x1,y0,y1,bx),zmax,npos
if __name__=='__main__':
    for n in FIG:
        V,bb,zmax,npos=leggi(n); print(n,bb,V.shape,'quota di area >0.07 della scala: %.1f%%'%(100*(V>0.07).mean()))
