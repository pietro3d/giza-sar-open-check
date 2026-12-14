# Campbell, una prova di localizzazione in X50

Fissato il 2026-12-12T08:47:14Z prima di calcolare un banco sul complesso. Sono noti i risultati in ampiezza della cartella 48. La scena è la stessa. I valori che seguono sono nostre scelte per una prova nuova. Il protocollo non ricostruisce la taratura incerta di Manu su X33.

## Cosa è disponibile

Il prodotto 4806740 del 02/06/2025 è una SLC di 29.730 righe di range per 76.182 colonne di azimut. La bocca nominale a 29,975561° N, 31,136417° E, HAE 50,68 m cade dentro il poligono STAC, a **2.154,86 m** dal lato più vicino sulla griglia UTM 36N. Il modello RPC dà riga 12.834,03 e colonna 40.030,82 a base 0, verificate con rasterio. Le distanze dai centri di prima e ultima riga sono 12.834,03 e 16.894,97 pixel. In colonna sono 40.030,82 e 36.150,18. Fino alla prima riga sono 1.252,86 m lungo la distanza obliqua. Vedi `geometria.json:2–38`, `26/ice_slc.json:12–39,47–80,847–946` e `48/prog/parametri.py:2–6`.

Il bordo che blocca la prova è quello dei dati locali. Le 2 cache leggibili contengono le sole righe di tasselli r25–r27, con tutte le colonne azimutali. Dal centro nominale alla prima riga 12.800 mancano margini sufficienti per la correlazione. I 34,03 pixel disponibili valgono 3,32 m obliqui o circa 5,73 m in piano. Il ritaglio centrale 128 × 128 richiederebbe 12.770–12.897, quindi mancano 30 righe. Vedi `geometria.json:35–47,77–125`, `42/replica/registrazione.py:91–112`, `42/replica/scene.py:45,73–83` e `42/traccia.py:94–115`. Un metro in più nella quota assunta riduce l'indice di circa 8,34 righe.

## Dove porre il centro

Nella cartella 48 il prodotto ICEYE è GRD, cioè un'immagine d'ampiezza senza le fasi necessarie per sintetizzare il banco. Le coordinate della foto risultano traslate nella GRD di −1,30 m Est, +11,65 m Nord sulla griglia UTM, da riferimenti esterni alla bocca. Fonti in `48/prog/scene.py:62–65`, `48/prog/parametri.py:13–19`, `48/esiti/legame_scarti.json:1`.

Ho verificato il passaggio da GRD a SLC su 3 porzioni di 28 × 28 m, con centri 75 m a ovest e −55, 0, +55 m a nord del centro nominale UTM. Griglia 0,125 m, intensità interpolata linearmente, filtro gaussiano σ 0,50 m, logaritmo, correlazione normalizzata su traslazioni fino a ±16 m per asse. Anche la finestra di ricerca è esterna ai 40 m. I 3 massimi sono 0,994, 0,991, 0,979 e lo scarto mediano SLC meno GRD è −0,125, −0,375 m. Le 2 immagini provengono dalla stessa ripresa, quindi è un controllo del passaggio fra prodotti. Rimane l'incertezza del legame foto–GRD.

Scelgo per la prova il centro a riga **12.855** e colonna **39.866**, da somma degli scarti (−1,425, +11,275 m). Restano **9 righe mancanti** nel solo ritaglio del centro. La posizione ricavata adattando la bocca alla GRD con gli ulteriori +3,25, −0,50 m di `48/esiti/pozzo.log:6` è riga 12.836 e colonna 39.864. La uso solo per segnalare la sensibilità. Vedi `ponte.json:2–79`. Nessun trasferimento automatico a Osiride.

La linea Geo 5–Geo 6 ricordata con riserva da Manu per X33 ha lunghezza orizzontale 302,22 m, passa a 5,97 m dal centro ottico verso nord e a 1,83 m dal bordo del rettangolo 9,30 × 8,00 m ruotato di 5°. La quota interpolata al punto più vicino è 52,35 m. L'incertezza del legame è confrontabile con la distanza dal bordo. Sono geometrie nominali. Non si può affermare che abbia mancato la bocca nella sua scena. Egli ricorda K 50, W 25 e poi 26, P 3, Track 10, λ circa 0,24 m, modi 1–6 e b/a minimo 0,1. Fonte in `42/seyfzadeh_sui_filtri.txt:30–46`, calcolo in `geometria.json:57–76,187–188`. Evitare lo scambio con gli estremi di Osiride.

## Configurazione e obiettivo

