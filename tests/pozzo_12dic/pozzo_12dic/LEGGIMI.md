# Pozzo di Osiride con il passo fine e pozzo di Campbell, 12 dicembre 2026

Immagine ICEYE X50 del 2 giugno 2025, archivio aperto. I dati radar e i vettori di spostamento non sono nel pacchetto per il peso. Ci sono i protocolli con le impronte, i programmi, le tabelle e le mappe finali.

## Pozzo di Osiride
- PROTOCOLLO_INTERNO.md, la prova sigillata alle 08:37:37 UTC (passo grosso nel primo passaggio). A P = 10 è fallita.
- ADDENDUM_GRIGLIA.md, l'aggiunta sul passo fine, scritta alle 08:48:42 UTC dopo aver visto quell'esito.
- ADDENDUM_INTERA.md, il confronto con la figura di Seyfzadeh del 4 dicembre su tutta la linea.
- PROTOCOLLO_LEAP.md, la prova sul passo fra le coppie.
- SIGILLO_*.txt, le impronte sha256 dei testi e dei programmi.
- esiti/, tabelle e mappe. griglia_vera.csv e griglia_controlli.csv sono la regola interna col passo fine. scala46.csv e intera_vera.csv sono il confronto con la sua figura. leap_*.csv la prova sul passo fra le coppie.
- azimut/, la prova sul difetto del primo passaggio di allineamento (LEGGIMI.md lì dentro).
- prog/, i programmi. prog/base/registrazione.py è l'allineamento in 2 passaggi, prog/griglia.py lo rifà col passo fine, prog/misura.py contiene la regola interna.
- regola_traslata/, la stessa regola spostata lungo tutta la linea in 102 partenze (PROTOCOLLO.md, ESITO.md, traslata.csv).
- pozzo_it.png e pozzo_en.png, la figura della pagina.

## Pozzo di Campbell
- campbell/PROTOCOLLO.md e ADDENDUM.md, sigillati prima del calcolo, con SIGILLO.txt.
- campbell/ESITO.md, la sintesi.
- campbell/esiti_A_* (passo grosso) ed esiti_G_* (passo fine), con controlli.json scritto prima di centrale.json.
- campbell/dopo_esito/, le prove fatte dopo l'esito, fra cui la stessa catena puntata sul pozzo di Osiride.

Le quote sono quelle della replica, a 1 strato. Nel confronto con la figura di Seyfzadeh la quota della replica è la sua più 2,5 metri, ed è un'ipotesi sul suo fuoco a 2 strati.
