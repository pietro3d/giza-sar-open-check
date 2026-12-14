"""Esecuzione separata delle 2 fasi. I file del primo lancio sono conservati."""
import hashlib,sys,csv,os
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
from tracking import ROOT, VEC, BANCHI
from misura import correggi,fuoco,supporto,lettura,Z
OUT=ROOT/'esiti'
PROTOCOLLO=ROOT/'PROTOCOLLO_INTERNO.md'
SERIE=['c1','c2','rumore']+list(range(1901,1911))
def utc():
    return datetime.now(timezone.utc).isoformat()
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def salva_csv(file,rows):
    with file.open('x') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)

def sigilla(file,files):
    with file.open('x') as f:
        for p in files:
            f.write(sha(p)+'  '+str(p.relative_to(ROOT))+'\n')
        f.flush()
        os.fsync(f.fileno())

def verifica(file):
    for line in file.read_text().splitlines():
        h,p=line.split('  ',1)
        assert sha(ROOT/p)==h, p

def conteggio(rows):
    lines=[]
    for tag in dict.fromkeys(r['banco'] for r in rows):
        for p in (10,5):
            result=[r for r in rows if r['banco']==tag and r['P']==p]
            if len(result)==13:
                a,b,c=[r['esito'] for r in result[:3]]
                n=sum(r['esito'] for r in result[3:])
                lines.append(f'* Banco {tag}, P = {p}. C1 {a}/1, C2 {b}/1, rumore {c}/1, permutazioni {n}/10.')
            else:
                assert len(result)==1
                lines.append(f"* Banco {tag}, P = {p}. Vera {result[0]['esito']}/1.")
    return '\n'.join(lines)

def esegui(fase,out):
    assert fase in ['controlli','vera']
    out.mkdir(exist_ok=True,parents=True)
    label=out/f'interno_{fase}'
    sig=out/'interno_controlli.sha256'
    assert sha(PROTOCOLLO)==(ROOT/'SIGILLO_INTERNO.txt').read_text().split()[0]
    if fase=='vera': verifica(sig)
    if label.with_suffix('.sha256').exists():
        verifica(label.with_suffix('.sha256'))
        print('Già verificato',label)
        return
    start=utc()
    rows=[]
    arrays={}
    inputs=[]
    for tag,(gap,L,leap,n) in BANCHI.items():
        for serie in (SERIE if fase=='controlli' else ['vera']):
            key='vera' if isinstance(serie,int) else serie
            pth=VEC/f'{tag}_{key}.npz'
            if pth not in inputs: inputs.append(pth)
            with np.load(pth) as d:
                assert (float(d['B']),int(d['L']),int(d['leap']),int(d['n']))==(gap,L,leap,n)
                assert int(d['prima'])==92 and float(d['passo'])==.01
                q=correggi(d['y'])
            if isinstance(serie,int):
                q=q[np.random.default_rng(serie).permutation(n)]
            else: assert key!='vera' or fase=='vera'
            score=fuoco(q,leap)
            for p in [10,5]:
                m=supporto(score,p)
                arrays[f'{tag}_{serie}_P{p}']=m
                rows.append(dict(banco=tag,B=gap,P=p,serie=serie,**lettura(m)))
    assert len(rows)==(52 if fase=='controlli' else 4)
    tab=label.with_suffix('.csv')
    salva_csv(tab,rows)
    maps=label.with_suffix('.npz')
    np.savez_compressed(maps,z=Z,**arrays)
    doc=label.with_suffix('.md')
    txt=PROTOCOLLO.read_text()+'\n## '+fase+'\n\nInizio UTC '+start+'  \nFine UTC '+utc()+'\n\n'+conteggio(rows)+'\n'
    doc.write_text(txt)
    sigilla(label.with_suffix('.sha256'),[PROTOCOLLO,doc,tab,maps,*inputs]+[ROOT/f'prog/{name}.py' for name in ['misura','interno','tracking','prepara']])
    print(txt.split('## ')[-1])

if __name__=='__main__':
    esegui(sys.argv[1],OUT if len(sys.argv)==2 else OUT/sys.argv[2])
