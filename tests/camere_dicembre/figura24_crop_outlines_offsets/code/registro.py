"""Trasformazioni da pannelli sovrapposti a campi puliti e da dettagli a 24b."""
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.optimize import least_squares
from campi import campo, MISTI, BOX, pannello, riempi, salva


def punti(v,x,y):
    return v[0]+x*v[2], v[1]+y*v[3]


def campiona(z,v,x,y):
    u,t=punti(v,x,y)
    return map_coordinates(z,[t,u],order=1,mode='nearest')


def dettaglio(k):
    """La stima usa solo la sinistra e i 2 bordi. Trattiene una striscia verticale intera."""
    m,ok=campo(k)
    a,good=campo(24)
    h,w=m.shape
    v=BOX[k-25]
    for s,step in [(8,8),(3,6),(.6,4)]:
        y,x=np.mgrid[8:h-8:step,8:w-8:step]
        xfrac,yfrac=x/w,y/h
        valido=ok[y,x] & ((xfrac<.44)|(xfrac>.68)) & (campiona(good*1.,v,xfrac,yfrac)>.99)
        z=gaussian_filter(riempi(a,good),s)
        target=gaussian_filter(riempi(m,ok),(s*h/v[3],s*w/v[2]))[y,x][valido]
        xx,yy=xfrac[valido],yfrac[valido]
        def scarto(v):
            u=campiona(z,v,xx,yy)
            return (u-u.mean())/u.std()-(target-target.mean())/target.std()
        v=least_squares(scarto,v,loss='soft_l1',f_scale=.2).x
    v=v/np.array([1,1,w,h])
    y,x=np.indices(m.shape)
    keep=ok&(campiona(good*1.,v,x,y)>.99)
    val=keep&(x/w>=.44)&(x/w<=.68)
    z=campiona(a,v,x,y)
    return dict(x0_y0_sx_sy=v, estensione=[v[2]*w,v[3]*h], r=np.corrcoef(m[keep],z[keep])[0,1],
                r_test=np.corrcoef(m[val],z[val])[0,1],p95_abs_test=np.percentile(abs(m[val]-z[val]),95),
                n_test=val.sum(),slope_intercept=np.polyfit(z[keep],m[keep],1))


def sovrapposta(k):
    """Da pixel locali nel pannello misto a pixel locali in quello pulito. Si stima sulla cromaticità."""
    dst=pannello(k,True)/255
    src=pannello(k)/255
    h,w=dst.shape[:2]
    H,W=src.shape[:2]
    _,ok=campo(k)
    v=[0,0,W,H]
    stime=[]
    for s,step in [(7,6),(2,5),(.6,4)]:
        y,x=np.mgrid[8:h-8:step,8:w-8:step]
        if k==24:
            # Tinte del disegno separate per fondo, pietra e terreno
            pietra=(np.abs(x-653)<(y+32)*.78-28)&(y<720)
            fondo=(np.abs(x-653)>(y+32)*.78+35)&(y<720)
            terreno=(y>806)&(y<1018)
            gruppi=pietra*1+fondo*2+terreno*3
        elif k==27:
            gruppi=(y<260)*1+(y>310)*2
        else:
            gruppi=np.ones_like(y)
        use=(gruppi>0)&(campiona(ok*1.,v,x/w,y/h)>.99)
        gruppi,y,x=gruppi[use],y[use],x[use]
        fondi=[gruppi==l for l in np.unique(gruppi)]
        def croma(q):
            q=q-q.mean(axis=1,keepdims=True)
            for sel in fondi:
                q[sel]-=q[sel].mean(axis=0)
            return q
        t=croma(gaussian_filter(dst,(s,s,0))[y,x])
        base=gaussian_filter(src,(s*H/h,s*W/w,0))
        xx,yy=x/w,y/h
        def costo(v,info=False):
            u=croma(np.stack([campiona(c,v,xx,yy) for c in base.transpose(2,0,1)],axis=1))
            alpha=(u*t).sum()/(u*u).sum()
            if info:
                return dict(sigma=s,r=np.corrcoef(u.ravel(),t.ravel())[0,1],peso=alpha,
                            x0_y0_sx_sy=v/np.array([1,1,w,h]))
            return (t-u*alpha).ravel()
        v=least_squares(costo,v,loss='soft_l1',f_scale=.025,max_nfev=60).x
        stime.append(costo(v,True))
    # Il filtro intermedio evita il tratteggio sottile e conserva i particolari.
    return dict(x0_y0_sx_sy=stime[1]['x0_y0_sx_sy'],stime=stime)


def main():
    det={k:dettaglio(k) for k in (25,26,27)}
    sov={k:sovrapposta(k) for k in MISTI}
    assert min(d['r_test'] for d in det.values())>.97
    # Incroci bianchi grafici visibili in entrambe le versioni della 24
    reg=sov[24]['x0_y0_sx_sy']
    test=[]
    for x,y,a,b in [(301,541,229,329),(831,1045,637,695)]:
        u,v=punti(reg,x,y-87)
        test.append(dict(incrocio=[x,y],pred=[u,v],letto=[a,b],errore=np.hypot(u-a,v-b)))
    salva('registro.json',dict(dettagli=det,sovrapposte=sov,incroci24=test))


if __name__=='__main__':
    main()
