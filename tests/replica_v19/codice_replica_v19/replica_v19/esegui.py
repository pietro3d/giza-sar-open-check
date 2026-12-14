"""Banco R/O, controlli e inventario quantitativo per ogni sezione."""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy import fft

import configurazione as cfg
from registrazione import registra
from scene import Scena, limiti_tile, prepara
from biondistyle_20260923.chain import geometric_median

HERE = Path(__file__).resolve().parent


def impronta(p):
    with Path(p).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def verifica():
    sigillo = json.loads((HERE/'SIGILLO.json').read_text())
    for p, v in sigillo['files_sha256'].items():
        if impronta(HERE/p) != v:
            raise SystemExit(f'Impronta non valida per {p}')


def salva(path, **arrays):
    tmp = path.with_suffix('.tmp.npz')
    np.savez_compressed(tmp, **arrays)
    tmp.replace(path)


def griglia(scena, linea):
    punti = linea['punti']
    centro = np.rint(scena.proietta(punti)).astype(int)
    spostamenti = np.array([[0, 0], [-40, 0], [40, 0]])
    # In range le posizioni di ciascun fianco contribuiscono a tre mediane
    # locali, tramite i vettori dei due vicini e della posizione corrente.
    pixel = centro[None, :, :]+spostamenti[:, None, :]
    validi = np.all((pixel-64 >= scena.limiti[0]) &
                    (pixel+64 <= scena.limiti[1]), axis=(0, 2))
    return pixel, validi


def finestre(scena, k, parte):
    t0, t1 = {'intera': (0., scena.T), 'prima': (0., scena.T/2),
              'seconda': (scena.T/2, scena.T)}[parte]
    semi = (t1-t0)/4
    dt = scena.T/scena.banda
    centri = np.linspace(t0+semi+dt/2, t1-semi-dt/2, k)
    return centri, semi, dt


def rumore(spettro, seed=4):
    rng = np.random.default_rng(seed)
    fase = rng.uniform(-np.pi, np.pi, spettro.shape)
    return np.abs(spettro)*np.exp(1j*fase)


def traccia(slc_spettro, tempo, valido, pixel, centri, semi, dt):
    y = np.empty((len(centri), *pixel.shape[:-1], 3))
    a, b = np.cos(np.pi*tempo/semi), np.sin(np.pi*tempo/semi)

    def ricostruisci(t):
        # Il bordo Hamming è duro come nella cartella 13.
        peso = .54+.46*(a*np.cos(np.pi*t/semi)+b*np.sin(np.pi*t/semi))
        peso *= valido & (tempo >= t-semi) & (tempo < t+semi)
        return fft.ifft2(slc_spettro*peso, workers=2)

    inizio = time.monotonic()
    for i, t in enumerate(centri):
        ref, off = [ricostruisci(t+s*dt/2) for s in (-1, 1)]
        y[i] = registra(ref, off, pixel.reshape(-1, 2)).reshape(y.shape[1:])
        if (i+1) % 400 == 0:
            print(f'  {i+1}/{len(centri)} coppie, {time.monotonic()-inizio:.1f} s', flush=True)
    return y


def sottrai_fianchi(y, passo):
    y = y[..., :2]*passo
    if not np.all(np.isfinite(y)):
        raise ValueError('Spostamenti non finiti')
    idx = np.clip(np.arange(y.shape[2])[:, None]+[-1, 0, 1], 0, y.shape[2]-1)
    g = geometric_median(y[:, 1:, idx, :], iterations=40)
    return y[:, 0]-g.mean(axis=1)


def fuoco_linea(s, y, punti, centri, w, tipo):
    from fuoco import fuoco, supporto
    q = sottrai_fianchi(y, s.passo)
    if tipo == 'mescolato':
        q = q[np.random.default_rng(1901).permutation(len(q))]
    kz = s.kz(punti, centri)
    m = np.stack([fuoco(q[:, i], kz[i], cfg.PROFONDITA, w) for i in range(len(punti))])
    return m, supporto(m), q


