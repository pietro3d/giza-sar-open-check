"""Estrae i raster, senza rendering della pagina. Avviare con python3 di sistema."""
from pathlib import Path
import os
import csv
import hashlib
import fitz

ROOT = Path(__file__).resolve().parent
BASE = Path(os.environ.get("GIZA", "."))
MDPI = BASE / "02_nostri_conti/cheope_calibrazione/rilettura_fonti_team_20260913/fonti_paper/biondi_mdpi_final.pdf"
PRE = BASE / "01_loro/paper_2022_RemoteSensing.pdf"
COPPIE = {23:(23,206,15,488),24:(24,211,16,489),25:(24,212,16,490),
          26:(24,213,17,512),27:(25,217,17,519),28:(25,219,18,554),37:(28,246,21,564)}
DEST = ROOT / 'misure'
TMP = ROOT / 'raster'


def get(pdf, page, num):
    info = next(im for im in pdf[page-1].get_images() if im[0] == num)
    pix = fitz.Pixmap(pdf,num)
    mask = pdf.xref_stream_raw(info[1]) if info[1] else b''
    return dict(pagina=page, oggetto=num, pixel_x=pix.width, pixel_y=pix.height,
                codifica=info[8], sha_flusso=sha(pdf.xref_stream_raw(num)),
                sha_rgb=sha(pix.samples), sha_alpha=sha(mask) if mask else '-'), pix


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    DEST.mkdir(exist_ok=True)
    TMP.mkdir(exist_ok=True)
    with fitz.open(MDPI) as f, fitz.open(PRE) as p:
        assert (len(f),len(p)) == (46,37)
        righe=[]
        for fig,(pg,xref,pp,old) in COPPIE.items():
            r, im = get(f,pg,xref)
            s, _ = get(p,pp,old)
            im.save(TMP/f'{fig}.png')
            same = r['sha_rgb']==s['sha_rgb'] and r['sha_alpha']==s['sha_alpha']
            for versione, valori in [('rivista',r),('prestampa',s)]:
                righe.append(dict(fig=fig, versione=versione, **valori, RGB_alpha_uguali=same))
        with (DEST/'fonti.csv').open('w',newline='') as stream:
            out=csv.DictWriter(stream, fieldnames=righe[0],lineterminator='\n')
            out.writeheader()
            out.writerows(righe)
        (DEST/'pdf.sha256').write_text(''.join(f'{sha(i.read_bytes())}  {i}\n' for i in [MDPI,PRE]))


if __name__ == '__main__':
    main()
