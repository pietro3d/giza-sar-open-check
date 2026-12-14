# Controllo interno su X50
Fissato il 2026-12-12T08:37:37Z prima dei nuovi tracking, delle mappe e dei conteggi.

Conosco i risultati pubblicati e le uscite storiche 42–49, comprese le masse a 849 bin. Le nuove misure sono prospettiche entro questa scena, non cieche rispetto alle vecchie figure. Non ho aperto una mappa a 850 Hz. L'ultimo commento non dà un numero di figura. Fisso un solo esito primario e distinguo esplicitamente le estensioni.

* Primaria A come figura 4/12. B = 2 Hz, leap 1 Hz, rettangolare 850 Hz (estendo la conferma dello sweep), 1.701 coppie centrate, da −850 a +850 Hz per il punto medio, R e O simmetrici a ±B/2. K = 1.700 intervalli. W = 1.300, b/a >0,30, P = 10. Estensione B allo scarto 88,57 esatto con la stessa regola e P = 10. Anche P = 5 in entrambi i casi per confrontare il pannello forte. Nessuna promozione di una variante a primaria.
* Ricalcolo lo spettro complesso sull'intero azimut delle righe di range necessarie. 850 campioni a distanza 1 Hz centrati a metà bin rispetto al centro di ogni maschera (da −424,5 a +424,5), anche per centri frazionari. Centro comune 0 Hz assunto. Stesse posizioni e fianchi F1 del 47. Uso P92–148 come minimo, con i 9 vicini di margine necessari al filtro P per leggere da P101. 128×128 a 0,01 pixel poi 24×32 a 0,0001, fit vettoriale 42 lineare a 1 strato λ = 0,0807 m, nessun altro filtro, massimo R² aggiustato positivo sulle partenze qualificate e apertura su P posizioni adiacenti alla stessa quota. Per continuità uso 98 quote 1,25–49,75 m a 0,5 m. Le quote sono della replica. Non assumo equivalenza col suo fuoco a 2 strati.
* Regola «gruppo presso P140 e calma oltre P100». Finestra bersaglio T = P128–148 centrata a P138 entro il bordo. Fondo Q = P101–121 di pari larghezza. Escludo P122–127 dal contrasto per separare le 2 finestre. Sommo con gli zeri, senza riscalare per posizione. Scatta se la massa T è positiva e almeno doppia di Q, il massimo di P101–148 è a P135–145 e la componente connessa positiva del massimo, ritagliata in T, porta almeno metà della massa T e occupa almeno 4 righe di quota (2 m di celle). Connessione a 8 vicini, parità al primo indice posizione poi quota. Il massimo deve essere in T. Mappa vuota sempre negativa. 2× dà una differenza leggibile, metà impone un gruppo dominante, 4 righe evitano una sola striscia di celle. Sono criteri nostri. Registro anche masse, picco, estensione, frazione dominante e conteggi separati. Nessuna probabilità da frequenze spaziali.
* Per ciascuna configurazione prima le 2 linee C1 e C2 (−2.100 e −1.300 pixel in azimut), 1 rumore a moduli FFT2 conservati della stessa striscia (seme 4), 10 permutazioni intere delle coppie della vera dopo F1 (semi 1901–1910, identiche per tutte le posizioni). Per queste il tracking vero è un ingresso necessario. Il programma costruisce i vettori senza mostrare misure sulla vera e li permuta PRIMA di focalizzarli. Nessuna mappa ordinata vera fino alla scrittura con UTC, regola, tabella e hash dei controlli di tutte le configurazioni. Se scatta sulla vera e su nessun controllo, separazione osservata a favore di Manu per quella configurazione. Se scatta anche sui controlli, riportare quali, senza cambiare la soglia. Se non scatta sulla vera, niente separazione secondo questa regola. Gli esiti non certificano la presenza o assenza di vuoti. Le permutazioni non sono 10 scene.
* Verifica separata di geometria. Nella stessa mappa vera e nei controlli misuro le 3 scatole di F187 alle nostre quote senza traslazioni. Riporto quante hanno massa positiva, necessario ma insufficiente per parlare di 3 livelli. Uso le 2 regioni interne per una prova di posizione, non per dichiarare la geologia del fondo.

## vera

Inizio UTC 2026-12-12T08:47:46.959313+00:00  
Fine UTC 2026-12-12T08:47:47.759268+00:00

* Banco A, P = 10. Vera 0/1.
* Banco A, P = 5. Vera 1/1.
* Banco B, P = 10. Vera 1/1.
* Banco B, P = 5. Vera 1/1.
