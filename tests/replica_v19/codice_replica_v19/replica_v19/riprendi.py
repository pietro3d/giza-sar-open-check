"""Riprende il banco sigillato con un salvataggio intermedio della traccia."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
import fcntl
from functools import lru_cache
import json
import os
from pathlib import Path

import numpy as np

import configurazione as cfg
import esegui


RADICE = esegui.HERE / 'risultati'
BLOCCO = 200


@dataclass(frozen=True)
class Sezione:
    scena: str
    linea: str
    k: int
    w: int
    parte: str
    modalita: str
    posizioni: int
    bersaglio: bool

    @property
    def target(self):
        return RADICE / self.scena / (
            f'{self.linea}_{self.k}_{self.w}_{self.parte}_{self.modalita}.npz'
        )

    @property
    def motivo(self):
        p = self.target.with_suffix('.json')
        if p.is_file():
            return json.loads(p.read_text())['stato']
        if self.posizioni == 0:
            return 'fuori dai campioni SLC locali'
        return None

    @property
    def stato(self):
        if self.target.is_file():
            return 'calcolata'
        return 'non_valutabile' if self.motivo else 'mancante'

    @property
    def tracking(self):
        return self.target.parent / f'tracking_{self.linea}_{self.k}_{self.parte}_{self.modalita}.npz'


@lru_cache(maxsize=None)
def scena_e_linee(nome):
    scena = esegui.Scena(nome)
    return scena, {l['nome']: l for l in cfg.camere(scena) + cfg.da_fonti(scena)}


def inventario():
    sezioni = []
    for nome in cfg.RIPRESE:
        scena, linee = scena_e_linee(nome)
        for linea in linee.values():
            posizioni = int(esegui.griglia(scena, linea)[1].sum())
            bersaglio = bool(linea['bersagli'])
            modi = [('intera', 'reale'), ('intera', 'rumore')]
            if bersaglio:
                modi.extend([('prima', 'reale'), ('seconda', 'reale')])
            for k, w in linea['banchi']:
                for parte, modalita in modi:
                    sezioni.append(Sezione(nome, linea['nome'], k, w, parte, modalita,
                                            posizioni, bersaglio))
    return sezioni


def salva_checkpoint(percorso, dati):
    tmp = percorso.with_suffix('.tmp')
    with tmp.open('wb') as f:
        np.save(f, dati, allow_pickle=False)
        f.flush()
        os.fsync(f.fileno())
    tmp.replace(percorso)


def traccia_con_checkpoint(traccia, percorso):
    def calcola(sp, tempo, valido, pixel, centri, semi, dt):
        attesa = (*pixel.shape[:-1], 3)
        cumulata = np.empty((len(centri), *attesa))
        inizio = 0
        if percorso.is_file():
            dati = np.load(percorso, allow_pickle=False)
            inizio = len(dati)
            if (dati.shape[1:] != attesa or inizio > len(centri) or dati.dtype != np.float64
                    or (inizio != len(centri) and inizio % BLOCCO)):
                raise ValueError(f'Checkpoint incompatibile: {percorso}')
            cumulata[:inizio] = dati
        for i in range(inizio, len(centri), BLOCCO):
            fine = min(i + BLOCCO, len(centri))
            cumulata[i:fine] = traccia(sp, tempo, valido, pixel, centri[i:fine], semi, dt)
            salva_checkpoint(percorso, cumulata[:fine])
            print(f'{percorso.parent.parent.name}/{percorso.stem}: {fine}/{len(centri)} coppie salvate',
                  flush=True)
        return cumulata
    return calcola


def calcola_gruppo(sezioni, sigillo):
    s = sezioni[0]
    scena, linee = scena_e_linee(s.scena)
    percorso = s.tracking.parent / '.ripresa' / f'{s.tracking.stem}.{sigillo}.npy'
    percorso.parent.mkdir(parents=True, exist_ok=True)
    originale = esegui.traccia
    esegui.traccia = traccia_con_checkpoint(originale, percorso)
    try:
        for s in sezioni:
            if s.stato == 'mancante':
                esegui.analizza(scena, linee[s.linea], s.parte, s.k, s.w, s.modalita, RADICE)
                if not s.target.is_file():
                    raise RuntimeError(f'Sezione senza risultato: {s.target}')
                print(f'Completata {s.scena}/{s.target.name}', flush=True)
    finally:
        esegui.traccia = originale
    percorso.unlink(missing_ok=True)


def riepilogo(sezioni):
    conti = Counter(s.stato for s in sezioni)
    for stato in ('calcolata', 'non_valutabile', 'mancante'):
        print(f'{stato}: {conti[stato]}/{len(sezioni)}', flush=True)
    return conti['mancante']


def priorita(gruppo):
    s = gruppo[0]
    primario = s.linea in ('re', 'regina', 'osiride_L1', 'osiride_L2', 'osiride_L3')
    return (not s.tracking.is_file(), not primario, s.parte != 'intera',
            s.modalita != 'reale', s.linea, s.scena)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lavori', type=int, default=14)
    parser.add_argument('--stato', action='store_true')
    args = parser.parse_args()
    if args.lavori < 1:
        parser.error('--lavori richiede un intero positivo')
    esegui.verifica()
    sezioni = inventario()
    if not riepilogo(sezioni) or args.stato:
        return
    sigillo = esegui.impronta(esegui.HERE / 'SIGILLO.json')
    # Il lock vale per tutte le sezioni e le cache della cartella di lavoro.
    with (RADICE / '.ripresa.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit('Una ripresa è già in corso nella stessa cartella.')
        gruppi = defaultdict(list)
        for s in sezioni:
            if s.stato == 'mancante':
                gruppi[s.tracking].append(s)
        errori = []
        with ProcessPoolExecutor(max_workers=args.lavori) as pool:
            lavori = {pool.submit(calcola_gruppo, g, sigillo): g
                      for g in sorted(gruppi.values(), key=priorita)}
            for futuro in as_completed(lavori):
                try:
                    futuro.result()
                except Exception as e:
                    s = lavori[futuro][0]
                    errore = f'{s.scena}/{s.tracking.name}: {e!r}'
                    print(errore, flush=True)
                    errori.append(errore)
        if riepilogo(sezioni) or errori:
            raise SystemExit(f'Ripresa incompleta. Gruppi con errori: {len(errori)}')


if __name__ == '__main__':
    main()
