"""Estrae i soli moduli usati, senza eseguirli dal deposito."""
from pathlib import Path
import shutil
import subprocess
import ast
HERE=Path(__file__).resolve().parent
R=Path('ARCHIVIO')
A=R/'42_sette_filtri_20261201'
B=R/'44_linea_manu_20261203/prog'
out=HERE/'base'
out.mkdir(exist_ok=True)
(out/'lib').mkdir(exist_ok=True)
for path in ('scene.py','ice/ice_slc.json','ice/east_layover.py'):
    dest=out/path
    dest.parent.mkdir(exist_ok=True)
    shutil.copyfile(A/'replica'/path,dest)
shutil.copytree(A/'replica/codice',out/'codice',ignore=shutil.ignore_patterns('__pycache__'),dirs_exist_ok=True)
for path in ('banco.py','focalizzazione.py','filtri.py','finestre_native.cpp'):
    shutil.copyfile(A/path,out/path)
reg=(A/'replica/registrazione.py').read_text().replace('workers=2','workers=1')
reg=reg.replace('mobile, centri):','mobile, centri, passo_grosso=.01):').replace('af.conj(), .01)','af.conj(), passo_grosso)')
reg=reg.replace('d+residuo, qualita','d+residuo, qualita, d')
(out/'registrazione.py').write_text(reg)
s=out/'scene.py'
s.write_text(s.read_text().replace("ARCHIVIO.parent / 'input'", "Path('DATI_SAR')"))
def take(p,names):
    t=p.read_text()
    fs=[ast.get_source_segment(t,x) for x in ast.parse(t).body if getattr(x,'name','') in names]
    assert len(fs)==len(names)
    return '\n\n'.join(fs)+'\n'
mod='import numpy as np\nimport scene\nfrom scipy.signal import ZoomFFT\n'
t=(B/'comune.py').read_text()
mod+=t[t.index('GCF5 ='):t.index('# Prova a vuoto')]
mod+=take(B/'comune.py',{'punti_enu','pixel_linea'})
mod+='N_RIF=10\n'+take(B/'traccia_linea.py',{'riquadri'})
mod+=take(A/'traccia.py',{'spettro_1hz'})+take(A/'replica/esegui.py',{'rumore'})
mod+=take(A/'replica/codice/biondistyle_20260923/chain.py',{'geometric_median'})
(out/'funzioni.py').write_text(mod)
subprocess.run(['g++','-std=c++17','-O3','-fPIC','-shared',str(out/'finestre_native.cpp'),'-o',str(out/'lib/finestre.so')],check=True)
