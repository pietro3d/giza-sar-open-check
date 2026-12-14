"""Statistiche congelate per bersagli e controlli."""
import json
from pathlib import Path

import numpy as np

import configurazione as cfg
from esegui import HERE, verifica
from fuoco import componenti
from scene import Scena


def contrasto(a, x, z, box, dx=0., dz=0.):
    _, x0, x1, z0, z1 = box
    x = x[:, None]-dx
    z = z[None, :]-dz
    d = np.maximum(np.maximum(x0-x, x-x1), np.maximum(z0-z, z-z1))
    dentro, corona = d <= 0, (d >= 2.) & (d <= 8.)
    if not dentro.any() or not corona.any():
        return None
    if not np.isfinite(a[dentro]).all() or np.isfinite(a[corona]).mean() < .99:
        return None
    return float(np.mean(a[dentro])-np.nanmean(a[corona]))


def rango(d, controlli, minimo):
    validi = [v for v in controlli if v is not None]
    if d is None or len(validi) < minimo:
        return None
    return [sum(v < d for v in validi), len(validi)]


def esito_sezioni():
    radice = HERE/'risultati'
    uscite, quadro = [], []
    for nome in cfg.RIPRESE:
        s = Scena(nome)
        linee = cfg.camere(s)+cfg.da_fonti(s)
        for l in linee:
            for k, w in l['banchi']:
                def leggi(chiave, parte='intera', modalita='reale'):
                    p = radice/nome/f'{chiave}_{k}_{w}_{parte}_{modalita}.npz'
                    if not p.exists():
                        return None
                    with np.load(p) as f:
                        return {c: f[c] for c in f.files if not c.startswith('q_')}

                dati = {(parte, m): leggi(l['nome'], parte, m) for parte, m in
                        [('intera', 'reale'), ('intera', 'rumore'), ('prima', 'reale'), ('seconda', 'reale')]}
                for (parte, m), a in dati.items():
                    if a is None:
                        continue
                    for tipo in ('nominale', 'mescolato'):
                        if f'p8_{tipo}' not in a:
                            continue
                        p = a[f'p8_{tipo}']
                        p1 = a[f'p1_{tipo}']
                        comp = componenti(np.nan_to_num(p))
                        uscite.append(dict(scena=nome, linea=l['nome'], K=k, W=w, parte=parte,
                                           tipo=tipo, slc=m, campioni=int(a['validi'].sum()),
                                           p1_frazione=float(np.mean(p1[a['validi']] > 0)),
                                           p8_frazione=float(np.mean(p[a['validi']] > 0)),
                                           p8_max=float(np.nanmax(p)), zeri=float(a['percentuale_zeri']),
                                           qualita=float(a['qualita_mediana']), **comp))
                for box in l['bersagli']:
                    def valuta(a, tipo='nominale', dx=0., dz=0.):
                        return None if a is None else contrasto(a[f'p8_{tipo}'], a['x'], a['z'], box, dx, dz)

                    principale = dati['intera', 'reale']
                    d = valuta(principale)
                    locali = [valuta(principale, dx=dx, dz=dz) for dx, dz in cfg.SPOSTAMENTI]
                    ambientali = {c['nome']: valuta(leggi(c['nome'])) for c in linee
                                  if not c['bersagli'] and (k, w) in c['banchi'] and
                                  c['nome'].startswith('gpr_') == l['nome'].startswith('gpr_')}
                    confronti = dict(mescolato=valuta(principale, 'mescolato'),
                                     sintetico=valuta(dati['intera', 'rumore']))
                    metadati = {}
                    for parte in ('prima', 'seconda'):
                        a = dati[parte, 'reale']
                        v = valuta(a)
                        ret = rango(v, [valuta(a, dx=dx, dz=dz) for dx, dz in cfg.SPOSTAMENTI], 16)
                        metadati[parte] = dict(D=v, rango=ret)
                    ra = rango(d, list(ambientali.values()), 1)
                    rl = rango(d, locali, 16)
                    fronti = [None if d is None or c is None else d > c for c in confronti.values()]
                    fronti += [None if r is None else r[0] == r[1] for r in (rl, ra)]
                    fronti += [None if o['rango'] is None else o['D'] > 0 and o['rango'][0] == o['rango'][1]
                               for o in metadati.values()]
                    segno = None if d is None else d > 0
                    fronti.insert(0, segno)
                    # Una sconfitta irrevocabile esclude la promozione. Il rapporto
                    # registra comunque separatamente le prove eseguite e quelle mancanti.
                    esito = 'NEGATIVO' if False in fronti else (
                        'NON VALUTABILE' if None in fronti else 'POSITIVO')
                    quadro.append(dict(scena=nome, linea=l['nome'], bersaglio=box[0], K=k, W=w,
                                       D=d, rango_locale=rl, rango_ambientale=ra, ambientali=ambientali,
                                       confronti=confronti, meta=metadati, criteri=fronti, esito=esito))
    return dict(quadri=quadro, sezioni=uscite)


if __name__ == '__main__':
    verifica()
    dati = esito_sezioni()
    (HERE/'ESITO_NUMERICO.json').write_text(json.dumps(dati, indent=2, allow_nan=False)+'\n')
