"""Confronto con la figura 4/12 su P0–100 e su P0–148, senza ottimizzazione."""
import csv, json, sys
from pathlib import Path
import numpy as np
from scipy.stats import rankdata
from interno import salva_csv,sigilla,verifica,utc,OUT,ROOT,VEC
from misura import supporto, Z
from tracking import BASE,Scena
from focalizzazione import FuocoGeometrico
from funzioni import geometric_median,punti_enu
from filtri import linea
PROTO=ROOT/'ADDENDUM_INTERA.md'
S=Path('ARCHIVIO/46_banco_k1700_20261206/sua_figura/matrice_P10.npz')
def confronta():
    with np.load(VEC/'I_vera.npz') as data, np.load(VEC/'G_vera.npz') as prima:
        assert data['passo']==.0001 and data['prima']==0
        assert np.array_equal(data['centri'][92:],prima['centri'])
        v=data['y'][:,:,:2]
        assert np.max(np.abs(v[:,92:]-prima['y'][:,:,:2]))<1e-8
    s=Scena('X50')
    geo=FuocoGeometrico(s,json.loads((BASE/'ice/ice_slc.json').read_text())['properties'])
    scala=geo.scala(punti_enu(np.arange(149)),geo.tempo_orbita(np.array([0.])))
    kz=-2*np.pi*s.T/s.banda/scala*(np.arange(1701)-850)
    q=(v[:,:149]-geometric_median(v[:,149:].reshape(-1,2,10,2)).mean(1)[:,None])*s.passo
    score,ratio=linea(q,kz,Z,1300)
    m=supporto(np.max(score,axis=2,where=ratio>.3,initial=0),10)
    with np.load(OUT/'griglia_vera.npz') as prev:
        assert np.array_equal(m[101:],prev['G_vera_P10'][9:])
    with np.load(S) as fig:
        x=fig['M'][:,2:]
    return m,np.where(x>=.02*.0254,x,0.)
def massimo(x,dz):
    i,j=np.unravel_index(x.argmax(),x.shape)
    return int(i),Z[j]+dz
def analisi(fase):
    assert fase in ('controlli','vera')
    verifica(ROOT/'SIGILLO_INTERA.txt')
    if fase=='vera': verifica(OUT/'intera_controlli.sha256')
    sig=OUT/f'intera_{fase}.sha256'
    if sig.exists():
        verifica(sig)
        return
    start=utc()
    m,x=confronta()
    misure=[]
    if fase=='vera':
        with (OUT/'intera_controlli.csv').open() as f:
            controlli=list(csv.DictReader(f))
    for n in (101,149):
        for k in (0,5):
            a=m[:n,k:k+93]
            b=x[:n,:93]
            ra=rankdata(a).reshape(a.shape)
            rb=rankdata(b)
            for s in (range(8,n-8+1) if fase=='controlli' else [0]):
                roll=np.roll(a,s,axis=0)
                rho=np.corrcoef(np.roll(ra,s,axis=0).ravel(),rb)[0,1]
                hit=np.count_nonzero((roll>0)&(b>0))
                union=np.count_nonzero((roll>0)|(b>0))
                r=dict(P_finale=n-1,dz=k*.5,scorrimento=s,celle=a.size,rho=rho,
                       nostre=np.count_nonzero(a),sue=np.count_nonzero(b),comuni=hit,unione=union,J=hit/union)
                if fase=='vera':
                    cr=[row for row in controlli if int(row['P_finale'])==n-1 and float(row['dz'])==k*.5]
                    pa,za=massimo(a,k*.5)
                    pb,zb=massimo(b,0.)
                    r.update(su=len(cr),rho_ge=sum(float(t['rho'])>=rho for t in cr),
                             max_rho=max(float(t['rho']) for t in cr),J_ge=sum(float(t['J'])>=r['J'] for t in cr),
                             nostra_P=pa,nostra_z=za,sua_P=pb,sua_z=zb)
                misure.append(r)
    detail=OUT/f'intera_{fase}.csv'
    doc=OUT/f'intera_{fase}.md'
    salva_csv(detail,misure)
    files=[PROTO,detail,doc,VEC/'I_vera.npz',ROOT/'prog/intera.py',ROOT/'prog/estendi.py']
    if fase=='vera':
        np.savez_compressed(OUT/'intera_vera.npz',replica=m,sua=x,z=Z)
        files.append(OUT/'intera_vera.npz')
    doc.write_text(PROTO.read_text()+f'\n## {fase}\n\nInizio UTC {start}  \nFine UTC {utc()}\n\n{len(misure)} confronti in {detail.name}.\n')
    sigilla(sig,files)
    print(doc.read_text().split('## ')[-1])
if __name__=='__main__': analisi(sys.argv[1])
