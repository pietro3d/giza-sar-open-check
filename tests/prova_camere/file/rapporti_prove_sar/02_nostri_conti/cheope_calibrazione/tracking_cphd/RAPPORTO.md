# Pixel tracking su sottoaperture CPHD: controllo circoscritto

## Che cosa e stato eseguito

Dati reali Umbra 7 febbraio 2023, 6920 impulsi validi dopo le esclusioni PVP.
Un solo scatterer artificiale, fisso oppure con oscillazione LOS di 1 mm e 5 Hz, viene sommato
al medesimo fondo reale prima del filtro. Nessuna moltiplicazione del fondo intero per una fase.
La linearita della focalizzazione consente di sommare le immagini complesse dei tre contributi
calcolati separatamente; il modulo e il tracking vengono applicati solo dopo la somma.

55 aperture rettangolari da 3460 impulsi,
durata media 0.630897 s, passo 64 impulsi;
54 coppie adiacenti, sovrapposizione 98.150%.
I tempi sono quelli PVP al riferimento SRP, non una linspace ricavata dalla SLC.
Sono immagini focalizzate su un piano SICD, non una superficie fisica della piramide rilevata.
Il punto era stato scelto come massimo radar in una ROI esterna gia fissata nel test precedente:
non e la posizione di una camera e non certifica quale oggetto reale produca quel ritorno.

Parametri congelati in config.json, senza sweep correttivi dopo il risultato. Le uniche due
intensita artificiali sono SBR 20 e 40 dB secondo la definizione del precedente test CPHD:
potenza del singolo punto rispetto alla media della storia reale selezionata in range,
prima della media temporale. Non e SNR termico, RCS calibrata o vibrazione misurata a Giza.
La frequenza cercata varia da 0.5 a 20 Hz a passi di 0.02 Hz; il fit non riceve 5 Hz.
Quel passo non e un intervallo d'incertezza. Il massimo di una ricerca esiste anche nei controlli
fermi e non costituisce, da solo, un test di significativita.

## Risultati numerici

In questa prova il tono artificiale viene recuperato anche dal solo tracking del modulo:
5.02 Hz a SBR 20 dB e 5.00 Hz a SBR 40 dB, contro i 5 Hz iniettati. E un controllo
positivo del primo stadio radar nella specifica scena, intensita e configurazione provate.
Non e ancora una misura accurata dell'ampiezza fisica: rispetto alla previsione fase-slope,
il guadagno dello shift resta circa 0.73 nel caso isolato. Non abbiamo compensato questo
scarto per riportare artificialmente il risultato a 1 mm.

| Caso | Frequenza del miglior fit (Hz) | RMS shift azimutale (mm di immagine) | Frazione spiegata | Coppie a bordo ricerca |
|---|---:|---:|---:|---:|
| real_only | 0.50 | 5.17690 | 0.5254 | 0 |
| synthetic_fixed_only | 15.42 | 0.22411 | 0.7935 | 0 |
| synthetic_moving_only | 5.00 | 12.55701 | 0.9995 | 0 |
| sbr_20_fixed | 0.50 | 0.66567 | 0.7606 | 0 |
| sbr_20_moving | 5.02 | 13.23820 | 0.9973 | 0 |
| sbr_40_fixed | 15.46 | 0.22660 | 0.7621 | 0 |
| sbr_40_moving | 5.00 | 12.62220 | 0.9995 | 0 |

Il confronto appaiato mobile meno fermo usa lo stesso identico fondo. E un controllo
accessibile qui perche conosciamo l'iniezione, non un fondo senza vibrazioni disponibile
per la piramide reale.

- synthetic: frequenza libera 5.00 Hz; correlazione con la differenza di fase-slope 0.999780; guadagno relativo 0.7250; RMSE relativo 0.2754.
- sbr_20: frequenza libera 5.02 Hz; correlazione con la differenza di fase-slope 0.999619; guadagno relativo 0.7591; RMSE relativo 0.2418.
- sbr_40: frequenza libera 5.00 Hz; correlazione con la differenza di fase-slope 0.999787; guadagno relativo 0.7286; RMSE relativo 0.2718.

## Interpretazione e limiti

La metrica e una traslazione apparente in azimut della risposta radar. Non sono millimetri
di spostamento della roccia: velocita LOS e variazioni di fase durante l'apertura cambiano
posizione e forma della PSF. Ogni apertura contiene circa
3.154 cicli dell'oscillazione iniettata.
La semplice velocita media dell'apertura non equivale al miglior gradiente lineare della fase;
il file NPZ conserva entrambe le previsioni e le loro differenze fra coppie, senza convertirle
in profondita. Anche la previsione fase-slope e un'approssimazione a piccola fase per una
PSF che puo deformarsi, non una promessa di traslazione rigida esatta.

Il correlatore e stato adattato localmente in float64 dal precedente ramo storico, mantenendo
sottrazione della media, finestra di Hann, correlazione FFT e interpolazione parabolica.
Il codice storico non e stato cambiato. Nel test separato su una gaussiana traslata,
2 pixel vengono stimati come 1.928597: il bias della finestra e dell'interpolazione non
sparisce usando float64. Il controllo richiede un errore inferiore al 5%, non precisione
esatta, e non applica correzioni empiriche ai risultati radar. Questo bias su una gaussiana
non spiega da solo lo scarto del 27% rispetto alla previsione fase-slope della PSF radar.
La grande correlazione fra look adiacenti e favorita
dalla sovrapposizione: 54 coppie non sono altrettante osservazioni indipendenti.

Riferimento metodologico: versione PUBBLICATA, sezioni 3.1-3.2 e 4,
https://www.mdpi.com/2072-4292/14/20/5231 . La pubblicazione descrive sotto-bande dello
spettro SLC e pixel tracking. Qui vengono focalizzate aperture CPHD a meta durata, con
geometria e tempi espliciti: l'ampiezza spaziale azimutale delle finestre e stata verificata
numericamente, ma questa resta una variante pubblicamente specificata, non il software
privato degli autori e non una replica bit-per-bit del loro filtro SLC.

Questo esperimento verifica soltanto la risposta del nostro primo stadio a uno scatterer
in moto noto. Non cerca camere, non contiene onde acustiche riflesse dal sottosuolo,
non valida gli otto pozzi da 648 m e non dimostra che tali pozzi siano assenti.
L'eventuale recupero del moto iniettato non fornisce ancora l'operatore fisico necessario
per localizzare una cavita interna dalla sola vibrazione superficiale.

## Riproduzione e provenienza

Eseguire `python tests.py`, poi `python run_tracking.py` nel presente ramo con
`~/sar/venv/bin/python`. Il runner limita BLAS/OpenMP a due thread,
salva checkpoint compressi mediante sostituzione atomica e rifiuta checkpoint che non
corrispondano all'impronta di dati, configurazione e codice di focalizzazione.
`metriche.json` riporta tutti i parametri, le previsioni e gli hash degli input/codici;
`MANIFEST.json` riporta gli hash dei risultati. `sottoaperture.npz` conserva le immagini
complesse di base e `tracking.npz` le serie e gli spettri. Le figure di ampiezza sono
normalizzate separatamente per caso solo per mostrarne la PSF, come dichiarato nella barra:
il loro colore non va usato per confrontare la potenza di casi diversi.
