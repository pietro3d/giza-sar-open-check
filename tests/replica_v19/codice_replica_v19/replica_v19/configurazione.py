"""Coordinate e configurazioni congelate prima del calcolo SAR."""
import json

import numpy as np

from scene import ARCHIVIO, enu

PROFONDITA = np.arange(.25, 150.01, .5)
SPOSTAMENTI = [(s, z) for s in (-12, -6, 0, 6, 12) for z in (-12, -6, 0, 6, 12)
               if (s, z) != (0, 0)]
RIPRESE = ('1004', '0916', 'X50')
LUNGO = (3360, 1300)
OSIRIDE = ((3360, 1990), (295, 175))


def linea(nome, centro, bersagli=(), banchi=(LUNGO,), n=37, verso=(1., 0.)):
    direzione = np.array([*verso, 0.])
    direzione /= np.linalg.norm(direzione)
    coordinata = np.arange(-n, n+1, dtype=float)
    punti = np.asarray(centro)+coordinata[:, None]*direzione
    return dict(nome=nome, punti=punti, x=coordinata, bersagli=bersagli, banchi=banchi)


def camere(scena):
    base = ARCHIVIO / '02_nostri_conti/cheope_calibrazione'
    reg = json.loads((base/'geometria_v2/targets.json').read_text())
    hold = json.loads((base/'holdout_geometria/targets.json').read_text())
    re = reg['targets'][0]['nominal_envelope_m']
    g = hold['grand_gallery']
    p0 = np.array(g['southern_virtual_floor_reference_m'])
    p1 = np.array(g['northern_ascending_floor_reference_m'])
    cg = p0+(20-p0[1])/(p1[1]-p0[1])*(p1-p0)
    z_sot = hold['subterranean']['roof_reference_inch'][2]*.0254
    dati = [
        ('re', 'Re', (np.mean(re['E']), np.mean(re['N']), 0.),
         (np.ptp(re['E'])/2, np.ptp(re['N'])/2), re['z']),
        ('regina', 'Regina', ((1.8288+7.8232)/2, 0., 0.),
         ((7.8232-1.8288)/2, 2.5908), (21.19376, 27.39898)),
        ('galleria', 'Grande Galleria', (cg[0], 20., 0.),
         (.45, 15.), (cg[2]+1., cg[2]+7.5)),
        ('sotterranea', 'Sotterranea', ((302.9-250.6)*.0254/2, (-40.-366.)*.0254/2, 0.),
         ((302.9+250.6)*.0254/2, (-40.+366.)*.0254/2), (abs(z_sot), abs(z_sot)+3.)),
    ]
    linee = []
    for chiave, nome, centro, semidim, z in dati:
        quota = np.mean(z)*(1 if chiave != 'sotterranea' else -1)
        centro = (*centro[:2], quota)
        verso = scena.verso_range(centro)
        semi = np.min(np.array(semidim)/np.maximum(np.abs(verso), 1e-15))
        linee.append(linea(chiave, centro, [(nome, -semi, semi, *z)], verso=verso))
    return linee



def da_fonti(scena):
    fonti = json.loads(open('fonti_geometria.json').read())
    risultati = []
    def centro(item):
        return enu(item['lat_deg'], item['lon_deg'], item['hae_m'])

    for nome, item in fonti['osiride']['livelli'].items():
        c = centro(item)
        semi = item['semilarghezza_E_m']
        box = ('Osiride '+nome, -semi, semi, *item['profondita_da_strada_modello_m'])
        risultati.append(linea('osiride_'+nome, c, [box], OSIRIDE, n=32,
                               verso=scena.verso_range(c)))

    for nome, item in fonti['cimitero_ovest']['linee'].items():
        c = centro(item)
        semi = item['semilarghezza_E_m']
        box = [(nome, -semi, semi, *item['profondita_m'])] if not nome.startswith('GPR_fondo') else []
        risultati.append(linea('gpr_'+nome, c, box, (LUNGO,), n=24, verso=(1., 0.)))

    for nome, item in fonti['controlli_ambientali'].items():
        c = centro(item)
        risultati.append(linea(nome, c, banchi=(LUNGO, *OSIRIDE), n=30,
                               verso=scena.verso_range(c)))
    return risultati
