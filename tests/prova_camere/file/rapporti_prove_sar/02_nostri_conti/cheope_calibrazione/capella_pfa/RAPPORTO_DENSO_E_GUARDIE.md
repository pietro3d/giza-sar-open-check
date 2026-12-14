# Front-end Capella PFA: aperture dense e sensibilita al ritaglio

Chiusura del ramo: 2026-09-05. Tutti i percorsi relativi seguenti partono da questa cartella.

## Risultato e perimetro

Sono stati prodotti e verificati quattro dataset di immagini complesse di sottoapertura: due acquisizioni Capella (1004 e 0916), ciascuna con entrambe le convenzioni di segno spettrale non identificate univocamente. Non sono quattro acquisizioni indipendenti. Il front-end e numericamente operativo; questo non dimostra che gli spostamenti apparenti siano vibrazioni fisiche, ne che permettano di localizzare camere.

Il front-end non usa posizioni di camere, frequenze acustiche o profondita per costruire le immagini. La scelta delle ROI e stata congelata dal coordinatore prima di leggere le intensita interne. Il coordinatore ha poi eseguito separatamente il confronto con le camere note e comunica che nessuna variante supera lo screening. Questo ramo si chiude qui: nessuna ricerca dei presunti otto pozzi di 648 m.

## Costruzione e prodotti

Il tempo di ciascuna cella spettrale dipende da entrambe le coordinate: `K_rg = k0 + sign*q_col`, `K_az = sign*q_row`, `alpha = atan2(K_az, K_rg)`, `t = inversa(alpha_poly)(alpha)`. Il fattore spaziale va valutato come `SF(alpha)`, non `SF(t)`. Assi, carrier, fonti ufficiali e ambiguita residue sono documentati in [CAPELLA_PFA_TEMPI.md](../CAPELLA_PFA_TEMPI.md) e nel README del codice. Non si usa una conversione temporale lineare della sola FFT azimutale.

Per ogni segno si suddivide il supporto temporale in 1024 bande disgiunte. Una trasformata azimutale inversa parziale mediante CZT, seguita dalla IFFT range, restituisce il contributo di ogni banda alla ROI nativa. Somme mobili di 512 bande producono 513 look rettangolari, con centro da `T/4` a `3*T/4` e semilarghezza `T/4`. I risultati sono salvati in complex64, con accumulatore complex128 e checkpoint atomici. I test confrontano esplicitamente questa costruzione con IFFT complete indipendenti.

| Acquisizione | Durata T, s | Strip letta, colonne native | ROI restituita, righe / colonne |
| --- | ---: | --- | --- |
| 1004 | 32.868617740 | 6976:8000, tutte le 118909 righe | 61888:63936 / 7232:7744 |
| 0916 | 31.847119489 | 5072:6096, tutte le 107118 righe | 64640:66688 / 5328:5840 |

Gli estremi finali degli intervalli sono esclusi. Apodizzazione: Tukey range 0.5 e azimut 0.02; le ROI sono nel tratto piatto della finestra range. Massimo due thread; controllo preliminare della memoria con riserva di 15 GiB. Nessuna ricostruzione del CPHD originale e nessuna FFT dell'intera scena in due dimensioni.

Le cartelle `1004_cheope_dense/sign_plus`, `1004_cheope_dense/sign_minus`, `0916_cheope_dense/sign_plus`, `0916_cheope_dense/sign_minus` contengono ciascuna:

- `looks.npy`: array complesso `[513, 2048, 512]` in coordinate native, circa 4.01 GiB.
- `coordinates.npz`: indici nativi, centri nominali, segno, media e deviazione standard dei tempi pesate uniformemente e per energia spettrale, guadagno coerente.
- `manifest.json`: `completed: true`, firma degli input, SHA-256 dei metadati, configurazione, hash del codice e degli output, conteggi finali di look e bande.
- `checkpoint_dense.json`: stato di completamento per ripresa controllata. Un array preallocato senza manifest finale non e un risultato utilizzabile.

I tempi non sono campioni istantanei: ciascun look integra circa 16 s e due look adiacenti condividono 511 bande su 512. Una spaziatura dei centri di circa 0.03 s non equivale a una misura indipendente del movimento a quella cadenza. La media temporale pesata per energia e riferita all'intera strip, non al singolo bersaglio ne ai pesi originali degli impulsi.

## Verifiche numeriche

Tutti i 12 test del ramo passano: `test_frontend.py` (6), `diagnostics/test_checkpoint.py` (2), `diagnostics/test_dense.py` (3), `diagnostics/test_dense_checkpoint.py` (1). Coprono inversione dei tempi, convenzioni geometriche, punto sintetico, partizione delle bande, CZT contro IFFT con dimensioni pari/dispari e ROI fuori origine, stabilita degli indici globali, riuso dei checkpoint e ripresa bit-identica dopo interruzione simulata. Ambiente: Python 3.12.3, NumPy 2.5.2, SciPy 1.18.1, Rasterio 1.5.1, SARPY 2.0.1.

Una verifica reale separata ricostruisce con IFFT completa i look 0, 256 e 512, per entrambi i segni, sulla stessa strip e sugli stessi pixel. Il massimo errore relativo L2 complesso rispetto al dataset denso e `2.91e-7` sulla 1004 e `2.20e-7` sulla 0916. Non vengono adattati guadagno o registrazione. I dettagli sono in `1004_cheope_dense/VERIFICA_IFFT_DIRETTA.json` e `0916_cheope_dense/VERIFICA_IFFT_DIRETTA.json`.

