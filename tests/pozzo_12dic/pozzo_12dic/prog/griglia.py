"""Sensibilità al passo del primo stadio, nell'ordine previsto dall'addendum."""
import sys
import numpy as np
from misura import correggi,fuoco,supporto,lettura,Z
from interno import SERIE, utc, salva_csv, sigilla, verifica, OUT, ROOT,conteggio
from tracking import VEC, BANCHI, SHIFT,tracking

ADD=ROOT/'ADDENDUM_GRIGLIA.md'
def esegui(fase,out):
    if fase=='tracking':
        for s in SHIFT:
            tracking(s,'G',BANCHI['A'],workers=18,passo=.0001)
        return
    assert fase in ['controlli','vera']
    if fase=='vera': verifica(out/'griglia_controlli.sha256')
    label=out/f'griglia_{fase}'
    if label.with_suffix('.sha256').exists():
        verifica(label.with_suffix('.sha256'))
        return
    start=utc()
    rows,inputs,arrays=[],[],{}
    for serie in (SERIE if fase=='controlli' else ['vera']):
        s='vera' if isinstance(serie,int) else serie
        file=VEC/f'G_{s}.npz'
        if file not in inputs: inputs.append(file)
        with np.load(file) as data, np.load(VEC/f'A_{s}.npz') as prev:
            assert float(data['passo'])==.0001
            for k in ['L','B','n','leap','prima','centri']:
                assert np.array_equal(data[k],prev[k])
            q=correggi(data['y'])
        if isinstance(serie,int): q=q[np.random.default_rng(serie).permutation(len(q))]
        else: assert s!='vera' or fase=='vera'
        score=fuoco(q)
        for p in (10,5):
            m=supporto(score,p)
            arrays[f'G_{serie}_P{p}']=m
            rows.append(dict(banco='G',B=2,P=p,serie=serie,**lettura(m)))
    detail=label.with_suffix('.csv')
    maps=label.with_suffix('.npz')
    salva_csv(detail,rows)
    np.savez_compressed(maps,z=Z,**arrays)
    doc=label.with_suffix('.md')
    txt='\n## '+fase+'\n\nInizio UTC '+start+'  \nFine UTC '+utc()+'\n\n'+conteggio(rows)+'\n'
    doc.write_text(ADD.read_text()+'\n'+(ROOT/'PROTOCOLLO_INTERNO.md').read_text()+txt)
    sigilla(label.with_suffix('.sha256'),[ADD,detail,maps,doc,*inputs,ROOT/'prog/griglia.py'])
    print(txt)
if __name__=='__main__':
    esegui(sys.argv[1],OUT if len(sys.argv)==2 else OUT/sys.argv[2])
