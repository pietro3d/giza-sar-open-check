"""Letture del fuoco in frequenza temporale e scala geometrica per X50."""
from datetime import datetime

import numpy as np

from banco import K, LARGHEZZA
from scene import BASE, LAMBDA, ORIGINE

METODI = ("lineare", "orbita", "per_look", "per_look_bordo_scena", "v19")


class FuocoGeometrico:
    def __init__(self, scena, props):
        self.scena = scena
        t = np.linspace(0, scena.T, 8001)
        rel = (scena.posizioni(t)-ORIGINE) @ BASE.T
        los = rel/np.linalg.norm(rel, axis=1, keepdims=True)
        az = np.cross(los[len(t)//2], [0., 0., 1.])
        az /= np.linalg.norm(az)
        curva = 2*scena.fc/299792458*scena.passo[0]*(los @ az)
        curva -= curva[len(t)//2]
        if not (np.diff(curva) > 0).all():
            raise ValueError("Curva frequenza-tempo non invertibile")
        self.tempi = t
        self.curva_hz = -curva*scena.prf
        def utc(v):
            return datetime.fromisoformat(v.replace("Z", "+00:00")).timestamp()
        centro = (utc(props["start_datetime"]) + utc(props["end_datetime"]))/2
        self.stati_t = np.array([utc(s["time"])-centro+scena.T/2 for s in props["iceye:orbit_states"]])
        self.stati_v = np.array([s["velocity"] for s in props["iceye:orbit_states"]])

    def tempo_orbita(self, frequenze):
        esito = np.interp(frequenze, self.curva_hz[::-1], self.tempi[::-1], left=np.nan, right=np.nan)
        if not np.isfinite(esito).all():
            raise ValueError(f"Frequenza fuori dalla curva orbitale: {frequenze}")
        return esito

    def scala(self, punti, tempi):
        pos = self.scena.posizioni(tempi)
        velocita = np.stack([np.interp(tempi, self.stati_t, v) for v in self.stati_v.T], axis=1)
        sito = ORIGINE + punti @ BASE
        los = pos[None, :, :] - sito[:, None, :]
        r = np.linalg.norm(los, axis=2)
        los /= r[:, :, None]
        proiezione = np.sum(los*velocita[None, :, :], axis=2)
        v_perp = np.linalg.norm(velocita[None, :, :] - proiezione[:, :, None]*los, axis=2)
        sin_theta = np.sqrt(1 - (los @ BASE[2])**2)
        return LAMBDA*r*sin_theta/(2*v_perp)

    def numeri_onda(self, punti, centro, centro_intero):
        indici = np.arange(K) - (K-1)/2
        freqs = centro + indici
        t = self.tempo_orbita(freqs)
        centro_t = t[K//2]
        s_centro = self.scala(punti, np.array([centro_t]))
        s_look = self.scala(punti, t)
        bordo_banco = centro - K/2 - LARGHEZZA/2
        bordo_scena = centro_intero - self.scena.banda/2
        # L'estremo nominale del nucleo può eccedere lievemente la curva
        # proiettata. Si usa il bordo coperto da entrambe le definizioni.
        bordo_scena = max(bordo_scena, self.curva_hz[-1])
        dt_lineare = self.scena.T/self.scena.banda
        kz = {
            "lineare": -2*np.pi*indici*dt_lineare/s_centro,
            "orbita": 2*np.pi*(t-centro_t)/s_centro,
            "per_look": 2*np.pi*(t-self.tempo_orbita(bordo_banco))/s_look,
            "per_look_bordo_scena": 2*np.pi*(t-self.tempo_orbita(bordo_scena))/s_look,
            "v19": self.scena.kz(punti, t),
        }
        linearizzazione = np.median(abs(np.diff(kz["lineare"], axis=1)))
        geometria = {"tempo_prima_ultima_coppia_s": [float(t[0]), float(t[-1])],
                     "delta_temporale_mediano_s": float(np.median(-np.diff(t))),
                     "dt_lineare_s_per_Hz": dt_lineare,
                     "bordi_inferiori_Hz": [bordo_banco, bordo_scena],
                     "s_centro_mediana_m_s": float(np.median(s_centro)),
                     "s_look_min_max_m_s": [float(s_look.min()), float(s_look.max())],
                     "scala_primo_zero_numeratore_m": float(2*np.pi/linearizzazione)}
        # Sottrarre una costante per riga è una rotazione della base del fit.
        return {m: k - k[:, K//2:K//2+1] for m, k in kz.items()}, geometria
