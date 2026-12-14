"""Verifica locale dell'allineamento GRD-SLC, lontano dalla bocca."""
import json
import numpy as np
import rasterio
from rasterio.windows import Window
from rasterio.warp import transform
from scipy import ndimage, signal
from verifica import HERE, CACHE, C48, H, LON, LAT, NC, RPC_X, rpc, extent, placement, SCALE

NAME='iceye_20250602'
GRD=C48/'dati'/f'{NAME}_GRD'
GRPC=json.loads(GRD.with_suffix('.json').read_text())['properties']['iceye:rpc']
SHIFT=np.array(json.loads((C48/'esiti'/'legame_scarti.json').read_text())[NAME])
STEP=.125
MARGIN=128  # ±16 m
HALF=112    # ±14 m


def coords(e,n):
    x,y=transform("EPSG:4326","EPSG:32636",[LON],[LAT])
    e,n=np.broadcast_arrays(e,n)
    xi,yi=x[0]+e.ravel(),y[0]+n.ravel()
    ll=transform("EPSG:32636","EPSG:4326",xi,yi)
    return np.array(ll).reshape(2,*e.shape)


def pixels(e,n,params):
    lon,lat=coords(e,n)
    # La formula col centro del pixel coincide con quella usata nel dossier 48.
    l,p,h=[(a-params[k+'_off'])/params[k+'_scale'] for a,k in zip(
        (lon,lat,np.full_like(lat,H)),('long','lat','height'))]
    terms=np.stack([np.ones_like(h),l,p,h,l*p,l*h,p*h,l*l,p*p,h*h,l*p*h,l**3,
                    l*p*p,l*h*h,l*l*p,p**3,p*h*h,l*l*h,p*p*h,h**3],axis=-1)
    return np.array([params[k+'_off']+params[k+'_scale']*(terms@params[k+'_num_coeff'])/
                     (terms@params[k+'_den_coeff']) for k in ('line','samp')])


def window(rc):
    r0,c0=np.floor(rc.reshape(2,-1).min(axis=1)).astype(int)-1
    r1,c1=np.ceil(rc.reshape(2,-1).max(axis=1)).astype(int)+2
    return r0,r1,c0,c1


def slc_data(r0,r1,c0,c1):
    """Le colonne c0:c1 percorrono l'azimut. I tasselli mancanti si cercano solo localmente."""
    assert 0<=c0<c1<=NC
    raw=np.empty((r1-r0,c1-c0,2),'uint16')
    for nr in range(r0//512,(r1-1)//512+1):
        for nc in range(c0//2048,(c1-1)//2048+1):
            name=f'ice_r{nr}_c{4*nc}-{min(4*nc+4,149)}.npy'
            path=CACHE/name
            if not path.is_file():
                path=HERE/'tile'/name
            tile=np.load(path,mmap_mode='r')
            a,b=max(r0,nr*512),min(r1,nr*512+512)
            z,t=max(c0,nc*2048),min(c1,nc*2048+2048)
            raw[a-r0:b-r0,z-c0:t-c0]=tile[a-nr*512:b-nr*512,z-nc*2048:t-nc*2048]
    return raw


def patch(e,n,slc):
    half=HALF+(MARGIN if slc else 0)
    grid=STEP*np.arange(-half,half+1)
    east,north=e+grid[None,:],n+grid[:,None]
    assert np.hypot(east,north).min()>40
    rc=pixels(east,north,RPC_X if slc else GRPC)
    r0,r1,c0,c1=window(rc)
    if slc:
        val=slc_data(r0,r1,c0,c1)[...,0]
        power=(val.astype(float)*0.00039535450282336611)**8
    else:
        with rasterio.Env(GDAL_CACHEMAX=16*1024**2,GDAL_PAM_ENABLED='NO'), rasterio.open(GRD.with_suffix('.tif')) as ds:
            val=ds.read(1,window=Window(c0,r0,c1-c0,r1-r0))
        power=val.astype(float)**2
    sample=ndimage.map_coordinates(power,rc-np.array([r0,c0])[:,None,None],order=1)
    return np.log(np.maximum(1e-12,ndimage.gaussian_filter(sample,.50/STEP)))


def match(e,n):
    ref,cand=patch(e,n,False),patch(e,n,True)
    y=ref-ref.mean()
    conv=lambda a,b: signal.correlate(a,b,mode='valid',method='fft')
    num=conv(cand,y)
    ones=np.ones_like(y)
    den2=conv(cand*cand,ones)-conv(cand,ones)**2/y.size
    corr=num/np.sqrt(den2*(y*y).sum())
    j,i=np.unravel_index(corr.argmax(),corr.shape)
    cn,ce=MARGIN,MARGIN
    assert np.isclose(corr[cn,ce],np.corrcoef(ref.ravel(),cand[cn:cn+len(y),ce:ce+len(y)].ravel())[0,1])
    return dict(centro_UTM_relativo_m=[e,n], N_pixel=int(ref.size),rho_zero=corr[cn,ce],rho_max=corr[j,i],
                scarto_UTM_SLC_meno_GRD_m=[float((i-ce)*STEP),float((j-cn)*STEP)])


def main():
    res=[match(-75,y) for y in (-55,0,55)]
    delta=np.median([r['scarto_UTM_SLC_meno_GRD_m'] for r in res],axis=0)
    est=SHIFT+delta
    ll=coords(*est)
    rc=rpc(*ll)
    out=dict(aree=res,mediana_SLC_meno_GRD_UTM_m=delta.tolist(),
             GRD_meno_foto_48_UTM_m=SHIFT.tolist(),proposta_SLC_meno_foto_UTM_m=est.tolist(),
             proposta_lon_lat=ll.tolist(),proposta_RC=rc.tolist(),
             n_righe_mancanti_nel_riquadro_128=int(12800-round(rc[0])+64))
    info=json.loads((HERE/'geometria.json').read_text())
    rows=sum([info['inventario'][k]['righe_complete'] for k in ('dati','aggiunte_locali')],[])
    shift=(ll-[LON,LAT])*SCALE
    offsets=[-120,-80,-40,40,80,120]
    line=lambda d:placement(info['proposta_azimut_gradi'],d,shift)
    main=line(0)
    others=np.stack([line(d) for d in offsets])
    assert np.max(abs(main[30]-rc))<1e-6
    apparent=rpc(*coords(*(est+[3.25,-.50])))
    out.update(scarto_locale_EN_m=shift.tolist(),parallele_m=offsets,
               posizione_dal_contrasto_GRD_48_solo_diagnostica_RC=apparent.tolist(),
               centro_e_fianchi=extent(main,rows),controlli_e_fianchi=extent(others,rows))
    np.savez(HERE/'centri_allineati.npz',centrale=np.rint(main).astype(int),
             controlli=np.rint(others).astype(int))
    (HERE/'ponte.json').write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")

if __name__=="__main__":
    main()
