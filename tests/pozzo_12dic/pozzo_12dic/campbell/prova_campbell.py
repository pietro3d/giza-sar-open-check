"""Banco Campbell con controllo dei dati locali e salvataggio dei controlli prima della centrale."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
import numpy as np
from scipy import fft

from verifica import HERE, CACHE, NC, H, PROP, SCALE, LON, LAT, unit, inventory
from ponte import slc_data

ROOT=HERE.parent
sys.path.insert(0,str(ROOT/'prog'))
import tracking as tr
import scene
from focalizzazione import FuocoGeometrico
from funzioni import geometric_median, rumore
from filtri import linea, apertura

S=scene.Scena('X50')
GEOM=FuocoGeometrico(S,PROP)
Z=np.arange(1.25,50.,.5)
PASSO=.01
GAP,L,SPAN,W,BA,P=2.,850,1700,1300,.30,10
ANGLES=json.loads((HERE/'geometria.json').read_text())
ALIGN=json.loads((HERE/'ponte.json').read_text())
with np.load(HERE/'centri_allineati.npz') as f:
    RC={d:rc for d,rc in zip(ALIGN['parallele_m'],f['controlli'])}
    RC[0]=f['centrale']


def utc():
    return datetime.now(timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def numeri_onda(d):
    # La correzione di georegistrazione sposta il pixel, non la posizione fisica.
    az=ANGLES['proposta_azimut_gradi']
    en=np.arange(-30,31)[:,None]*unit(az)+d*unit(az-90)
    ll=en/SCALE+[LON,LAT]
    pts=np.array([scene.enu(lat,lon,H) for lon,lat in ll])
    v=GEOM.scala(pts, GEOM.tempo_orbita(np.array([0.])))
    return -2*np.pi*S.T/S.banda/v*(np.arange(SPAN+1)-SPAN/2)


def lettura(score):
    m=np.asarray(score,float)
    assert m.shape==(61,len(Z)) and np.isfinite(m).all() and (m>=0).all()
    window=m[25:36]
    a,b,c=float(window.sum()),float(m[3:14].sum()),float(m[47:58].sum())
    i,j=np.unravel_index(m.argmax(),m.shape)
    peak=float(m[i,j])
    ok=a>0 and a>=2*max(b,c) and 25<=i<=35
    hist=(Z>=13.25)&(Z<=19.25)
    centers=np.arange(len(Z)-12)
    z_sums=np.convolve(window.sum(0),np.ones(13),mode='valid')
    elsewhere=(Z[centers]>19.25)|(Z[centers+12]<13.25)
    mass=float(window[:,hist].sum())
    rival=float(z_sums[elsewhere].max())
    return dict(esito=int(ok),somma_centrale=a,ovest=b,est=c,picco=peak,
                posizione=int(i) if peak else None,z_m=float(Z[j]) if peak else None,
                picco_nella_banda_storica=bool(peak>0 and hist[j]),
                somma_banda_storica=mass,massimo_altre_bande=rival,
                supera_altre_bande=bool(mass>rival))


def fuoco(q,d):
    assert q.shape==(SPAN+1,61,2) and np.isfinite(q).all()
    if not (np.abs(q).max(axis=(0,2))>0).all():
        raise ValueError('Posizione con vettori tutti nulli')
    s,b=linea(q,numeri_onda(d),Z,W)
    v=np.max(s,axis=2,where=b>BA,initial=0)
    return np.where(apertura(v>0,P,0),v,0)


def striscia(first,end,noise):
    raw=slc_data(first,end,0,NC)
    amp=(raw[...,0]*.00039535450282336611)**4
    phase=raw[...,1]*9.5875262183254544e-05-np.pi
    del raw
    slc=(amp*np.exp(1j*phase)).T.copy()
    del amp,phase
    assert np.isfinite(slc).all() and slc.any()
    if not noise:
        return slc
    sp=fft.fft2(slc,workers=1,overwrite_x=True)
    del slc
    tmp=rumore(sp,seed=4)
    del sp
    return fft.ifft2(tmp,workers=1,overwrite_x=True)


def banca(slc,centri,span):
    # Stessi aggiornamenti delle sottoimmagini e stessi controlli numerici di prog/tracking.py.
    lo,hi=centri.min(0)-64,centri.max(0)+64
    assert slc.shape[1]==hi[1]-lo[1]
    starts=[-(span+L-1)/2+sign*GAP/2 for sign in (-1,1)]
    ro=[tr.prepara_spettro(slc,S.prf,np.arange(lo[0],hi[0]),f,L+span) for f in starts]
    tr.G.update(rel=centri-lo,L=L,ro=ro,leap=1,passo=PASSO)
    y=np.empty((span+1,len(centri),5))
    err=0.
    try:
        # Dopo 100 coppie si ricostruiscono i 2 look per limitare la deriva numerica.
        for first in range(0,span+1,100):
            i,part,e=tr.blocco((first,min(first+100,span+1)))
            y[i:i+len(part)]=part
            err=max(err,e)
    finally:
        tr.G.clear()
    assert err<1e-10 and np.isfinite(y).all()
    return y,err,max(t[2] for t in ro)


def tracking(d,prefix,folder,noise=False):
    centri=RC[d][:,::-1].copy()
    slc=striscia(centri[:,1].min()-64,centri[:,1].max()+64,noise)
    y,err,errfft=banca(slc,centri,SPAN)
    side=geometric_median(y[:,61:,:2].reshape(-1,2,10,2)).mean(axis=1)
    q=(y[:,:61,:2]-side[:,None])*S.passo
    np.savez_compressed(folder/f'{prefix}.npz',y=y,q=q,centri=centri,err=err,errfft=errfft)
    return q


def collaudo():
    assert len(RC)==7 and RC[0][30].tolist()==[12855,39866]
    assert all(c.shape==(81,2) for c in RC.values())
    assert (numeri_onda(0)[:,850]==0).all() and np.isfinite(numeri_onda(0)).all()
    blank=np.zeros((61,len(Z)))
    assert not lettura(blank)['esito']
    m=blank.copy()
    m[25:36,30]=1.
    assert lettura(m)['esito'] and lettura(m)['picco_nella_banda_storica']
    m[3:14,30]=.5
    assert lettura(m)['esito']
    m[4,30]+=.01
    assert not lettura(m)['esito']
    # Le sottoimmagini sono sintetiche. Nessun dato del bersaglio è focalizzato.
    rng=np.random.default_rng(42)
    test=rng.normal(size=(1024,128))+1j*rng.normal(size=(1024,128))
    y,err,errfft=banca(test,np.array([[128,64]]),2)
    assert y.shape==(3,1,5)
    phase=numeri_onda(0).T*16.25
    q=np.stack([np.cos(phase),.5*np.sin(phase)],axis=-1)
    check=fuoco(q,0)
    assert check.shape==blank.shape
    assert (Z[check.argmax(axis=1)]==16.25).all()
    print('Collaudo sintetico superato',err,errfft)


def run():
    missing={24,25}-set(inventory(CACHE)['righe_complete'])-set(inventory(HERE/'tile')['righe_complete'])
    if missing:
        raise SystemExit(f'Banco non eseguito. Mancano righe di tasselli SLC {sorted(missing)}.')
    if sha(HERE/'PROTOCOLLO.md')!=(HERE/'SIGILLO.txt').read_text().split()[0]:
        raise ValueError('Il protocollo non corrisponde al sigillo')
    files=[HERE/f for f in ('PROTOCOLLO.md','verifica.py','ponte.py','prova_campbell.py','centri_allineati.npz',
                            'geometria.json','ponte.json')]+[ROOT/'prog'/'tracking.py']
    files+=list((ROOT/'prog'/'base').glob('*.py'))+[ROOT/'prog'/'base'/'lib'/'finestre.so']
    regola=(HERE/'PROTOCOLLO.md').read_text()
    if PASSO==.0001:
        extra=HERE/'ADDENDUM.md'
        if sha(extra)!=(HERE/'SIGILLO_FINE.txt').read_text().split()[0]:
            raise ValueError('Addendum modificato')
        files.append(extra)
        regola+='\n'+extra.read_text()
    hashes={str(p.relative_to(ROOT)):sha(p) for p in files}
    start=utc()
    folder=HERE/(('esiti_G_' if PASSO==.0001 else 'esiti_A_')+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
    folder.mkdir()
    controls={}
    def evaluate(q,d,name):
        m=fuoco(q,d)
        np.save(folder/f'{name}_mappa.npy',m)
        return lettura(m)
    for d in ALIGN['parallele_m']:
        label=f'parallela_{d}'
        controls[label]=evaluate(tracking(d,label,folder),d,label)
    controls['rumore']=evaluate(tracking(0,'rumore',folder,True),0,'rumore')
    central=tracking(0,'centrale',folder)
    for seed in range(1901,1911):
        order=np.random.default_rng(seed).permutation(len(central))
        label=f'permutazione_{seed}'
        controls[label]=evaluate(central[order],0,label)
    assert len(controls)==17
    counts={c:sum(value['esito'] for k,value in controls.items() if k.startswith(c))
            for c in ('parallela','rumore','permutazione')}
    seal=folder/'controlli.json'
    summary=dict(inizio_UTC=start,fine_controlli_UTC=utc(),sha256=hashes,
                 vettori_sha256={p.name:sha(p) for p in folder.glob('*.npz')},
                 regola=regola,passo=PASSO,controlli=controls,positivi=counts)
    seal.write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    fingerprint=sha(seal)
    (folder/'controlli.sha256').write_text(fingerprint+'  controlli.json\n')
    assert all(sha(ROOT/k)==h for k,h in hashes.items()) and sha(seal)==fingerprint
    result=evaluate(central,0,'centrale')
    result.update(fine_UTC=utc(),sha256_controlli=fingerprint,
                  separazione=bool(result['esito'] and not sum(counts.values())))
    (folder/'centrale.json').write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(folder)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--collaudo',action='store_true')
    ap.add_argument('--fine',action='store_true')
    args=ap.parse_args()
    if args.fine: PASSO=.0001
    if args.collaudo:
        collaudo()
    else:
        run()