def analizza(s, linea, parte, k, w, modalita, radice):
    cartella = radice/s.nome
    cartella.mkdir(parents=True, exist_ok=True)
    prefisso = f"{linea['nome']}_{k}_{w}_{parte}_{modalita}"
    target = cartella/f'{prefisso}.npz'
    if target.exists():
        return
    pixel, val = griglia(s, linea)
    inz = np.flatnonzero(val)
    if not len(inz):
        msg = dict(nome=linea['nome'], stato='fuori dai campioni SLC locali',
                   centri_min=pixel.min(axis=(0, 1)).tolist(), centri_max=pixel.max(axis=(0, 1)).tolist())
        target.with_suffix('.json').write_text(json.dumps(msg, ensure_ascii=False)+'\n')
        return
    print(s.nome, prefisso, f'{val.sum()}/{len(val)} posizioni', flush=True)
    pv = pixel[:, val]
    centri, semi, dt = finestre(s, k, parte)
    ptrack = cartella/f'tracking_{linea["nome"]}_{k}_{parte}_{modalita}.npz'
    if ptrack.exists():
        with np.load(ptrack) as f:
            y = f['y']
    else:
        iniz, a, sp, tempo, valido = prepara(s, pv.reshape(-1, 2))
        if modalita == 'rumore':
            sp = rumore(sp)
        y = traccia(sp, tempo, valido, pv-iniz, centri, semi, dt)
        salva(ptrack, y=y, pixel=pv, origine=iniz, forma=a.shape,
              coppie_s=centri, separazione_s=dt, semiampiezza_s=semi)
    modi = ['nominale', 'mescolato'] if modalita == 'reale' and parte == 'intera' else ['nominale']
    risultati = {}
    for tipo in modi:
        # Gli indici non contigui sono separati esplicitamente per P=8.
        m, _, q = fuoco_linea(s, y, linea['punti'][val], centri, w, tipo)
        from fuoco import supporto
        pieno = np.zeros((len(val), m.shape[1]))
        pieno[val] = m
        p = supporto(pieno)[val]
        for chiave, matrice in [('p1', m), ('p8', p)]:
            sez = np.full((len(val), len(cfg.PROFONDITA)), np.nan)
            sez[val] = matrice
            risultati[f'{chiave}_{tipo}'] = sez
        risultati[f'q_{tipo}'] = q
    salva(target, x=linea['x'], z=cfg.PROFONDITA, validi=val,
          qualita_mediana=np.median(y[..., 2]),
          percentuale_zeri=np.mean(np.all(y[:, 0, :, :2] == 0, axis=-1))*100, **risultati)


