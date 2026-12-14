"""Campbell su ICEYE X50. Calcolo geometrico e inventario locale, senza rete."""
import json
from pathlib import Path
import numpy as np
from rasterio.rpc import RPC
from rasterio.transform import RPCTransformer
from rasterio.warp import transform

HERE = Path(__file__).resolve().parent
R = Path("ARCHIVIO")
SLC = json.loads((R/"26_iceye_20261117/ice_slc.json").read_text())
PROP = SLC["properties"]
RPC_X = PROP["iceye:rpc"]
NR, NC = PROP["proj:shape"]
S42 = R/"42_sette_filtri_20261201"
C48 = R/"48_campbell_aperto_20261208"
CACHE = Path('DATI_SAR/iceye/4806740')
TILE = 512
NT = (NC+TILE-1)//TILE
LON, LAT, H = 31.136417,29.975561,50.68  # 48/prog/parametri.py:2–5
ANG, A, B = 5., 9.30, 8.00
# Geo 5, Geo 6 ipotizzati all'epoca per Campbell, 42/seyfzadeh_sui_filtri.txt:41–46
GEO = np.array([[31.1338866008,29.9758757007,71.498],[31.1369964214,29.9755555556,48.028]])
# Scala locale sull'ellissoide WGS84 alla quota del bordo.
phi = np.deg2rad(LAT)
e2 = 1 - (1 - 1/298.257223563)**2
g = 1-e2*np.sin(phi)**2
SCALE = np.pi/180 * np.array([(6378137/np.sqrt(g)+H)*np.cos(phi), 6378137*(1-e2)/g**1.5+H])


def rpc(lon,lat,height=H):
    l, p, h = np.broadcast_arrays(*[(np.asarray(val)-RPC_X[key+'_off'])/RPC_X[key+'_scale']
                                      for key, val in zip(('long','lat','height'),(lon,lat,height))])
    t = np.stack([np.ones_like(h),l,p,h,l*p,l*h,p*h,l*l,p*p,h*h,l*p*h,l**3,
                  l*p*p,l*h*h,l*l*p,p**3,p*h*h,l*l*h,p*p*h,h**3],axis=-1)
    return np.stack([RPC_X[a+'_off']+RPC_X[a+'_scale']*(t@RPC_X[a+'_num_coeff'])/
                     (t@RPC_X[a+'_den_coeff']) for a in ('line','samp')],axis=-1)


def project(en, height=H):
    pts = np.asarray(en) / SCALE + [LON,LAT]
    return rpc(pts[...,0], pts[...,1], height)


def unit(az):
    return np.array([np.sin(np.deg2rad(az)), np.cos(np.deg2rad(az))])


