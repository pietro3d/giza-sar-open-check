"""Lettura della tavola a colori e maschere delle annotazioni. RGB nel PDF, origine in alto a sinistra."""
from pathlib import Path
from functools import lru_cache
import csv
import json
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt, binary_dilation
from scipy.spatial import cKDTree

ROOT = Path(__file__).resolve().parent
DEST = ROOT/'misure'
FIG = ROOT/'figure'
FIG.mkdir(exist_ok=True)
# x iniziale, y iniziale, x finale esclusa, y finale esclusa. Tutte le coordinate partono da 0.
CAMPI = {24:(1572,180,2581,1081), 25:(1649,9,2385,677), 26:(2297,9,3361,573),
         27:(1189,104,2154,786), 28:(930,21,1372,582), 37:(1136,94,2567,847)}
MISTI = {24:(0,87,1307,1156), 25:(817,1,1565,669), 26:(1153,5,2205,569),
         27:(101,97,1070,741), 28:(247,12,689,573)}
BOX = [(322,244,253,169), (389,375,291,192), (348,460,401,266)]


def tabella(nome, righe):
    with (DEST/nome).open('w',newline='') as stream:
        out=csv.DictWriter(stream, fieldnames=righe[0],lineterminator='\n')
        out.writeheader()
        out.writerows(righe)


def salva(nome,ris):
    (DEST/nome).write_text(json.dumps(ris,indent=2,ensure_ascii=False,allow_nan=False,
                                     default=lambda z: np.asarray(z).tolist())+'\n')


@lru_cache(None)
def raster(k):
    return np.asarray(Image.open(ROOT/f'raster/{k}.png').convert('RGB'))


def pannello(k,misto=False):
    x,y,x1,y1=(MISTI if misto else CAMPI)[k]
    return raster(k)[y:y1,x:x1]


@lru_cache(None)
def scala(k=24):
    if k==37:
        rgb=raster(37)[107:840,2595:2614]
    else:
        rgb=raster(24)[179:1084,2606:2633]
    b=np.median(rgb,axis=1)[::-1]
    if k==24:  # Evita la cornice inferiore e superiore. L'asse rimane 0..1.
        b[:4]=b[4]
        b[-3:]=b[-4]
    return b


def leggi(im, barra):
    d,j=cKDTree(barra).query(im,workers=4)
    return j/(len(barra)-1),d


def segni(k,d):
    y,x=np.indices(d.shape)
    male=(np.minimum(y,d.shape[0]-1-y)<5)|(np.minimum(x,d.shape[1]-1-x)<5)
    if k==24:
        for X,Y,L,H in BOX:
            dx=np.abs(x-X-L/2)-L/2
            dy=np.abs(y-Y-H/2)-H/2
            male |= (dx<6)&(dy<6)&((dx>-6)|(dy>-6))
        for X,Y in [(354,291),(417,529),(379,682)]:
            male |= (abs(x-X)<24)&(abs(y-Y)<36)
        for X,Y in [(229,329),(637,695)]:
            male |= ((abs(x-X)<4)&(y<Y+4))|((abs(y-Y)<4)&(x<X+4))
    if k==27:
        r,g,b=pannello(27).transpose(2,0,1)
        male |= binary_dilation(((r>200)&(g<90)&(b<100)&(x<640))|
                                ((r>200)&(g>200)&(b<60)&(x<640))|
                                ((r>220)&(g>220)&(b>220)),iterations=2)
    return male


def campo(k):
    with np.load(DEST/f'campo{k}.npz') as c:
        return c['v'].astype(float),c['valido']


def riempi(v,ok):
    """Solo per la stima del registro, le derivate e i grafici, mai per il contrasto sui vani."""
    return v[tuple(distance_transform_edt(~ok,return_indices=True,return_distances=False))]


def tv():
    with np.load(ROOT/'conferenze/tvcity24b.npz') as dat:
        return np.pad(dat['v'],((1,0),(0,0)),constant_values=np.nan)


def main():
    righe=[]
    for k in CAMPI:
        rgb=pannello(k)
        v,d=leggi(rgb,scala(k))
        area=~segni(k,d)
        valido=area&(d<=30)
        alt,_=leggi(rgb,scala(24 if k==37 else 37))
        np.savez_compressed(DEST/f'campo{k}.npz',v=v.astype('f'),valido=valido,d=d.astype('f'))
        righe.append(dict(fig=k, nx=v.shape[1], ny=v.shape[0], frazione_valida=valido.mean(),
                          residuo_RGB_med=np.median(d[area]), residuo_RGB_p95=np.percentile(d[area],95),
                          variazione_altra_barra_p95=np.percentile(abs(alt-v)[valido],95),
                          media=v[valido].mean(),q05=np.percentile(v[valido],5),q95=np.percentile(v[valido],95),
                          quota_max_colonna_gt09=(np.where(valido,v,0).max(axis=0)>.9).mean()))
    tabella('colori.csv',righe)
    tabella('barra.csv',[dict(u=i/(len(scala())-1),R=r,G=g,B=b) for i,(r,g,b) in enumerate(scala())])
    salva('ritagli.json',dict(campi=CAMPI,misti=MISTI,box_xywh=BOX))


if __name__=='__main__':
    main()
