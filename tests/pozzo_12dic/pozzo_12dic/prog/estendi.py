"""Intero banco G a supporto della sola verifica di riproducibilità dell'immagine."""
from tracking import tracking, BANCHI
if __name__=='__main__':
    tracking('vera','I',BANCHI['A'],workers=18,prima=0,passo=.0001)
