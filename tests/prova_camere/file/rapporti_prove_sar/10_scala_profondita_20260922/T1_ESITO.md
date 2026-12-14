# T1, invarianza di scala: esito

Protocollo: PROTOCOLLO.md, sha256 4eb04b01b3b6ddf9252138ea8bd55344a6c7de8b4034cc9979853ae08dd3e896,
sigillato 2026-09-22T21:28:15Z e inviato per email prima del calcolo.

## Esito registrato secondo il criterio fissato

**NON SUPERATO** al criterio di 1e-9 fissato prima. Codice `t1_invarianza.py`, dati `T1_RISULTATI.json`.

| Esponente | Inversione | Errore massimo | Mediana | Casi sopra 1e-9 |
|---|---|---|---|---|
| con i | aggiunta | 8,7e-13 | 3,8e-13 | 0/200 |
| con i | pinv | 1,8e-5 | 7,2e-13 | 9/200 |
| con i | pinv troncata | 9,6e-11 | 7,0e-13 | 0/200 |
| con i | Tikhonov | 3,1e-12 | 5,0e-13 | 0/200 |
| senza i | aggiunta | 4,1e-15 | 8,1e-16 | 0/200 |
| senza i | pinv | 0,21 | 4,3e-3 | 175/200 |
| senza i | pinv troncata | 2,2e-13 | 4,3e-14 | 0/200 |
| senza i | Tikhonov | 4,7e-14 | 9,4e-15 | 0/200 |

T1a (algebra simbolica): l'esponente 2 pi Kz t z è invariante per lambda -> s lambda, z -> s z. VERO.
Controllo di non banalità: cambiando solo lambda e non la griglia, h cambia nel 100% dei casi. Il test non è banale.

## Diagnosi (dopo il risultato, dichiarata come tale)

Falliscono solo i casi con la pseudoinversa NON troncata. Le matrici A e A_s differiscono al massimo
di 5e-12 (imag) e 5e-10 (reale), cioè di arrotondamenti di macchina, perché s*lambda e s*z non sono
esatti in virgola mobile; la pseudoinversa non regolarizzata di una matrice mal condizionata li amplifica.
La variante senza i (esponenziali reali) è la più mal condizionata, ed è anche fisicamente priva di senso;
è stata provata solo perché la stampa dell'equazione 22 non mostra l'unità immaginaria.

Prova diagnostica `t1_diagnosi.py`, dati `T1_DIAGNOSI.json`: 400 casi con s potenza di 2 (moltiplicazione
esatta). A_s è identica bit per bit ad A in 400 casi su 400; errore massimo su h, per tutte le quattro
inversioni compresa la pinv, uguale a 0.

## Lettura

L'invarianza è esatta: è un'identità algebrica sull'operatore, e numericamente l'unica deviazione è
l'amplificazione degli arrotondamenti da parte di un'inversione non regolarizzata. Il criterio 1e-9 era
fissato male per la pinv non troncata; lo si dichiara come errore nostro di progettazione del criterio,
non si modifica l'esito registrato.

Conseguenza: con l'operatore pubblicato, per qualunque Y, qualunque numero di canali, qualunque baseline
e qualunque inversione, moltiplicare lambda acustica (cioè v/f) per s produce la stessa immagine con
l'asse z moltiplicato per s. La forma relativa lungo z viene dai dati; la scala in metri viene da v/f
(e allo stesso modo da B, r e theta, che entrano nello stesso rapporto).
