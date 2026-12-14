"""Lettura delle sagome sotto i disegni e replica del confronto a ±8 m della prova 49."""
from functools import lru_cache
import json
import numpy as np
from matplotlib.path import Path
from scipy.ndimage import map_coordinates
from campi import DEST, MISTI, campo, tv, salva, tabella
from registro import punti
from piena import P49, tetto
from fuoco import sagoma, NOMI

# Poligoni interni manuali nei raster interi, prima della registrazione. x,y in pixel.
POLI = {
    24: {'Re':[(583,599),(606,599),(606,626),(583,626)],
         'Regina':[(641,725),(653,718),(665,725),(665,747),(641,747)],
         'Galleria':[(680,605),(845,682),(845,718),(680,641)],
         'Sotterranea':[(624,1016),(666,1016),(666,1029),(624,1029)]},
    25: {'Re':[(1065,457),(1140,457),(1140,533),(1065,533)]},
    26: {'Regina':[(1415,267),(1468,227),(1514,267),(1514,366),(1415,366)]},
    27: {'Sotterranea':[(418,638),(492,638),(492,663),(418,663)],
         'Grotta':[(820,383),(849,383),(849,393),(820,393)]},
    28: {'Re':[(448,409),(550,409),(550,524),(448,524)]}
}
PX_M=5.48   # 274 px per 50 m nella figura 24a
XC,YO=653.5,864.


@lru_cache(None)
def registro():
    return json.loads((DEST/'registro.json').read_text())


def al_campo(k,x,y):
    v=registro()['sovrapposte'][str(k)]['x0_y0_sx_sy']
    u,t=MISTI[k][:2]
    return punti(v,x-u,y-t)


def in24(k,x,y):
    if k==24:
        return x,y
    return punti(registro()['dettagli'][str(k)]['x0_y0_sx_sy'],x,y)


def in_schema(n,z):
    return al_campo(24,XC+n*PX_M,YO-z*PX_M)


def su_griglia(z,x,y,order=1):
    return map_coordinates(z,[y,x],order=order,cval=np.nan,mode='constant')


def griglia_poligono(punti):
    x,y=np.array(punti).T
    v,u=np.mgrid[y.min():y.max()+1,x.min():x.max()+1]
    sel=Path(punti).contains_points(np.c_[u.ravel(),v.ravel()],radius=-.1).reshape(u.shape)
    return u[sel].astype(float),v[sel].astype(float)


def integra():
    """Mantiene il raster dove leggibile. Nei soli buchi usa i particolari e poi il video."""
    a,ok=campo(24)
    ind=np.where(ok,24,0).astype('u1')
    y,x=np.indices(a.shape)
    for k in (25,26,27):
        v,g=campo(k)
        x0,y0,s,t=registro()['dettagli'][str(k)]['x0_y0_sx_sy']
        xx,yy=(x-x0)/s,(y-y0)/t
        use=(ind==0)&(su_griglia(g*1.,xx,yy)>.999)
        ind[use]=k
        a[use]=su_griglia(v,xx[use],yy[use])
    b=tv()
    a[ind==0]=b[ind==0]
    return a,ind


def prove(v,x,y,sy,sx):
    def tripla(i,j):
        return np.array([su_griglia(v,x+i*sx,y+(j+t)*sy) for t in (0,-8,+8)])
    def leggi(tri):
        g=np.all(np.isfinite(tri),axis=0)
        if not g.any():
            return np.full(3,np.nan),np.nan,0
        m=tri[:,g].mean(axis=1)
        return m,m[0]-(m[1]+m[2])/2,g.mean()
    m,d,c=leggi(tripla(0,0))
    spostamenti=[(i,j) for i in range(-8,9,4) for j in range(-8,9,4) if i or j]
    confinanti=np.array([leggi(tripla(i,j))[1] for i,j in spostamenti])
    piccoli=np.array([leggi(tripla(i,j))[1] for i in [-2,0,2] for j in [-2,0,2]])
    pari=np.array([leggi(tripla(i,0))[0][0] for i in range(-100,101,2) if abs(i)>=10])
    return dict(interno=m[0],sopra=m[1],sotto=m[2],differenza=d,copertura=c,
                sotto_entrambi=m[0]<min(m[1:]),sopra_entrambi=m[0]>max(m[1:]),
                copie_piu_scure=(confinanti<=d).sum(),n_copie=np.isfinite(confinanti).sum(),
                minimo_2m=np.nanmin(piccoli),massimo_2m=np.nanmax(piccoli),
                media_copie_pariquota=np.nanmean(pari),percentile_pariquota=np.nanmean(pari[np.isfinite(pari)]<=m[0])*100)


def main():
    a,ind=integra()
    np.savez_compressed(DEST/'integrata.npz',v=a.astype('f'),fonte=ind)
    raw,ok=campo(24)
    vide=tv()
    fonti=dict(integrata=a,pdf=np.where(ok,raw,np.nan),tv=vide)
    dettaglio=[]
    righe=[]
    x0,y0,sx,sy=registro()['sovrapposte']['24']['x0_y0_sx_sy']
    sx*=PX_M
    sy*=PX_M
    for nome in NOMI:
        xx,yy=griglia_poligono(POLI[24][nome])
        n,z=sagoma(nome)
        for tag,(x,y) in [('disegno',al_campo(24,xx,yy)),('prova49',in_schema(n,z))]:
            for origine,v in fonti.items():
                res=prove(v,x,y,sy,sx)
                righe.append(dict(sagoma=tag,nome=nome,campo=origine,x=x.mean(),y=y.mean(),**res))
    for k in POLI:
        v,g=campo(k)
        for nome,poly in POLI[k].items():
            xx,yy=griglia_poligono(poly)
            x,y=al_campo(k,xx,yy)
            val=su_griglia(np.where(g,v,np.nan),x,y)
            r=dict(fig=k,nome=nome,x=x.mean(),y=y.mean(),media=np.nanmean(val),
                   q10=np.nanpercentile(val,10),q90=np.nanpercentile(val,90),mediana_pannello=np.median(v[g]),
                   percentile=(v[g]<=np.nanmean(val)).mean()*100)
            if k!=28:
                u,t=in24(k,x,y)
                tx,ty=al_campo(24,*griglia_poligono(POLI[24][nome])) if nome in POLI[24] else (np.nan,np.nan)
                r.update(x24=u.mean(),y24=t.mean(),delta_N=(u.mean()-np.mean(tx))/sx,
                         delta_z=(np.mean(ty)-t.mean())/sy,
                         differenza_8m=prove(a,u,t,sy,sx)['differenza'])
            else:
                r.update(x24=None,y24=None,delta_N=None,delta_z=None,differenza_8m=None)
            dettaglio.append(r)
    tabella('vani.csv',righe)
    tabella('particolari.csv',dettaglio)
    salva('poligoni.json',POLI)
    # La camera e fasce definite rispetto a 28a, inclusa la regione sotto il pavimento.
    v,g=campo(28)
    r={}
    for nome,(i,j) in dict(interno=(409,525),sotto=(532,570),sopra=(365,402),fondo=(491,525)).items():
        y,x=np.mgrid[i:j,448:551]
        r[nome]=np.nanmean(su_griglia(np.where(g,v,np.nan),*al_campo(28,x,y)))
    salva('re28.json',r)


if __name__=='__main__':
    main()
