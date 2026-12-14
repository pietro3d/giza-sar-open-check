# Identita delle scene: fonti degli autori

Verifica documentale del 5 settembre 2026. Questo ramo non ha confrontato i
pannelli con le nostre acquisizioni e non ha tentato una ricostruzione SAR.

## Evidenze utilizzabili

| Fonte e posizione | Cosa identifica effettivamente | Data/ID di acquisizione visibile | Utilita per il confronto |
| --- | --- | --- | --- |
| [Abstract Khafre, PDF](https://codigooculto.com/wp-content/uploads/2025/03/project-khafre-2025.pdf), pagina 2 di 7 | Attribuisce i dati pubblici a Capella Space e Umbra; rimanda ai loro siti, non a prodotti | Nessun ID, orario, file SLC o tabella delle acquisizioni trovato nel testo completo | Attribuzione generale dei fornitori, non identita di una scena |
| Stesso PDF, pagine 1-2 | Locandina del 15 marzo 2025; intestazione dell'abstract del 16 marzo 2025 | Sono date della conferenza, non misure radar | Nessun vincolo sulla data del satellite |
| Stesso PDF, pagine 3-7 | Tomografie e ricostruzioni interpretative | Nessun ID radar visibile nell'ispezione delle sette pagine | Non costituiscono un pannello di superficie non elaborato per identificare una SLC |
| [Slide italiana 065, immagine originale](https://opusmagnum.org/wp-content/uploads/2025/07/Screen-Shot-2025-04-19-at-7.35.12-PM.png) | Pannello SAR grigio in alto a sinistra, quattro linee gialle; accanto quattro sezioni | Nessun credito individuale, data radar o ID visibile | Candidato di superficie; conservato come `opus_gallery_065_original_size.png`, 1374 x 770 pixel |
| [Slide italiana 072, immagine originale](https://opusmagnum.org/wp-content/uploads/2025/07/Screen-Shot-2025-04-19-at-7.36.34-PM.png) | Pannello SAR grigio a sinistra, una linea gialla; accanto una sezione | Nessun credito individuale, data radar o ID visibile | Secondo candidato; `opus_gallery_072_original_size.png`, 1372 x 770 pixel |
| Galleria italiana, immagini 148 e 149 | Screenshot promozionali rispettivamente di Umbra e Capella | Nessuna specifica acquisizione | Corroborano i nomi dei fornitori menzionati, non assegnano i pannelli precedenti a uno dei due |
| [Sito di Biondi, immagine SLC](https://www.harmonicsar.com/HarmonicSAR/Pyramid/SLC_20210702_VV_2.png) | Titolo visibile SLC SAR image (magnitude); Cheope, pannello grigio e sezione affiancati; file denominato `SLC_20210702_VV_2.png` | Solo il nome contiene `20210702` e `VV`; nessun ID di prodotto visibile | Indizio nominale di data/polarizzazione, NON una data certificata dai metadati radar. File locale `harmonicsar_SLC_20210702_VV_2.png`, 2462 x 1082 pixel |

La numerazione 065/072/148/149 e' l'indice **zero-based dei tag img nella
pagina HTML conservata**, non il numero di slide dichiarato dagli autori e
non il timestamp del video. Le traduzioni 035 e 040 riproducono i due
pannelli: per il matching preferire gli originali italiani.

## Provenienza E Limiti

La [galleria OpusMagnum](https://opusmagnum.org/khafre-project-gallery/)
distingue una selezione tradotta da un insieme italiano e collega la
[registrazione originale](https://www.youtube.com/watch?v=bM8vzUUZdVM&t=1006s).
E' una riproduzione ospitata da un collaboratore/divulgatore, non un archivio
satellitare: non e' stata verificata qui ogni slide contro i fotogrammi video.
Il video non era leggibile tramite il browser web utilizzato. Aprile 2025 nei
nomi degli screenshot e luglio 2025 nel percorso web non sono date SAR.

Il PDF e' la copia inglese attribuita al progetto, scaricata da CodigoOculto,
non una copia autenticata sul dominio degli autori. I metadati riportano
Google Docs Renderer, senza autore o date PDF. E' stato letto tutto il testo
e ispezionato il rendering di tutte le sette pagine. Non e' stata trovata
una copia equivalente verificata sul sito degli autori.

[HarmonicSAR](https://www.harmonicsar.com/) si presenta come sito di Filippo
Biondi. Nella [pagina Cheope](https://www.harmonicsar.com/The_Great_Pyramid.html)
sono state scaricate le dieci immagini della sottocartella Pyramid. Il PNG
SLC nominato sopra non incorpora metadati radar recuperabili con Pillow:
contiene soltanto informazioni di rendering sRGB/gamma/DPI. La pagina non
attribuisce quel PNG a Capella o Umbra. Non va confuso automaticamente con
le immagini Khafre 2025 o con le nostre scene.

Sono state vagliate mediante provini le 27 immagini della selezione tradotta
e un campione di 43 immagini originali italiane, approfondendo i pannelli
pertinenti a dimensione nativa. Non e' un censimento di tutte le conferenze
e non dimostra che nessun identificatore sia mai stato pubblicato altrove.

## Conclusione Operativa

Abbiamo due pannelli post-2022 utilizzabili per cercare una corrispondenza
di superficie, ma non una corrispondenza gia dimostrata. Stesso fornitore,
stessa piramide o sagoma simile non implicano stessa acquisizione. Un
matching deve distinguere geometria persistente e dettagli propri della
misura, tenendo conto di ritaglio, rotazione, ridimensionamento e annotazioni.
Neppure una corrispondenza dell'ampiezza recupererebbe la fase complessa
scartata da un PNG, o i parametri di elaborazione assenti.

SHA256, URL, dimensioni e provenienza degli artefatti sono in
`MANIFEST_FONTI.json`; i registri di download conservano ogni URL originale.
I provini sono strumenti di ispezione, non immagini scientifiche originali.
