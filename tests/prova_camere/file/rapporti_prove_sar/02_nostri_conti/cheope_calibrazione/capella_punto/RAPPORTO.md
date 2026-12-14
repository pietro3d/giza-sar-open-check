# Il punto sintetico supera il controllo di frequenza

5 settembre 2026. **Risultato positivo, ma limitato al punto artificiale.**
La catena PFA -> sottoaperture -> tracking dell'ampiezza ritrova 5 Hz dopo
aver introdotto un moto radiale equivalente di 1 mm nello spettro di un
singolo punto. Non abbiamo usato pixel reali di Giza, camere o un sottosuolo.

## Prova congelata

I metadata sono quelli Capella del 4 ottobre 2024, durata 32.86861774 s;
lo spettro invece e generato, non scaricato dal satellite. La griglia PFA
ha 119070 righe azimutali e 128 colonne range. Si applicano:

- Tempi ricavati dalla geometria bidimensionale `alpha=atan2(Ka,Kr)` e
  inversione del polinomio alpha(t), non un tempo uniforme attribuito alle
  righe dell'immagine.
- Punto a posizione subpixel fissa, piu secondo caso appaiato con fase
  `-4*pi*f_eff*u(t)/c`, `f_eff=c*hypot(Kr,Ka)/(2*SF(alpha))` e
  `u(t)=0.001*sin(2*pi*5*t+0.41)` m.
- 513 look rettangolari larghi **16.43430887 s**, centri distanziati
  **0.0320982595 s**; 512 coppie adiacenti.
- Tracker scalar storico in float64, patch **96x16 pixel**, circa
  **4.045x3.997 m**, ricerca entro quattro pixel. Riportiamo lo spostamento
  apparente slave-minus-master, opposto all'allineamento del correlatore.
- Ricerca armonica congiunta azimut/range fra **0.2 e 15 Hz**, passo 0.01 Hz,
  con costante e trend lineare. La funzione di ricerca non riceve i 5 Hz.
- Entrambi i segni candidati della convenzione spettrale vendor, senza
  selezionare quello piu favorevole.

Configurazione congelata prima dei risultati: `config.json`, SHA-256
`0eb3aaf2a07a4cf7b6dcc6375a452b05aeb8cda77ead738884bf105e7b6793cf`.
In `INPUT_CONGELATI.json` sono registrati anche metadata e impronte dei sorgenti.

## Risultati

| Caso | Frequenza dominante | Varianza detrended spiegata | Ampiezza shift azimutale | Ampiezza shift range |
|---|---:|---:|---:|---:|
| Moto, segno + | 5.00 Hz | 0.999917 | 73.013 micrometri | 10.081 micrometri |
| Moto, segno - | 5.00 Hz | 0.999916 | 73.013 micrometri | 10.071 micrometri |
| Fermo, segno + | 0.21 Hz | 0.038949 | 0.000770 micrometri | 0.046942 micrometri |
| Fermo, segno - | 0.21 Hz | 0.038949 | 0.000770 micrometri | 0.046942 micrometri |

La potenza armonica selezionata del caso mobile supera quella del fermo
di circa **2.48 milioni di volte**, dopo la stessa rimozione del trend.
Non e un rapporto segnale/rumore sperimentale: il fondo qui e un solo
punto deterministico, senza clutter o rumore. Il fermo non e esattamente
nullo: i look cambiano forma della PSF e introducono un piccolo bias di
tracking. Lo shift range RMS grezzo del fermo e circa 1.32 micrometri.

Entrambi i casi mobili superano le condizioni prefissate per la sola
frequenza: errore entro un bin del record, frazione spiegata almeno 0.8,
potenza almeno dieci volte il controllo fermo e nessuna saturazione.
Il passo naturale del record delle coppie e circa 0.06097 Hz; leggere
5.000000000000004 nel JSON non implica precisione fisica a quelle cifre.

