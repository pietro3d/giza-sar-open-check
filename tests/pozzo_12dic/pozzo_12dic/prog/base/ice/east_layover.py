"""Ground coordinates sharing an ICEYE SLC pixel with each nominal east-face point."""
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
params = json.loads((HERE / 'ice_slc.json').read_text())['properties']['iceye:rpc']
lat0, lon0 = np.deg2rad([29.97917982496438, 31.134204028499084])
height0 = 75.0
semi_major = 6378137.0
e2 = 1 - (1 - 1/298.257223563)**2
n0 = semi_major / np.sqrt(1 - e2 * np.sin(lat0)**2)
basis = np.array([[-np.sin(lon0), np.cos(lon0), 0],
                  [-np.sin(lat0)*np.cos(lon0), -np.sin(lat0)*np.sin(lon0), np.cos(lat0)],
                  [np.cos(lat0)*np.cos(lon0), np.cos(lat0)*np.sin(lon0), np.sin(lat0)]])
origin = np.array([(n0+height0)*np.cos(lat0)*np.cos(lon0),
                   (n0+height0)*np.cos(lat0)*np.sin(lon0),
                   (n0*(1-e2)+height0)*np.sin(lat0)])


def to_raster(enu):
    x, y, z = (origin + enu @ basis).T
    r = np.hypot(x,y)
    lat = np.arctan2(z,r*(1-e2))
    for _ in range(6):
        n = semi_major/np.sqrt(1-e2*np.sin(lat)**2)
        lat = np.arctan2(z+e2*n*np.sin(lat),r)
    n = semi_major/np.sqrt(1-e2*np.sin(lat)**2)
    height = r/np.cos(lat)-n
    l = (np.rad2deg(np.arctan2(y,x))-params['long_off'])/params['long_scale']
    p = (np.rad2deg(lat)-params['lat_off'])/params['lat_scale']
    h = (height-params['height_off'])/params['height_scale']
    terms = np.stack([np.ones_like(h),l,p,h,l*p,l*h,p*h,l*l,p*p,h*h,l*p*h,l**3,
                      l*p*p,l*h*h,l*l*p,p**3,p*h*h,l*l*h,p*p*h,h**3],axis=1)
    return np.column_stack([params[a+'_off'] + params[a+'_scale'] *
                            (terms @ params[a+'_num_coeff'])/(terms @ params[a+'_den_coeff'])
                            for a in ('line','samp')])


def solve_ground(enu):
    desired = to_raster(enu)
    ground = enu.copy()
    ground[:,2] = 0
    for _ in range(5):
        current = to_raster(ground)
        jac = np.stack([to_raster(ground+d)-current for d in np.eye(3)[:2]],axis=-1)
        ground[:,:2] -= np.linalg.solve(jac,(current-desired)[...,None])[...,0]
    error = np.max(np.abs(to_raster(ground)-desired))
    assert error < 1e-5
    return ground, error


if __name__ == '__main__':
    from east_fem import points
    face = points()
    ground, error = solve_ground(face)
    delta = ground[:,0] - 115.175
    result = dict(reference_lat_lon_height=[float(np.rad2deg(lat0)),float(np.rad2deg(lon0)),height0],
                  ground='local ENU plane z=0, the level of the pyramid base',
                  face_enu_m=face.tolist(), corresponding_ground_enu_m=ground.tolist(),
                  maximum_rpc_roundtrip_pixel_error=float(error),
                  ground_east_of_east_foot_m_minmax=[float(delta.min()),float(delta.max())])
    (HERE/'east_layover.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['ground_east_of_east_foot_m_minmax'], error)
