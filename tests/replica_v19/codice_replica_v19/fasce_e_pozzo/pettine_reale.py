"""Prova A: sui tracciamenti REALI della prova del 23/9 (Capella 16/9/2024, K=50 coppie, 59x61 nodi sulla piramide)
si applicano il cancello a ellissi (eq. 46-55) e il fuoco in profondita (eq. 36-44) del documento BiondiProtocol.
Domanda: la quota a cui una finestra va a fuoco e' decisa dal numero di giri m dell'ellisse (z = m * passo)?
Nessuna taratura: la profondita resta in unita zeta = z / lambda_eff."""
import sys, json, numpy as np
sys.path.insert(0,'/home/pietro/giza_sar_per_codex/03_codice/cheope_calibrazione')
from biondistyle_20260923 import chain
K,W=chain.K,chain.W
SRC='/home/pietro/giza_sar_per_codex/13_biondistyle_camere_20260923/0916/fine_tracking_sign%+d.npz'
def gate(Qpx):
    """Qpx (W,2) in pixel. Restituisce (m*, adjR2, b/a, b) sul miglior modo 1..6."""
    n=np.arange(W); best=(0,-9,0,0)
    sst=((Qpx-Qpx.mean(0))**2).sum()
    if sst<=0: return best
    for m in range(1,7):
        th=2*np.pi*m*n/W; H=np.column_stack((np.ones(W),np.cos(th),np.sin(th)))
        C,_,_,_=np.linalg.lstsq(H,Qpx,rcond=None); sse=((Qpx-H@C)**2).sum()
        r2=1-sse/sst; adj=1-(1-r2)*(2*W-1)/(2*W-6-1)
        if adj>best[1]:
            a,b=np.linalg.svd(C[1:].T,compute_uv=False); best=(m,adj,b/a if a>0 else 0,b)
    return best
def main(sign):
    d=dict(np.load(SRC%sign,allow_pickle=True)); y=d['P1_Y_m']
    az,rg=float(d['azimuth_spacing_m']),float(d['range_spacing_m'])
    off=chain.arc_offsets(chain.GRID_STEP[0]*az,chain.GRID_STEP[1]*rg)
    q=y-chain.nuisance(y,off)                                  # (K,Ni,Nj,2) metri
    scale,_=chain.steering_scale('0916',(d['P1_ref_s']+d['P1_off_s'])/2,d['rows_native'],d['cols_native'])
    Ni,Nj=q.shape[1:3]
    rec=[]   # per ogni finestra accettata: m, zeta del massimo, zeta prevista
    prof=None; nacc=0; ntot=0
    for i in range(Ni):
        for j in range(Nj):
            qq=q[:,i,j,:]
            if not np.isfinite(qq).all(): continue
            s=scale[i,j]; ds=np.median(np.diff(s))
            z1=2*np.pi/(W*abs(ds))                              # passo previsto del pettine in zeta
            zeta=np.linspace(0,7.5*z1,601)[1:]
            ph=np.outer(zeta,s); c,sn=np.cos(ph),np.sin(ph)
            for w in range(K-W+1):
                ntot+=1
                Qm=qq[w:w+W]; m,adj,ba,b=gate(Qm/np.array([az,rg]))
                if not (adj>=0.25 and ba>=0.10): continue      # soglia b>=0,005 px tolta: i nostri spostamenti sono 0,0006-0,0023 px rms
                nacc+=1
                X=np.stack((c[:,w:w+W],sn[:,w:w+W]),axis=2)       # (Z,W,2)
                B=np.linalg.pinv(X)@Qm                           # (Z,2,2)
                sse=((Qm[None]-X@B)**2).sum((1,2)); sst=((Qm-Qm.mean(0))**2).sum()
                adjz=1-(sse/sst)*(2*W-1)/(2*W-4-1)
                k=int(np.argmax(adjz)); rec.append((m,zeta[k]/z1,adjz[k]))
                p=np.clip(adjz,0,None); prof=p if prof is None else prof+p
    rec=np.array(rec).reshape(-1,3)
    out={'segno':sign,'finestre':ntot,'accettate':nacc}
    print(f"\nsegno {sign:+d}: finestre {ntot}, accettate dal cancello {nacc} ({100*nacc/ntot:.1f}%)")
    print(' m  finestre  quota del fuoco / passo: mediana  [10%, 90%]   entro +-0,25 da m')
    for m in range(1,7):
        r=rec[rec[:,0]==m]
        if len(r)==0: continue
        v=r[:,1]; print(f' {m}   {len(r):6d}   {np.median(v):22.2f}  [{np.percentile(v,10):.2f}, {np.percentile(v,90):.2f}]   {100*(np.abs(v-m)<=0.25).mean():5.1f}%')
        out[f'm{m}']={'n':int(len(r)),'mediana':float(np.median(v)),'p10':float(np.percentile(v,10)),'p90':float(np.percentile(v,90)),'entro_025':float((np.abs(v-m)<=0.25).mean())}
    tot=(np.abs(rec[:,1]-rec[:,0])<=0.25).mean(); print(f' tutte: {100*tot:.1f}% delle finestre accettate va a fuoco entro +-0,25 passi da m intero')
    out['tutte_entro_025']=float(tot)
    np.save(f'profilo_reale_segno{sign:+d}.npy',prof/nacc)
    return out
if __name__=='__main__':
    json.dump([main(+1),main(-1)],open('pettine_reale.json','w'),indent=1)
