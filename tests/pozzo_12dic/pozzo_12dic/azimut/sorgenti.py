"""Ricopia le sole funzioni richieste da 42. Nessun import dai fascicoli sigillati."""
from pathlib import Path
import textwrap

QUI = Path(__file__).resolve().parent
R = Path('ARCHIVIO')
ORIG = R / '42_sette_filtri_20261201'


def estrai(file, prima, ultima):
    righe = (ORIG / file).read_text().splitlines()[prima-1:ultima]
    return f'\n\n# {file} righe {prima}-{ultima}\n' + textwrap.dedent('\n'.join(righe)) + '\n'


def copia():
    t = '"""Copia per il riesame, FFT a 1 thread. Rimossi gli import esterni al calcolo."""\n'
    t += 'from scipy.signal import ZoomFFT\n'
    t += estrai('replica/registrazione.py', 2, 88)
    t = t.replace('    from biondistyle_20260923.chain import _upsampled\n', '')
    t = t.replace('workers=2', 'workers=1')
    t += estrai('replica/codice/biondistyle_20260923/chain.py', 124, 137)
    t += estrai('traccia.py', 48, 60)
    t += '\nfrom pathlib import Path\nDATI = Path(' + repr(str(ORIG / 'input')) + ')\n'
    t += '\ndef leggi(r, nr):\n    a, na = 0, 76182\n'
    t += textwrap.indent(estrai('replica/scene.py', 73, 83), '    ')
    assert 'chdir' not in t
    (QUI / 'copia42.py').write_text(t)


if __name__ == '__main__':
    copia()
