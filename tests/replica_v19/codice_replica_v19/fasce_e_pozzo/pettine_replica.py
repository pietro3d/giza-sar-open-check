"""Il pettine nei tomogrammi della NOSTRA replica v1.9 (Codex, 22-23/11, C:\\Users\\Administrator\\codex_sar_v19).
Per ogni scena e linea: profilo medio in profondita del tomogramma P=1, quote dei massimi, periodo, e confronto
fra linee del pozzo, linee di controllo (piana, piana_sud), coppie mescolate e rumore."""
import numpy as np, glob, os, json
R='/mnt/c/Users/Administrator/codex_sar_v19/risultati/'
rng=np.random.default_rng(3)
def det(p,w):
    k=np.ones(w)/w; return p-np.convolve(np.pad(p,w//2,mode='edge'),k,'valid')[:len(p)]
def carica(scena,nome,tipo='reale',campo='p1_nominale'):
    f=f'{R}{scena}/{nome}_intera_{tipo}.npz'
    if not os.path.exists(f): return None
    d=np.load(f,allow_pickle=True)
    if campo not in d.files: return None
    v=d['validi'] if 'validi' in d.files else np.ones(d[campo].shape[0],bool)
    return d['z'],d[campo][v],d
def picchi(z,p):
    d=det(p,max(5,int(8/(z[1]-z[0]))|1)); s=d.std()
    return [float(z[i]) for i in range(1,len(p)-1) if p[i]>p[i-1] and p[i]>=p[i+1] and d[i]>0.8*s]
def periodo(z,p):
    dz=z[1]-z[0]; d=det(p,max(5,int(15/dz)|1)); out=[]
    L=range(int(4/dz),int(min(30,z[-1]/2)/dz))
    ac=[np.corrcoef(d[:-l],d[l:])[0,1] for l in L]
    i=int(np.argmax(ac)); return float(list(L)[i]*dz),float(ac[i])
def corr(a,b):
    r=np.corrcoef(a,b)[0,1]; c=[np.corrcoef(a,np.roll(b,s))[0,1] for s in rng.integers(8,len(b)-8,2000)]
    return float(r),float((np.array(c)>=r).mean())
out={}
for scena in ('X50','1004','0916'):
    print(f'\n=================== scena {scena}')
    for banco in ('295_175','3360_1990'):
        P={}
        for nome in ('osiride_L1','osiride_L2','osiride_L3','piana','piana_sud'):
            for tipo,campo,et in (('reale','p1_nominale','reale'),('reale','p1_mescolato','mescolato'),('rumore','p1_nominale','rumore')):
                c=carica(scena,f'{nome}_{banco}',tipo,campo)
                if c is None: continue
                z,T,d=c
                if T.size==0: continue
                p=T.mean(0); P[(nome,et)]=(z,p)
                per,r=periodo(z,p) if p.std()>0 else (float('nan'),float('nan'))
                amp=''
                if et=='reale' and 'q_nominale' in d.files:
                    q=d['q_nominale']; amp=f' | q rms {np.nanstd(q):.2e}'
                print(f'{banco:9s} {nome:11s} {et:9s} celle accese {100*(T>0).mean():5.1f}% max {T.max():.3f} | periodo {per:5.1f} m (r={r:+.2f}) | massimi: '+' '.join(f'{x:.0f}' for x in picchi(z,p)[:12])+amp)
                out[f'{scena}|{banco}|{nome}|{et}']={'celle':float((T>0).mean()),'max':float(T.max()),'periodo_m':per,'r':r,'picchi':picchi(z,p)}
        # i profili delle linee del pozzo somigliano a quelli dei controlli e del rumore?
        if ('osiride_L1','reale') in P:
            a=det(P[('osiride_L1','reale')][1],31)
            for k in P:
                if k==('osiride_L1','reale') or len(P[k][1])!=len(a): continue
                r,pv=corr(a,det(P[k][1],31)); print(f'      profilo osiride_L1 reale contro {k[0]} {k[1]}: r={r:+.2f} p={pv:.3f}')
                out[f'{scena}|{banco}|corr L1 vs {k[0]} {k[1]}']=[r,pv]
json.dump(out,open('pettine_replica.json','w'),indent=1)
