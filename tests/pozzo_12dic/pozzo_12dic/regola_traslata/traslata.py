"""Regola interna traslata (PROTOCOLLO.md). Uso: traslata.py tracking | mappe"""
import sys, json, csv
from pathlib import Path
import numpy as np
from scipy import ndimage
ROOT = Path('.')
sys.path.insert(0, str(ROOT / 'prog'))
import tracking as TR
from tracking import BASE, Scena, BANCHI
from focalizzazione import FuocoGeometrico
from funzioni import geometric_median, punti_enu
from filtri import linea
from misura import supporto, Z
D = ROOT / 'regola_traslata'
MIA = D / 'vettori'

def fai_tracking():
    TR.VEC = MIA
    for s in ('c1', 'c2', 'rumore'):
        TR.tracking(s, 'I', BANCHI['A'], workers=18, prima=0, passo=.0001)

def carica(s):
    f = (ROOT / 'vettori' / 'I_vera.npz') if s == 'vera' else (MIA / f'I_{s}.npz')
    with np.load(f) as d:
        assert float(d['passo']) == .0001 and int(d['prima']) == 0 and int(d['n']) == 1701 and float(d['B']) == 2.
        return d['y'][:, :, :2]

def mappa_score(v, seme=None):
    s = Scena('X50')
    geo = FuocoGeometrico(s, json.loads((BASE / 'ice/ice_slc.json').read_text())['properties'])
    scala = geo.scala(punti_enu(np.arange(149)), geo.tempo_orbita(np.array([0.])))
    kz = -2 * np.pi * s.T / s.banda / scala * (np.arange(1701) - 850)
    q = (v[:, :149] - geometric_median(v[:, 149:].reshape(-1, 2, 10, 2)).mean(1)[:, None]) * s.passo
    if seme is not None:
        q = q[np.random.default_rng(seme).permutation(len(q))]
    score, ratio = linea(q, kz, Z, 1300)
    return np.max(score, axis=2, where=ratio > .3, initial=0)

def esito(m, d, z=Z):
    target = m[128 + d:149 + d]; quiet = m[101 + d:122 + d]
    assert len(target) == len(quiet) == 21
    T, Q = target.sum(), quiet.sum()
    sub = m[101 + d:149 + d]
    i, j = np.unravel_index(sub.argmax(), sub.shape); i += 101 + d
    peak = m[i, j]; frac = 0.; nq = 0
    if peak > 0 and i >= 128 + d:
        lab, n = ndimage.label(target > 0, np.ones((3, 3)))
        g = lab == lab[i - 128 - d, j]
        nq = int(g.any(axis=0).sum()); frac = target[g].sum() / T
    ok = T > 0 and T >= 2 * Q and 135 + d <= i <= 145 + d and frac >= .5 and nq >= 4
    return int(ok), float(T), float(Q), int(i), float(z[j]), float(frac), nq

def mappe():
    serie = [('vera', 'vera', None), ('c1', 'c1', None), ('c2', 'c2', None), ('rumore', 'rumore', None)] + \
            [(f'perm{k}', 'vera', k) for k in range(1901, 1911)]
    righe = []; somm = []
    for nome, src, seme in serie:
        sc = mappa_score(carica(src), seme)
        for P in (10, 5):
            m = supporto(sc, P)
            if nome == 'vera' and P == 10:
                with np.load(ROOT / 'esiti/griglia_vera.npz') as g:
                    assert np.allclose(m[92:], g['G_vera_P10'], atol=1e-12), 'non ridà la griglia della prova interna'
            passa = []
            for d in range(-101, 1):
                e = esito(m, d)
                righe.append(dict(serie=nome, P=P, d=d, esito=e[0], T=e[1], Q=e[2], picco_P=e[3], picco_z=e[4], frazione=e[5], quote=e[6]))
                if e[0]: passa.append(d)
            somm.append(f'{nome} P={P}: {len(passa)}/102 partenze passano {passa}')
            print(somm[-1], flush=True)
    with (D / 'traslata.csv').open('w') as f:
        w = csv.DictWriter(f, fieldnames=righe[0]); w.writeheader(); w.writerows(righe)
    (D / 'ESITO_traslata.txt').write_text('\n'.join(somm) + '\n')

if __name__ == '__main__':
    {'tracking': fai_tracking, 'mappe': mappe}[sys.argv[1]]()