1. **Primaria di posizione**. Linea O→E all'azimut geografico 100,2095° del ribaltamento di X50. 61 posizioni a 1 m da P0 a P60 a quota del bordo, centro P30 fissato come sopra. Fianchi F1 a ±5 m con 10 posizioni uniformi per lato. Le 6 parallele hanno spostamenti normali di −120, −80, −40, +40, +80, +120 m, segno positivo verso 10,2095°. La quota è comune per isolare il confronto radar. Non è un rilievo del terreno delle parallele. I centri in `centri_allineati.npz` sono in ordine range, azimut. Per il tracking li traspongo.
2. DFT completa delle 76.182 colonne per ognuna delle righe necessarie. Maschera rettangolare 850 campioni a 1 Hz, da −424,5 a +424,5 Hz attorno a ciascun centro, gap 2 Hz, leap 1 Hz, 1.701 coppie con punti medi da −850 a +850 Hz. W 1.300, b/a >0,30, P 10. Registrazione e fit come nella primaria A di `../PROTOCOLLO_INTERNO.md`, mediana geometrica in pixel per lato poi media dei 2 lati, conversione in metri, fuoco lineare λ 0,0807 m, 98 quote 1,25–49,75 m, R² aggiustato massimo positivo e sostegno spaziale alla stessa quota. Nessuna messa a punto sul pozzo.
3. Sommo con gli zeri il punteggio sulle 98 quote nelle 11 posizioni P25–35 comprendenti la larghezza della bocca, e separatamente nelle 2 finestre P3–13 e P47–57. La prima somma deve essere positiva e almeno doppia di ciascuna delle altre. Il massimo di tutta la sezione deve cadere a P25–35. In caso di parità scelgo prima l'indice di posizione e poi la quota inferiori. Se fallisce un requisito la regola non scatta.
4. **Lettura secondaria**. Registro se il massimo cade a 13,25–19,25 m, 13 campioni centrati sul valore di griglia più vicino ai 16,3 m storici. Nelle 11 posizioni centrali confronto anche la somma di questa banda con il massimo fra le altre bande di pari larghezza senza sovrapposizione con la prima. Riporto gli esiti anche quando il criterio di posizione fallisce. Non possono cambiare il verdetto primario.
5. Prima le 6 parallele, 1 rumore a spettro di ampiezza FFT2 della striscia conservato con fasi casuali e seme 4, 10 permutazioni con semi da 1901 a 1910 del banco centrale, comuni alle posizioni dopo F1. I vettori centrali servono per le permutazioni, ma la loro mappa ordinata viene calcolata solo dopo avere scritto l'ora UTC e i conteggi separati dei controlli, con impronte di codice, parametri, coordinate e vettori. Si segnala separazione nella scena se la regola primaria scatta al centro e in nessuno dei 17 casi. Nessun controllo è assunto privo di vuoti. Le permutazioni non sono scene indipendenti.

La vista è da 100,29°, incidenza 35,47°. La corda centrale lungo la vista è 9,34 m. Con pareti verticali e apertura sgombra l'illuminazione diretta della parete O si ferma a 9,34/tan(35,47°) ≈ 13,11 m. Il fondo storico a 16,3 m sarebbe in ombra. Lo stato di sabbia, trincea e pareti alla data della ripresa è incerto. Vedi `48/esiti/geometria_ribaltamento.json:68–77`, `48/prog/modello.py:91–100` e `48/ESITO.md:30–38,41–47,58–62,70–71`. Un esito positivo localizzerebbe un complesso con superfici esposte. Per misurare la profondità occorrerebbe una verità a terra attuale e indipendente. Il valore di λ è inoltre collegato a Campbell nella taratura di Manu.

## Esecuzione locale

La fascia complessiva corretta è **12.613–13.097** inclusive (`ponte.json:80–117`). Manca la riga r24 di tasselli del prodotto SLC 4806740. Richiede 149 tasselli 512 × 512 × 4 byte, 149 MiB di dati grezzi comprensivi del margine finale, 38 file da `ice_r24_c0-4.npy` a `ice_r24_c148-149.npy`. Sono accettati nel solo percorso aggiuntivo `campbell/tile/` in formato uint16 a 2 canali come nella cache. Nessun recupero di rete o riempimento con zeri. Comandi Bash dalla cartella del lavoro

```bash
source "$PWD/ambiente.sh"
esegui_python_sar "$PWD/campbell/verifica.py"
esegui_python_sar "$PWD/campbell/ponte.py"
esegui_python_sar "$PWD/campbell/prova_campbell.py" --collaudo
esegui_python_sar "$PWD/campbell/prova_campbell.py"
```