Questo verifica l'equivalenza numerica delle due implementazioni alla precisione degli output; non verifica l'interpretazione fisica delle immagini.

## Controllo delle guardie range

Si e raddoppiata la strip da 1024 a 2048 colonne, senza cambiare ROI, finestre, parametri o dati: inizio colonna 6464 sulla 1004 e 4560 sulla 0916. I pixel sorgente nella ROI sono identici. Sono stati estratti soltanto i look congelati `[0, 1, 255, 256, 511, 512]`, con IFFT completa e maschere angolari calcolate in float64. Il tracking confronta le tre coppie `[0,1]`, `[255,256]`, `[511,512]` sui medesimi 2501 punti, con semipatch 48 righe / 8 colonne e lag massimo 4 pixel. Nessun fit di guadagno, registrazione o scarto per qualita.

| Acquisizione / segno | Massima differenza L2 complessa delle immagini | RMS differenza tracking / RMS base, azimut | Stesso rapporto, range |
| --- | ---: | ---: | ---: |
| 1004 + | 0.48747% | 7.69016% | 9.34889% |
| 1004 - | 0.56478% | 9.60393% | 11.61941% |
| 0916 + | 0.34393% | 5.68448% | 6.52884% |
| 0916 - | 0.31568% | 5.23309% | 5.67381% |

I rapporti sono `RMS(shift_2048 - shift_1024) / RMS(shift_1024)`, calcolati su tre coppie e 2501 punti per componente. Le unita degli spostamenti sono metri apparenti dell'immagine PFA, azimut e slant range: non spostamenti misurati della roccia. Sulla 1004 l'errore RMS assoluto e 0.02360 / 0.05369 mm per il segno positivo e 0.03017 / 0.06952 mm per quello negativo. Il baseline ricalcolato sulle tre coppie della 1004 coincide bit per bit con il tracking del coordinatore.

Le immagini risultano quasi identiche, ma il tracking dei piccoli spostamenti cambia del 7.69-11.62% sulla 1004 e del 5.23-6.53% sulla 0916. Non e quindi corretto considerare trascurabile l'effetto del ritaglio sulla misura cercata. Sono stati controllati solo tre accoppiamenti e un raddoppio della strip: non e una convergenza certificata alla strip infinita o all'intera scena, ne un limite d'errore dimostrato per tutte le 512 coppie. Il precedente controllo statico con finestre Hann di 2 s, descritto in [RISULTATI_FRONTEND.md](RISULTATI_FRONTEND.md), non si trasferisce automaticamente a queste finestre rettangolari lunghe.

I risultati completi sono nelle quattro cartelle `1004_guard2048/sign_*` e `0916_guard2048/sign_*`: `manifest_guard.json`, `guard_looks.npz` e `tracking_guard.npz`. I manifest finali includono gli hash degli output, della strip effettivamente letta, del manifest baseline e del codice di confronto. Il TIFF integrale non e stato sottoposto a hash: questo limite e esplicito nei manifest (`full_raster_sha256: null`).

## SHA-256 dei controlli finali

Gli hash dei manifest collegano anche i rispettivi output e input registrati; non sono hash di una semplice agenda o di soli sorgenti.

```text
620475cc4234173eac5f300ae0d31ec1d8c5c7af836e3d930a2e9021bc02d2e3  1004_cheope_dense/sign_plus/manifest.json
98f6aa14546f79ff13a25ee0d5a12408229050718ca61c3789ea044eb40e4a8f  1004_cheope_dense/sign_minus/manifest.json
38d36ed0a222481837f4941f22663c8893622fa078c7999d98f777398ae7903d  0916_cheope_dense/sign_plus/manifest.json
31953a1569d11684f6bbcd37ab96963f73812f764de477893a0c161a2b80b81a  0916_cheope_dense/sign_minus/manifest.json
72c2d7002d506e63ff12deb1a486a9483dbd202cc13001f9c22aeeff4091f31d  1004_guard2048/sign_plus/manifest_guard.json
494f1b75fbfbd905c3ca4417f4520a6dda79b1bb8b3b068972a7955a49225609  1004_guard2048/sign_minus/manifest_guard.json
21ca2548b3ede838c7c1bdee25a0584b2587f0f39e9901a1cb82f6d194767702  0916_guard2048/sign_plus/manifest_guard.json
dbecb20854067fbf286266f07717e0767abf56321fd7890b051ae3241aad583a  0916_guard2048/sign_minus/manifest_guard.json
e8d0d74b17e29e5bd85087d6d9b3f6a4a47acbeb2b36d05cf3d1b71dfdec0682  1004_cheope_dense/VERIFICA_IFFT_DIRETTA.json
97c7e80d345cbb51afe9d6fc404aa5505e6e12e0638da68c5dd3a03587cd990f  0916_cheope_dense/VERIFICA_IFFT_DIRETTA.json
```

## Limite conclusivo

Abbiamo un front-end pubblico, riproducibile e controllato per ottenere sottoaperture dalle SLC disponibili. Non abbiamo una replica certificata della catena proprietaria di Biondi e Malanga, un recupero del phase history originale, una misura validata di microvibrazione del sottosuolo o un modello fisico validato che trasformi queste immagini in camere. La sensibilita residua al crop e l'ampia sovrapposizione temporale vanno mantenute nelle conclusioni del confronto con le camere, non nascoste dalla somiglianza visiva delle immagini.
