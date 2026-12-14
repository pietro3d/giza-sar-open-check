# Esito del test delle camere note, catena in stile Biondi

23/9/2026. Protocollo sigillato alle 13:17:29 UTC (`SIGILLO.json`, sha256 d74fb2f5…), prima di aprire le immagini
radar. Nessun file sigillato è stato modificato dopo. Dati completi in `ESITO.json`, registro in `run.log`.

## Esito registrato secondo la regola fissata prima: NEGATIVO, 0 camere trovate su 7

| Scena | Camera | D (camera − guscio) | Rango fra le posizioni spostate | Trovata |
|---|---|---|---|---|
| 4/10 | Regina | +0,126 (segno opposto alla taratura) | 20 su 24 | no |
| 4/10 | Grande Galleria | −0,010 | 3 su 16 | no |
| 4/10 | Camera sotterranea | +0,120 (segno opposto) | 8 su 21 | no |
| 16/9 | Re | non valutabile, copertura insufficiente | 8 controlli idonei | no |
| 16/9 | Regina | non valutabile | 16 controlli idonei, camera senza copertura | no |
| 16/9 | Grande Galleria | non valutabile | 5 controlli idonei | no |
| 16/9 | Camera sotterranea | −0,072 | 15 su 23 | no |

Le previsioni valutabili sono 4, e nessuna riesce. Le altre 3 non si possono valutare, perché nei punti delle camere il
fuoco non è definito. Secondo il protocollo contano come non trovate.

## La taratura sulla camera del Re non riesce nemmeno scegliendo il meglio

Scelte provate: 164 (banco × segno × 41 valori di λ_eff). Idonee: 82, tutte del banco P1. Il banco P2 non ha mai
abbastanza punti con segnale. Anche prendendo la migliore delle 82, il Re batte solo 15 delle 24 posizioni spostate.
Nessuna impostazione lo distingue da un punto qualunque della piramide. Taratura congelata: banco P1, segno −1,
λ_eff = 0,50 m, D < 0.

## La causa, e il risultato più importante

Il limite non sta nelle camere, sta nella misura. Con le coppie di BiondiProtocol, lo scarto fra Riferimento e
Offset è il 2,5% della raccolta (P1) o l'1% (P2). Le due sotto-aperture condividono il 95% dello spettro e le
immagini sono quasi identiche: qualità mediana della registrazione 0,986 (P1) e 0,998 (P2).
- P1: 97,2-97,3% degli spostamenti esattamente zero. Quelli non nulli valgono ±0,01-0,03 px, cioè il gradino
  minimo dello stimatore a 1/100 px. In 3.179 punti su 4.536 (4/10) e 2.628 su 3.599 (16/9) tutte le 50 coppie
  danno zero.
- P2: 99,8-100% zero.
- La correzione del disturbo comune porta nei punti a zero i gradini dei punti vicini. Il fit in profondità W25
  lavora quindi su arrotondamenti, non su vibrazioni misurate.
- Il ramo senza correzione (Y grezzo) ha colonne di zeri: fuoco indefinito, nessuna camera valutabile.

ResonarSat trova lo stesso in modalità brevetto: «220 of 225 exactly zero».

## Cosa dice e cosa non dice

Dice che questa catena, ricostruita dai documenti di BiondiProtocol con le indicazioni attribuite a Biondi, sui dati
aperti Capella di Cheope non misura quasi nessuno spostamento. La camera del Re non si distingue da punti presi a caso
nemmeno scegliendo la taratura migliore, e le altre camere non escono.

Non dice che sotto Giza non ci sia niente. Non dice nemmeno cosa farebbe il programma privato di Biondi sui dati
COSMO-SkyMed. La registrazione senza finestra comprime gli spostamenti in range del 7-14% (misurato, dichiarato prima
del sigillo), ma non può spiegare un 97% di zeri.

## Passi possibili, non ancora fatti e da dichiarare come aggiunte nostre

1. Stimatore più fine, 1/1000 px, per vedere se sotto il centesimo di pixel c'è una struttura coerente. È fuori
   dalla ricetta di BiondiProtocol, che usa 1/100.
2. Scene Umbra, con λ_eff congelato da qui, come previsto dal protocollo.

## Appendice 1, stimatore a 1/1000 px (APPENDICE_1000.md, sigillo 6023b317…): NEGATIVO, 0 su 7

A 1/1000 px gli zeri scendono al 13%, ma lo spostamento medio per nodo non ha coerenza spaziale fra vicini NON
sovrapposti. In range la correlazione è 0,003-0,023. In azimut è da −0,36 a −0,38, un disegno a scacchiera.
Lo 0,44-0,50 fra vicini in range nasce dalle patch sovrapposte per metà, un difetto della regola di arresto dichiarato
prima di leggere il 4/10. La regola, applicata alla lettera, diceva di proseguire, e si è proseguito.

Taratura: la migliore di 82 scelte dà al Re 22 su 24 (segno −1, λ_eff = 0,178 m, D < 0). Con λ_eff = 0,178 m la
profondità non ambigua è circa 9 m, quindi il Re a 43-49 m è ripiegato più volte.

| Scena | Camera | D | Rango | Trovata |
|---|---|---|---|---|
| 4/10 | Regina | −0,803 (segno giusto) | 23 su 24 | no, serviva 24 su 24 |
| 4/10 | Grande Galleria | −0,114 | 16 su 24 | no |
| 4/10 | Camera sotterranea | −0,203 | 10 su 24 | no |
| 16/9 | Re | +0,638 (segno opposto alla taratura) | 20 su 24 | no |
| 16/9 | Regina | +0,209 (segno opposto) | 6 su 24 | no |
| 16/9 | Grande Galleria | −0,285 | 14 su 24 | no |
| 16/9 | Camera sotterranea | −0,029 | 0 su 24 | no |

La Regina del 4/10 è l'unico caso vicino alla soglia. Con 7 previsioni se ne aspetta circa mezza a 23/24 o più per
puro caso (7 × 2/25 = 0,56). Sulla seconda data la Regina è debole e di segno opposto, e il Re stesso, con la taratura
congelata, esce di segno opposto. Il risultato non si ripete.
