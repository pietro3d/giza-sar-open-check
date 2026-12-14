"""Diagnostica spaziale del campo. I periodi stimano scale grafiche, non la risposta a un bersaglio."""
import json
import numpy as np
from scipy.ndimage import map_coordinates
from scipy.signal import find_peaks
from scipy.fft import rfft, irfft
from campi import DEST, pannello, campo, riempi, salva


def bordi(k,asse=0,limiti=(2.1,45)):
    """Picco della modulazione della variazione RGB, con taglio dei bordi molto netti."""
    rgb=pannello(k).astype(float)
    v=abs(np.diff(rgb,axis=asse)).sum(axis=-1)
    p=np.minimum(30.,v).mean(axis=1-asse)
    p=np.minimum(p,np.percentile(p,98))
    a=abs(rfft((p-p.mean())*np.hanning(len(p)),n=64*len(p)))
    f=np.fft.rfftfreq(64*len(p))
    ix=find_peaks(a)[0]
    ix=ix[(f[ix]>=1/limiti[1])&(f[ix]<=1/limiti[0])]
    j=ix[np.argsort(-a[ix])][:5]
    return (1/f[j]).tolist()


def serie(q,mask,kmax):
    """Correlazione normalizzata delle differenze, sottratta la media della singola transizione."""
    d=np.diff(q,axis=0)
    valido=mask[1:]&mask[:-1]
    d=(d-(d*valido).sum(axis=1,keepdims=True)/np.maximum(1,valido.sum(axis=1,keepdims=True)))*valido
    n=len(d)
    f=rfft(d,n=2*n,axis=0)
    c=irfft((abs(f)**2).sum(axis=1),n=2*n)[:kmax+1]
    return c/c[0]


def stima(m,ok):
    return [serie(m.T,ok.T,90),serie(m,ok,40)]


def griglia24():
    # 250 intervalli verticali suggeriti dai cambi di colore, 979 colonne dalla 37.
    a,good=campo(24)
    y,x=np.mgrid[:250,:979]
    coord=[(y+.5)*900/250,x*1008/978]
    return map_coordinates(a,coord,order=1),map_coordinates(good*1.,coord,order=1)>.999


def griglia37():
    a,ok=campo(37)
    rgb=pannello(37)
    rip=[(np.diff(rgb,axis=i)==0).all(axis=2).mean(axis=1-i) for i in [0,1]]
    sel=np.ix_(*(np.r_[True,t<.90] for t in rip))
    return a[sel],ok[sel],[[int((u>=s).sum()) for s in [.85,.9,.95,1]] for u in rip]


def spettro_x(m,ok):
    d=np.diff(riempi(m,ok),axis=1)
    n=d.shape[1]
    p=(abs(rfft(d*np.hanning(n),axis=1,n=n*16))**2).mean(axis=0)
    f=np.fft.rfftfreq(n*16)
    return f,10*np.log10(np.maximum(p,1e-14))


def minimi(k,lunghezza):
    f,p=spettro_x(*campo(k))
    ret=[]
    for i in range(1,7):
        ix=np.flatnonzero(abs(f*lunghezza-i)<.22)
        j=ix[p[ix].argmin()]
        vicino=(abs(abs(f*lunghezza-i)-.5)<.15)
        ret.append(dict(ordine=i,cicli_immagine=f[j]*pannello(k).shape[1],larghezza=i/f[j],
                         dB_su_fianchi=p[j]-p[vicino].mean()))
    return ret


def forma(m,ok):
    """Scala a correlazione 0,5 dopo rimozione dei profili medi. Non è una misura di PSF."""
    z=riempi(m,ok)
    # per i campi nuovi i dati sono completi all'interno del rettangolo scelto
    z=z-z.mean(axis=1,keepdims=True)-z.mean(axis=0,keepdims=True)+z.mean()
    rit=[]
    for q in (z.T,z):
        n=len(q)
        c=irfft((abs(rfft(q,n=2*n,axis=0))**2).sum(axis=1),n=2*n)[:n]
        c=c/c[0]*n/np.arange(n,0,-1)
        j=np.flatnonzero(c<.5)[0]
        rit.append(j-1+(c[j-1]-.5)/(c[j-1]-c[j]))
    return rit


def main():
    det=json.loads((DEST/'registro.json').read_text())['dettagli']
    out={}
    for k in (24,25,26,27):
        sx,sy=(1,1) if k==24 else det[str(k)]['x0_y0_sx_sy'][2:]
        bp=bordi(k,0,(3,25))
        m,ok=campo(k)
        rx=serie(m.T,ok.T,round(75/sx))
        rmin=np.argmin(rx[10:])+10
        # La stessa verifica sull'asse verticale non richiede la griglia ipotizzata.
        ry=serie(m,ok,round(75/sy))
        y0=round(3/sy)
        j=np.argmin(ry[y0:])+y0
        out[k]=dict(picchi_y=bp,passo_y_su24=bp[0]*sy,lag_x=rmin,lag_x_su24=rmin*sx,
                    lag_y=j,lag_y_su24=j*sy,r_min_y=ry[j],
                    r_min_x=rx[rmin],minimi_x=minimi(k,52/sx))
    m,ok,rip=griglia37()
    out[37]=dict(griglia=m.shape,ripetute_y_x=rip,soglie=[.85,.90,.95,1])
    out[28]=dict(picchi_x=bordi(28,1,(20,90)))
    m28,g28=campo(28)
    a=m28[6:-6,6:-6]
    s=np.linalg.svd(a-a.mean(),compute_uv=False)
    out[28]['varianza_cumulata']=(np.cumsum(s**2)/(s**2).sum())[:12]
    curve={}
    for k,(a,o) in [(24,griglia24()),(37,(m,ok))]:
        for tag,z,g in [('tutto',a,o),('sx',a[:,:480],o[:,:480]),('dx',a[:,480:],o[:,480:]),
                        ('alto',a[:len(a)//2],o[:len(a)//2]),('basso',a[len(a)//2:],o[len(a)//2:])]:
            u,v=stima(z,g)
            curve[f'f{k}_{tag}_x']=u
            curve[f'f{k}_{tag}_y']=v
            out[k][tag]=dict(lag_x=u[3:].argmin()+3,r_x=u[3:].min(),
                             lag_y=v[2:].argmin()+2,r_y=v[2:].min())
        out[k]['mezzo']=forma(a,o)
    salva('trama.json',out)
    np.savez(DEST/'autocorrelazioni.npz',**curve)


if __name__=='__main__':
    main()
