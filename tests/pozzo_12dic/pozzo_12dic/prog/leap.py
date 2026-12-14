"""Lettura del test del leap in due fasi."""
import sys
import numpy as np
from misura import Z, correggi,fuoco,supporto,lettura
from interno import SERIE, utc, salva_csv, sigilla, verifica, OUT, ROOT
from tracking_leap import LEAPS,VEC

PROTO=ROOT/'PROTOCOLLO_LEAP.md'
def larghezza(m):
    prof=m[128-92:].sum(axis=0,dtype=float)
    ix=np.flatnonzero((Z>=5)&(Z<=25))
    j=ix[prof[ix].argmax()]
    if prof[j]==0: return '', '', 0.
    a=b=j
    while a>0 and prof[a-1]>=prof[j]/2: a-=1
    while b<len(Z)-1 and prof[b+1]>=prof[j]/2: b+=1
    w='' if a==0 or b==len(Z)-1 else .5*(b-a+1)
    return Z[j],w,prof[j]

def decisione(arm,serie,tri):
    a,b,c=tri
    ok=all(r['larghezza']!='' for r in tri)
    narrow=ok and np.ptp([r['z_prof'] for r in tri])<=3 and c['larghezza']<=.60*a['larghezza']
    loc=narrow and all(r['T']>0 and r['T']>=2*r['Q'] and 135<=r['pos']<=145 and 5<=r['z']<=25 for r in (a,c))
    return dict(ramo=arm,serie=serie,valido=int(ok),stringe=int(narrow),localizzato=int(loc))

def esegui(fase,out):
    assert fase in ['controlli','vera']
    verifica(ROOT/'SIGILLO_LEAP.txt')
    if fase=='vera': verifica(out/'leap_controlli.sha256')
    label=out/f'leap_{fase}'
    if label.with_suffix('.sha256').exists():
        verifica(label.with_suffix('.sha256'))
        return
    start=utc()
    rows,results,inputs,arrays=[],[],[],{}
    for arm in ['V','F']:
        for serie in (SERIE if fase=='controlli' else ['vera']):
            fileid='vera' if isinstance(serie,int) else serie
            tri=[]
            for leap in LEAPS:
                tag=f'V{leap}' if arm=='V' else 'B'
                file=VEC/f'{tag}_{fileid}.npz'
                if file not in inputs: inputs.append(file)
                with np.load(file) as data:
                    assert float(data['B'])==88.57
                    assert int(data['L'])==(40*leap if arm=='V' else 850)
                    assert int(data['leap'])==(leap if arm=='V' else 1)
                    y=data['y']
                if arm=='F': y=y[50:1651:leap]
                w=65 if arm=='V' else 1280//leap+1
                assert len(y)==(81 if arm=='V' else 1600//leap+1)
                q=correggi(y)
                if isinstance(serie,int): q=q[np.random.default_rng(serie).permutation(len(q))]
                else: assert fileid!='vera' or fase=='vera'
                m=supporto(fuoco(q,leap,w),10)
                arrays[f'{arm}_{serie}_{leap}']=m
                z,wid,peak=larghezza(m)
                tri.append(dict(ramo=arm,serie=serie,leap=leap,W=w,coppie=len(y),z_prof=z,larghezza=wid,max_prof=peak,**lettura(m)))
            rows.extend(tri)
            results.append(decisione(arm,serie,tri))
    detail=label.with_suffix('.csv')
    counts=out/f'gruppi_{fase}.csv'
    maps=label.with_suffix('.npz')
    salva_csv(detail,rows)
    salva_csv(counts,results)
    np.savez_compressed(maps,z=Z,**arrays)
    doc=label.with_suffix('.md')
    txt='\n## '+fase+'\n\nInizio UTC '+start+'  \nFine UTC '+utc()+'\n'
    for a in ('V','F'):
        for key in ('valido','stringe','localizzato'):
            vals=[x[key] for x in results if x['ramo']==a]
            desc=f'C1 {vals[0]}/1, C2 {vals[1]}/1, rumore {vals[2]}/1, permutazioni {sum(vals[3:])}/10' if fase=='controlli' else f'vera {vals[0]}/1'
            txt+=f'\n* {a} {key}. {desc}.'
    doc.write_text(PROTO.read_text()+txt+'\n')
    sigilla(label.with_suffix('.sha256'),[PROTO,detail,counts,maps,doc,*inputs]+[ROOT/f'prog/{name}.py' for name in ['leap','tracking_leap','misura','interno']])
    print(txt)
if __name__=='__main__':
    esegui(sys.argv[1],OUT if len(sys.argv)==2 else OUT/sys.argv[2])