def inventory(root):
    # .npy ottenuti in blocchi da 4 tile, salvo l'ultimo.
    counts = {}
    for path in sorted(root.glob('ice_r*_c*-*.npy')):
        r = int(path.name.split('_')[1][1:])
        c,e = map(int,path.stem.split('_')[2][1:].split('-'))
        assert c%4==0 and e==min(c+4,NT)
        a = np.load(path,mmap_mode='r')
        assert a.shape==(TILE,(e-c)*TILE,2) and a.dtype==np.uint16
        counts[r] = counts.get(r,0)+1
    complete = [r for r,n in counts.items() if n==(NT+3)//4]
    return {"blocchi":counts, "righe_complete":sorted(complete)}


def nearest_footprint():
    # Distanza in metri di griglia UTM 36N dai 4 segmenti della geometria STAC.
    ring = np.array(SLC["geometry"]["coordinates"][0])
    x,y = transform('EPSG:4326','EPSG:32636',[LON,*ring[:,0]],[LAT,*ring[:,1]])
    vertices = np.stack([x,y],axis=-1)
    p = vertices[1:] - vertices[0]
    dp = np.diff(p,axis=0)
    cross = p[:-1,0]*dp[:,1]-p[:-1,1]*dp[:,0]
    inside = bool((cross>0).all() or (cross<0).all())
    t = np.clip(-(p[:-1]*dp).sum(1)/(dp*dp).sum(1),0.,1.)
    dist = np.linalg.norm(p[:-1]+t[:,None]*dp,axis=1)
    return {"interno":inside,"distanze_lati_UTM_m":dist.tolist(),"minimo_UTM_m":dist.min()}


def extent(points, available):
    px = np.rint(points).astype(int).reshape(-1,2)
    lo, hi = px.min(0) - 64, px.max(0) + 63
    assert (lo>=0).all() and (hi<[NR,NC]).all()
    required = list(range(lo[0]//TILE, hi[0]//TILE+1))
    missing = sorted(set(required)-set(available))
    return dict(riquadri=len(px), righe_incluse=[int(lo[0]),int(hi[0])],
                colonne_incluse=[int(lo[1]),int(hi[1])], tile_richieste=list(map(int,required)),
                tile_mancanti=list(map(int,missing)), MiB_payload_aggiuntivo=len(missing)*NT*TILE**2*4/2**20)


def placement(az, offset, shift=(0.,0.)):
    """61 posizioni O→E, fianchi F1 a ±5 m su 10 posizioni per lato, quota costante."""
    e,n = unit(az), unit(az-90)
    t = np.arange(-30,31)
    pos = np.concatenate([t[:,None]*e+offset*n]+[
        np.linspace(-30,30,10)[:,None]*e+(offset+d)*n for d in (-5,5)])
    return project(pos+shift)


def main():
    inv = {"dati":inventory(CACHE), "input_42":inventory(S42/'input/iceye/4806740'),
           "aggiunte_locali":inventory(HERE/'tile')}
    # Si privilegiano i dati indicati. Un eventuale completamento futuro resta locale.
    available = inv["dati"]["righe_complete"] + inv["aggiunte_locali"]["righe_complete"]
    c = rpc(LON,LAT)
    with RPCTransformer(RPC(**RPC_X)) as t:
        # Rasterio dà coordinate continue dal bordo, la replica usa i centri dei pixel.
        check = np.ravel(t.rowcol([LON],[LAT],[H],op=lambda a:a))-.5
    assert np.max(abs(check-c))<1e-6
    es48 = C48/'esiti'
    geom = json.loads((es48/'geometria_ribaltamento.json').read_text())['iceye_20250602']
    az,inc = geom['az_los'],geom['inc_los']
    chord = min(A/abs(unit(az)@unit(90+ANG)), B/abs(unit(az)@unit(ANG)))
    corners = project([i*A/2*unit(90+ANG)+j*B/2*unit(ANG) for i in [-1,1] for j in [-1,1]])
    gradients = (project(np.eye(2))-project(-np.eye(2)))/2
    dr = np.linalg.norm(gradients[:,0])
    left = min(inv['dati']['righe_complete'])*TILE
    r = round(c[0])
    n0 = int(r-64)
    g = (GEO[:,:2]-[LON,LAT])*SCALE
    delta = g[1] - g[0]
    length = np.linalg.norm(delta)
    i = -(g[0]@delta)/(length**2)
    nearest = g[0] + i*delta
    endpoint_px = rpc(*GEO.T)
    nominal = placement(geom['lay_az'],0)
    parallel = np.concatenate([placement(geom['lay_az'],d) for d in [-120,-80,-40,40,80,120]])
    inv48 = json.loads((es48/'legame_scarti.json').read_text())['iceye_20250602']
    x,y = transform("EPSG:4326","EPSG:32636",[LON],[LAT])
    lon_m,lat_m = np.ravel(transform("EPSG:32636","EPSG:4326",[x[0]+inv48[0]],[y[0]+inv48[1]]))
    normal = nearest/np.linalg.norm(nearest)
    width = A/2*abs(normal@unit(90+ANG)) + B/2*abs(normal@unit(ANG))
    result = {
        'punto_lon_lat_HAE':[LON,LAT,H], 'impronta':nearest_footprint(),
        'shape_riga_colonna':[NR,NC], 'RPC_riga_colonna_0_based':c.tolist(),
        'scarto_max_vs_rasterio':float(np.max(abs(c-check))),
        'margini_px_fino_ai_centri_prima_ultima_riga_prima_ultima_colonna':[c[0],NR-1-c[0],c[1],NC-1-c[1]],
        'distanza_prima_riga_range_obliquo_m':c[0]*PROP['sar:pixel_spacing_range'],
        'derivata_riga_px_per_m_orizzontale':dr,
        'delta_riga_per_1m_quota':rpc(LON,LAT,H+1)[0]-c[0],
        'cache_inizio_riga':left,'margine_cache_px':c[0]-left,
        'margine_cache_range_obliquo_m':(c[0]-left)*PROP['sar:pixel_spacing_range'],
        'margine_cache_orizzontale_m_approx':(c[0]-left)/dr,
        'angoli_bocca_righe_min_max':[corners[:,0].min(),corners[:,0].max()],
        'centro_righe_128':[n0,n0+127],
        'centro_righe_non_coperte_dalla_cache_di_origine':max(left-n0,0),
        'solo_sensibilita_se_trasferito_scarto_GRD_riga_colonna':rpc(lon_m,lat_m).tolist(),
        'azimut_verso_sensore_gradi':az, 'incidenza_LoS_gradi':inc,
        'lunghezza_corda_m':chord, 'limite_illuminazione_semplice_m':chord/np.tan(np.deg2rad(inc)),
        'proposta_azimut_gradi':geom['lay_az'],
        'Geo5_Geo6_Campbell_storica':dict(lunghezza_m=length, proiezione_centro_da_Geo5_m=i*length,
                                         distanza_ortogonale_centro_m=np.linalg.norm(nearest),
                                         punto_piu_vicino_EN_m=nearest.tolist(),
                                         estremi_RC=endpoint_px.tolist(),
                                         HAE_interpolata_m=GEO[0,2]+i*(GEO[1,2]-GEO[0,2])),
        'inventario':inv,
        'centro_solo':extent(c,available),
        'linea_proposta_e_fianchi':extent(nominal,available),
        '6_linee_controllo_e_fianchi':extent(parallel,available),
        'estremi_Geo5_Geo6_senza_fianchi':extent(endpoint_px,available),
        'colonne_azimut_necessarie_per_DFT':NC,
        'tile_per_riga':NT,
        'semilarghezza_bocca_normale_alla_Geo5_Geo6_m':width,
        'minima_distanza_bordo_bocca_Geo5_Geo6_nominale_m':np.linalg.norm(nearest)-width
    }
    (HERE/'geometria.json').write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    np.savez(HERE/'centri.npz', centrale=np.rint(nominal).astype(int),
             controlli=np.rint(parallel).astype(int).reshape(6,81,2))

if __name__ == '__main__':
    main()
