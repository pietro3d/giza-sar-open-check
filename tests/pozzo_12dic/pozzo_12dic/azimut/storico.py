"""Ricalcolo da y_centro prima dei fianchi. Eseguire anche senza rieseguire la registrazione."""
import csv
import numpy as np
from sorgenti import QUI, R

SERI = ('manu_reale_intera', 'c1_reale_intera', 'manu_reale_seconda', 'manu_reale_prima')


def scrivi(nome, righe):
    with (QUI / nome).open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=righe[0].keys(), lineterminator='\n')
        out.writeheader()
        out.writerows(righe)


def leggi(serie):
    p1 = R / '44_linea_manu_20261203' / 'tracking' / f'K3360_{serie}.npz'
    p2 = R / '45_banco_2hz_20261204' / 'tracking' / f'K3360_gap2_{serie}.npz'
    with np.load(p1) as d1, np.load(p2) as d2:
        assert np.array_equal(d1['pixel_centro'], d2['pixel_centro'])
        return d1['pixel_centro'], d1['y_centro'][..., :2], d2['y_centro'][..., :2]


def rms(a):
    return float(np.sqrt(np.mean(a*a)))


def mediana_r(a, b):
    a = a - a.mean(axis=0)
    b = b - b.mean(axis=0)
    return float(np.median(np.sum(a*b, axis=0) / np.sqrt(np.sum(a*a, axis=0)*np.sum(b*b, axis=0))))


def errore(a, b):
    return b-(a[:-1]+a[1:])


def metriche(nome, asse, y1, y2):
    a, b = y1[..., asse], y2[..., asse]
    somma = a[:-1]+a[1:]
    e = b-somma
    n = np.rint(e * 10000).astype(int)
    salti = abs(n) > 50
    energia = np.sum(e[salti]**2)/np.sum(e**2)
    return dict(serie=nome, asse=['azimut','range'][asse], posizioni=b.shape[1], n=b.size,
                r_mediana=mediana_r(b, somma), rms_2_su_1=rms(b)/rms(a), rms_2_su_somma=rms(b)/rms(somma),
                rms_1=rms(a), rms_2=rms(b), rms_errore=rms(e), rms_errore_su_2=rms(e)/rms(b),
                salti_oltre_50=int(salti.sum()), frazione_energia_salti=energia,
                min_salto_ass=int(abs(n[salti]).min()) if salti.any() else '-',
                max_salto_ass=int(abs(n[salti]).max()) if salti.any() else '-',
                max_altri_ass=int(abs(n[~salti]).max()))


if __name__ == '__main__':
    righe = []
    for nome in SERI:
        _, a, b = leggi(nome)
        righe.extend(metriche(nome, asse, a, b) for asse in (0, 1))
    scrivi('storico.csv', righe)
