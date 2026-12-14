"""Diagnostica a posteriori (non cambia l'esito sigillato): cosa c'è nelle mappe di Campbell prima dei filtri."""
import sys, json
from pathlib import Path
import numpy as np
R = Path('.')
sys.path.insert(0, str(R / 'campbell'))
import prova_campbell as C
from filtri import linea, apertura
for tag in ('A', 'G'):
    F = sorted((R / 'campbell').glob(f'esiti_{tag}_*'))[-1]
    print('==', F.name)
    for nome, d in [('centrale', 0)] + [(f'parallela_{x}', x) for x in (-120, -80, -40, 40, 80, 120)] + [('rumore', 0)]:
        with np.load(F / f'{nome}.npz') as f:
            q = f['q']; y = f['y']
        s, b = linea(q, C.numeri_onda(d), C.Z, C.W)
        aperto = s.max(axis=2)
        v = np.max(s, axis=2, where=b > C.BA, initial=0)
        m = np.where(apertura(v > 0, C.P, 0), v, 0)
        m5 = np.where(apertura(v > 0, 5, 0), v, 0)
        i, j = np.unravel_index(aperto.argmax(), aperto.shape)
        print(f'{nome:15} |q| mediana {np.median(np.hypot(*np.moveaxis(q,-1,0))):.2e} m  aperto max {aperto.max():.4f} a P{i} z {C.Z[j]}  somma aperta centro/ovest/est {aperto[25:36].sum():.2f}/{aperto[3:14].sum():.2f}/{aperto[47:58].sum():.2f}  celle b/a>0.3 {int((v>0).sum())}  dopo P10 {int((m>0).sum())}  dopo P5 {int((m5>0).sum())} (centro {m5[25:36].sum():.3f} ovest {m5[3:14].sum():.3f} est {m5[47:58].sum():.3f})')
