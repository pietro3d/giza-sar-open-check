"""Prova B: solo rumore dentro la ricetta delle figure di Osiride (K=295 coppie, W=175, 149 posizioni, cancello a ellissi
con b/a>=0,1 e adjR2>=0,25, fuoco in profondita eq. 36-44, supporto P=8). Nessun sottosuolo, nessun dato radar.
Il rumore ha la stessa forma di correlazione misurata sui nostri tracciamenti reali (media mobile lungo le coppie, che
viene dalla sovrapposizione delle sotto-aperture) e una correlazione fra posizioni vicine (finestre sovrapposte).
Unica quantita' regolata sulle loro figure: il passo del pettine, 11,8 m (equivale a scegliere lambda_eff)."""
import numpy as np, json, sys
K,W,NX,PSUP=295,175,149,8
PASSO=11.8; ZMAX=50.0; DZ=0.25
def rumore(rng,Lk,Lx):
    g=rng.standard_normal((NX+Lx,K+Lk,2))
    g=np.cumsum(g,1); g=g[:,Lk:]-g[:,:-Lk]              # media mobile lungo le coppie
    g=np.cumsum(g,0); g=g[Lx:]-g[:-Lx]                  # media mobile lungo la linea
    return g/g.std()
def tomogramma(q,mmax):
    nW=K-W+1; n=np.arange(W)
    Qw=np.lib.stride_tricks.sliding_window_view(q,W,axis=1)        # (NX,nW,2,W)
    Qw=np.ascontiguousarray(Qw.transpose(0,1,3,2)).reshape(NX*nW,W,2)
    mean=Qw.mean(1,keepdims=True); Qc=Qw-mean; sst=(Qc**2).sum((1,2))
    # cancello: modi interi 1..mmax, colonne ortogonali
    m=np.arange(1,mmax+1); th=2*np.pi*np.outer(m,n)/W; C,S=np.cos(th),np.sin(th)
    u=2/W*np.einsum('nwc,mw->nmc',Qc,C); v=2/W*np.einsum('nwc,mw->nmc',Qc,S)
    expl=W/2*((u**2).sum(2)+(v**2).sum(2)); r2=expl/sst[:,None]
    adj=1-(1-r2)*(2*W-1)/(2*W-6-1); mb=adj.argmax(1); ii=np.arange(len(mb))
    E=np.stack((u[ii,mb],v[ii,mb]),axis=2)                         # (n,2,2) colonne u,v
    sv=np.linalg.svd(E,compute_uv=False); ba=sv[:,1]/sv[:,0]
    acc=(adj[ii,mb]>=0.25)&(ba>=0.10)
    # fuoco in profondita
    z=np.arange(DZ,ZMAX+DZ/2,DZ); a=2*np.pi*z/(W*PASSO)
    X=np.stack((np.cos(np.outer(a,n)),np.sin(np.outer(a,n))),axis=2)   # (Z,W,2)
    U=np.linalg.qr(X)[0]                                            # base ortonormale per ogni z
    Uf=U.transpose(1,0,2).reshape(W,-1)                             # (W, Z*2)
    proj=sum(((Qw[:,:,c]@Uf)**2).reshape(len(Qw),len(z),2).sum(2) for c in range(2))
    sse=(Qw**2).sum((1,2))[:,None]-proj
    adjz=1-(sse/sst[:,None])*(2*W-1)/(2*W-4-1)
    adjz[~acc]=-np.inf
    S=adjz.reshape(NX,nW,len(z)).max(1)                             # (NX,Z)
    S[~np.isfinite(S)]=0; S=np.clip(S,0,None)
    # supporto P: una cella resta se sta in una fila di almeno P posizioni adiacenti positive alla stessa quota
    T=np.zeros_like(S)
    for k in range(len(z)):
        pos=S[:,k]>0; i=0
        while i<NX:
            if pos[i]:
                j=i
                while j<NX and pos[j]: j+=1
                if j-i>=PSUP: T[i:j,k]=S[i:j,k]
                i=j
            else: i+=1
    return z,T.T,acc.mean(),mb[acc]+1
if __name__=='__main__':
    out={}
    for nome,Lk,Lx,mmax in [('A_Lk70_Lx10_m1-6',70,10,6),('B_Lk70_Lx10_m1-43',70,10,43),('C_Lk30_Lx10_m1-43',30,10,43),('D_bianco_m1-43',1,1,43)]:
        for seed in (1,2):
            rng=np.random.default_rng(seed)
            z,T,acc,modi=tomogramma(rumore(rng,Lk,Lx),mmax)
            np.save(f'sint_{nome}_s{seed}.npy',T.astype(np.float32))
            p=T.mean(1); pk=[float(z[i]) for i in range(2,len(z)-2) if p[i]>p[i-1] and p[i]>=p[i+1] and p[i]>p.mean()+0.5*p.std()]
            h=np.bincount(modi,minlength=8)[1:8]
            print(f'{nome} seme {seed}: finestre accettate {100*acc:.1f}%, celle accese {100*(T>0).mean():.1f}%, massimo {T.max():.2f}; modi 1..7: {h.tolist()}; quote dei massimi (m): '+' '.join(f'{x:.1f}' for x in pk))
            out[f'{nome}_s{seed}']={'accettate':float(acc),'celle':float((T>0).mean()),'max':float(T.max()),'picchi_m':pk,'modi_1_7':h.tolist()}
    json.dump(out,open('pettine_sintetico.json','w'),indent=1)