Le immagini ottenute con somme mobili delle bandine sono state confrontate
con ricostruzioni dirette degli stessi look: errore complesso relativo
inferiore a **1.81e-10**. Tempo totale 94.4 s, picco RAM 0.84 GiB, due thread.

### Controllo della precisione numerica del processore reale

Il primo test mantiene bandine e look in complex128. Appena stabiliti i
confini di precisione del runner reale, ho ripetuto gli stessi quattro casi
con bandine in cache complex64, accumulatore complex128 e look finali
complex64, senza cambiare moto, finestre, patch o ricerca. I risultati sono
conservati separatamente in `precision_matched/`.

Anche cosi **entrambi i casi mobili ritrovano 5.00 Hz** e superano le stesse
condizioni prefissate. Le ampiezze azimutali restano 73.013 micrometri; la
massima differenza degli shift rispetto al calcolo complex128 e **6.18 nm**
negli assi dell'immagine. Questo numero misura l'effetto dell'arrotondamento
nel sintetico, non una sensibilita del satellite ai nanometri. Il confronto
somme mobili/diretto resta entro **4.40e-8** relativo. Il controllo aggiuntivo
richiede 94.2 s. La figura principale mostra il primo calcolo complex128.

## Cosa dimostra e cosa no

E' un passo ulteriore rispetto a moltiplicare coefficienti di un modello
algebrico: il moto modifica lo spettro del punto, si generano vere immagini
complesse del modello e il tracker usa il loro modulo, senza ricevere il
moto noto. Quindi **una periodicita puo sopravvivere anche a queste lunghe
finestre sovrapposte**. Non basta l'argomento "la finestra dura molti cicli,
quindi il tracker non puo mai ritrovare quella frequenza".

Pero l'uscita non e il millimetro introdotto. E' lo spostamento apparente
della figura radar fra immagini, dipendente da finestra e PSF. Non abbiamo
calibrato il passaggio inverso dagli shift al moto radiale, ne dimostrato
che la stessa risposta sia misurabile su roccia senza un riflettore isolato.
Le 513 finestre si sovrappongono quasi interamente: non sono 513 osservazioni
indipendenti e il fit non fornisce una significativita statistica automatica.

Il supporto spettrale adottato e un rettangolo condizionale della banda
range elaborata (`|qr|<=B/c`), non il supporto RF polare/temporale
originale. La frequenza equivalente calcolata varia da 9.352 a 9.961 GHz:
e un parametro del modello PFA, non una nuova misura della banda emessa.
Apodizzazione vendor, correzioni di focalizzazione/topografia e CPHD
Capella originali non sono riprodotti. La convenzione di fase resta
esplicita, non certificata come quella privata del fornitore.

**Nessuna profondita e presente nella catena.** Questo risultato non trova
Re, Regina, Sotterranea o gli otto pozzi e non valida il metodo completo
di Biondi e Malanga. Indica che questo specifico controllo positivo del
primo stadio non fallisce nelle condizioni ideali provate.

## File e riproduzione

`RISULTATI.json` contiene tutti e quattro i casi e la valutazione prefissata;
i quattro NPZ conservano 513 immagini, shift, qualita e intera ricerca
spettrale. `CONTROLLO_PUNTO.png` mostra ingresso, uscita e controllo fermo;
`VERIFICA.json` controlla impronte, dimensioni e finitezza degli archivi.

```sh
~/sar/venv/bin/python 03_codice/cheope_calibrazione/capella_punto/run.py
~/sar/venv/bin/python -m unittest discover -s 03_codice/cheope_calibrazione/capella_punto -p 'test_*.py' -v
~/sar/venv/bin/python 03_codice/cheope_calibrazione/capella_punto/diagnostics/render.py
```

Quattro test unitari superati: null identico, segno dello shift, ricerca di
una frequenza non fissata nel fit e unita dello spostamento prescritto.
Il controllo numerico matched si riproduce con
`03_codice/cheope_calibrazione/capella_punto/diagnostics/precision.py`.