def iniezioni(s, radice):
    from iniezione import aggiunta, copertura, _banco
    cartella = radice/s.nome
    cartella.mkdir(parents=True, exist_ok=True)
    target = cartella/'iniezione.json'
    if target.exists():
        return
    punti = _banco(s.nome.lower())[0]
    # Tratto di 25 m lungo il range nativo, sul pixel mediano dei riflettori.
    c = np.rint(np.median(s.proietta(punti), axis=0)).astype(int)
    rg = np.rint(np.arange(-12., 13.) / s.passo[1]).astype(int)
    pixel = c[None, None, :]+np.array([[0, 0], [-40, 0], [40, 0]])[:, None, :]
    pixel = pixel + np.column_stack((np.zeros(len(rg), dtype=int), rg))[None, :, :]
    limite = np.all((pixel-64 >= s.limiti[0]) & (pixel+64 <= s.limiti[1]))
    if not limite:
        target.write_text(json.dumps({'stato': 'tratto iniezione fuori dai campioni locali'})+'\n')
        return
    iniz, a, sp, tempo, valido = prepara(s, pixel.reshape(-1, 2))
    locale = lambda p: s.proietta(p)-iniz
    n_cov = int(copertura(s.nome, a.shape, locale)[1].sum())
    centri, semi, dt = finestre(s, 295, 'intera')
    # Coordinate al centro della faccia per la matrice di steering della
    # sezione di riposta, utilizzata come diagnostica.
    punto = np.median(punti, axis=0)
    enu_p = np.broadcast_to(punto, (len(rg), 3))
    y0 = traccia(sp, tempo, valido, pixel-iniz, centri, semi, dt)
    _, p0, q0 = fuoco_linea(s, y0, enu_p, centri, 175, 'nominale')
    ante = np.column_stack((np.ones(len(centri)), np.cos(2*np.pi*2.3*(centri-s.T/2)),
                            np.sin(2*np.pi*2.3*(centri-s.T/2))))
    inv = np.linalg.pinv(ante)
    residuo0 = q0.reshape(len(centri), -1)
    fond = np.linalg.norm((inv@residuo0)[1:])
    record = []
    for amp in (1, 3, 10, 30, 100, 300, 1000):
        for fase in (0., np.pi/2, np.pi, 3*np.pi/2):
            print(s.nome, 'iniezione', amp, 'µm', fase, flush=True)
            nome = cartella/f'iniezione_{amp}_{round(fase/(np.pi/2))}.npz'
            if nome.exists():
                with np.load(nome) as f:
                    p, q = f['p'], f['q']
            else:
                spostato = sp+aggiunta(s.nome, tempo, a, locale, amp, fase, valido, s.fc)
                y = traccia(spostato, tempo, valido, pixel-iniz, centri, semi, dt)
                _, p, q = fuoco_linea(s, y, enu_p, centri, 175, 'nominale')
                salva(nome, p=p, q=q)
            delta = (q-q0).reshape(len(centri), -1)
            fit = inv@delta
            rapporto = np.linalg.norm(fit[1:])/max(fond, 1e-300)
            def r2(f):
                tot = np.sum((delta-delta.mean(0))**2)
                return float(1-np.sum((delta-f)**2)/tot) if tot else 0.
            record.append(dict(micrometri=amp, fase=fase, r2_tono=r2(ante@fit),
                               rapporto_tono_fondo=float(rapporto), p8_max=float(p.max()),
                               p8_nuove=int(np.count_nonzero((p > 0) & (p0 == 0)))))
    target.write_text(json.dumps(dict(riflettori_coperti=n_cov, n_riflettori=24, fondo_tono=fond,
                                       p8_fondo=float(p0.max()), livelli=record), indent=2)+'\n')


def copertura():
    risultato = {}
    for nome in cfg.RIPRESE:
        s = Scena(nome)
        risultato[nome] = {}
        for l in cfg.camere(s)+cfg.da_fonti(s):
            pixel, val = griglia(s, l)
            est = limiti_tile(s, pixel[:, val].reshape(-1, 2)) if val.any() else None
            risultato[nome][l['nome']] = dict(centri_min=pixel.min(axis=(0, 1)).tolist(),
                centri_max=pixel.max(axis=(0, 1)).tolist(), validi=int(val.sum()), totali=len(val),
                forma=(est[1]-est[0]).tolist() if est else None)
    print(json.dumps(risultato, indent=2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('prova', choices=['copertura', 'nominale', 'negativi', 'meta', 'iniezione'])
    parser.add_argument('scena', nargs='?', choices=cfg.RIPRESE)
    parser.add_argument('--linea', action='append')
    parser.add_argument('--k', type=int, choices=[295, 3360])
    args = parser.parse_args()
    if args.prova == 'copertura':
        copertura()
        return
    verifica()
    s = Scena(args.scena)
    radice = HERE/'risultati'
    if args.prova == 'iniezione':
        iniezioni(s, radice)
        return
    for l in cfg.camere(s)+cfg.da_fonti(s):
        if args.linea and l['nome'] not in args.linea:
            continue
        controllo = not l['bersagli']
        if args.prova == 'nominale' and controllo:
            continue
        if args.prova == 'meta' and controllo:
            continue
        parti = ('prima', 'seconda') if args.prova == 'meta' else ('intera',)
        for k, w in l['banchi']:
            if args.k and k != args.k:
                continue
            for parte in parti:
                if args.prova == 'negativi':
                    modalita = ('reale', 'rumore') if controllo else ('rumore',)
                else:
                    modalita = ('reale',)
                for m in modalita:
                    analizza(s, l, parte, k, w, m, radice)


if __name__ == '__main__':
    main()
