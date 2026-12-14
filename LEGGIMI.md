# Giza SAR, verifica con dati aperti

Filippo Biondi e Corrado Malanga sostengono che un satellite radar possa ricostruire l'interno delle piramidi di Giza dalle vibrazioni che misura sulla loro superficie. Il metodo si chiama tomografia SAR Doppler. Se funziona, le camere che conosciamo devono uscire al loro posto.

L'ho ricostruito dai documenti pubblici e l'ho provato sui dati radar aperti, con la regola del successo scritta prima di guardare il risultato. In questo repository ci sono tutte le prove, ognuna con il protocollo, il codice, i numeri e i limiti.

Il racconto completo, prova per prova e con le figure, è nella pagina del Lab.

- Italiano, https://www.accadradinuovo.com/Lab/giza_sar_verifica.html
- English, https://www.accadradinuovo.com/Lab/giza_sar_verifica_en.html

## In breve

Dal 3 settembre al 12 dicembre 2026 le camere note della piramide di Cheope non sono mai uscite in modo ripetibile.

Questo non dice che sotto Giza non ci sia niente. Dice che il metodo, ricostruito e provato sui dati pubblici, le camere note non le vede.

Non è il programma privato di Biondi e non sono i suoi dati COSMO-SkyMed. È una ricostruzione dichiarata su dati pubblici, e il risultato vale per quella. Ho scritto a Filippo Biondi per avere i suoi dati e il suo programma. Se me li manda, rifaccio le prove con quelli e le pubblico qui, qualunque sia il risultato.

## Le prove, in ordine di data

| Quando | Cosa ho provato | Esito | Cartella |
|---|---|---|---|
| 3-23 settembre | 101 prove sulle varianti del metodo, dalla prima replica alla ricetta di BiondiProtocol | Le camere non escono in modo ripetibile. Le prime prove del 4 settembre le ho ritirate, e il catalogo spiega perché. | [tests/prova_camere/file](tests/prova_camere/file) |
| 23 settembre | Le 4 camere note su 2 riprese Capella, con le regole sigillate prima di aprire le immagini | 4 prove su 7 falliscono, nelle altre 3 il calcolo non dà un valore sul punto. Nessuna camera esce, nemmeno il Re su cui avevo tarato la scala. | [tests/prova_camere](tests/prova_camere) |
| Novembre | La versione 1.9 di Seyfzadeh, su 3 riprese aperte | Le camere note e i 3 livelli del pozzo di Osiride restano nella media. Le fasce in profondità compaiono uguali su terreno vuoto e nel rumore. | [tests/replica_v19](tests/replica_v19) |
| Novembre | La vibrazione negli impulsi radar grezzi, prima che diventino un'immagine | Sulla faccia ovest di Cheope nessun movimento sopra i 60 micron. Il micron di cui parlano gli autori questo dato non lo conferma e non lo esclude. | [tests/cphd_capella](tests/cphd_capella) |
| 1-6 dicembre | I 7 filtri di Seyfzadeh, il riflettore di lato, la sua linea intera e i suoi banchi a 2 Hz e a 1.700 Hz | Il pozzo di Osiride non si stacca dai controlli in nessuna delle 6.480 combinazioni. Un riflettore fermo di lato compare come una fascia in profondità. Sulla linea intera c'è un risultato parziale a suo favore, che però passa anche su punti di controllo e sul rumore. | [tests/sette_filtri](tests/sette_filtri) |
| 11 dicembre | Le 4 camere note seguendo i passi del paper, su 3 riprese Capella e ICEYE | 0 camere su 4. 2 punti fermi in superficie, a 18 metri l'uno dall'altro, danno un picco a 80-100 metri di profondità. | [tests/camere_dicembre](tests/camere_dicembre), solo le figure |
| 12 dicembre | Come sono fatte le loro sezioni a colori | Hanno il segno di una media su blocchi di circa 12 metri per 4,5. Sotto le camere disegnate il Re e la Regina non si staccano dalla pietra intorno. Le stesse sezioni stanno in 2 versioni del paper che dichiarano 3,71 e 0,92 metri di risoluzione. | [tests/camere_dicembre/figura24_crop_outlines_offsets](tests/camere_dicembre/figura24_crop_outlines_offsets) |
| 12 dicembre | Il pozzo di Osiride con il passo fine e il pozzo di Campbell | Nella mia replica c'era un difetto. Tolto quello, la mappa riproduce la figura di Seyfzadeh del 4 dicembre e il gruppo sopra il pozzo ricompare. La stessa regola scatta anche su 2 linee più a nord. Su Campbell la mappa resta vuota. | [tests/pozzo_12dic](tests/pozzo_12dic) |
| 13 dicembre | I miei numeri accanto a quelli di Daniel Kravtsov, sulla figura 24 e sulla cima di Chefren | Sulla figura 24 i numeri coincidono. Il passo verticale è 18 o 22 pixel secondo la media tolta, quello orizzontale è sempre 52. Sulla cima le 2 prove restano separate e nessuna delle 2 limita il movimento. | [tests/camere_dicembre/figura24_crop_outlines_offsets](tests/camere_dicembre/figura24_crop_outlines_offsets) |

## I risultati a favore del metodo

Ci sono, e stanno nel catalogo insieme agli altri.

- Il primo passo del metodo, misurare dal satellite piccoli movimenti, sulla diga di Mosul dà un indizio vicino alle centrali.
- Sulla piramide l'ordine delle sotto-immagini porta informazione, con una probabilità di caso di 0,002. Lo stesso test risponde anche su una collina senza cavità e non sul corpo della diga dove la galleria c'è, quindi quell'informazione viene dalla forma della superficie.
- Il 12 dicembre, tolto un difetto dalla mia replica, la mappa riproduce la figura di Seyfzadeh del pozzo di Osiride. Cosa produca quel segnale resta aperto.

## Come è fatta una prova

1. Scrivo il protocollo, con la regola che decide successo o fallimento e le posizioni di controllo.
2. Protocollo e codice vengono sigillati con l'impronta SHA-256 di ogni file e l'ora, prima di aprire le immagini radar. I file del sigillo si chiamano `SIGILLO`.
3. Il codice gira. Ogni camera o pozzo viene confrontato con le posizioni intorno, con il terreno vuoto e con il rumore.
4. L'esito si scrive come esce, con quello che la prova non dice.
5. Quando un controllo successivo trova un errore mio, la prova viene ritirata o corretta e resta nel catalogo con il motivo. Ci sono le prove del 4 settembre e il difetto del 12 dicembre.

Delle 101 prove di settembre, 44 sono su dati radar reali, 22 su dati sintetici, 15 sono controlli di codice e di calcolo, 20 sono letture delle fonti. In 45 la regola del successo era scritta prima di vedere i risultati.

## Come si lavora

Ogni prova la disegno io e ne decido la regola. Il codice lo scrivono e lo fanno girare gli agenti di programmazione IA, OpenAI Codex e Claude Code, sul mio computer.

Ogni agente riceve il lavoro dell'altro con un compito solo, smontarlo. Codex ha fatto la replica cieca del 3 settembre (prova P13), la verifica che mi ha fatto ritirare le prove del 4 settembre (P22) e la prova dell'11 dicembre sulle camere note. L'audit del 14 settembre (P90) è di Claude, e ha mostrato che i risultati favorevoli di quella settimana erano artefatti del calcolo.

Niente va sulla pagina del Lab prima che l'altro agente abbia provato a demolirlo.

## Cosa c'è nel repository

```
tests/
  prova_camere/          23 settembre, le 4 camere note con le regole sigillate
    file/                protocollo, sigillo, esito, codice, catalogo delle 101 prove
  cphd_capella/          novembre, la vibrazione negli impulsi grezzi Capella
  replica_v19/           novembre, la versione 1.9 di Seyfzadeh
  sette_filtri/          1-6 dicembre, i 7 filtri e il riflettore di lato
    3dicembre/           il finto muro attraverso i filtri in serie
    linea_intera/        la sua linea intera, con i banchi a 2 Hz e a 1.700 Hz
  camere_dicembre/       11-13 dicembre, le camere coi passi del paper, la figura 24
  pozzo_12dic/           12 dicembre, il pozzo di Osiride col passo fine, il pozzo di Campbell
  rapporto_sar_giza.pdf  il rapporto del 4 settembre, superato
  replica/               la replica indipendente del 4 settembre, superata
DATA.md                  da dove vengono i dati radar e come si scaricano
NOTICE.md                licenze, materiale di altri, cosa cambia rispetto ai file del sito
```

`CATALOGO_PROVE.md` in `tests/prova_camere/file` elenca una per una le 101 prove di settembre, con la variante usata, il criterio, l'esito e le correzioni fatte dopo.

## Far girare il codice

Il codice è Python 3 con numpy e scipy, rasterio per leggere le riprese e matplotlib per le figure. Alcuni pacchetti hanno un piccolo aiuto in C++, compilato dallo script che lo usa.

Le riprese radar non sono nel repository. Sono dati aperti e [DATA.md](DATA.md) dice dove scaricarle.

- Il codice del 23 settembre usa alcuni lettori dei dati Capella del mio archivio, che non sono inclusi.
- Il codice della prova dell'11 dicembre sulle camere non è ancora qui. Ci sono le figure, e i risultati sono nella pagina del Lab.
- Gli script sono nati per rispondere a 1 domanda ciascuno, su 1 macchina. I percorsi si impostano in testa a ogni script.

Il controllo più rapido non richiede dati radar. `check_dips.py` in `tests/camere_dicembre/figura24_crop_outlines_offsets` riproduce i passi di 52 e 18 pixel della figura 24 dal solo file `campo24.npz`.

## Se trovi un errore

Apri una issue. Scrivi quale prova, quale file e quale numero. Se l'errore è mio la prova viene corretta o ritirata, qui e nella pagina del Lab, con il tuo nome se lo vuoi.

Una critica del tipo "la catena vera è diversa" è giusta finché la catena vera non è pubblica. Se hai i parametri, mandali e rifaccio la prova.

## Autore e licenza

Pietro Canini, autore della trilogia "Accadrà di nuovo". https://www.accadradinuovo.com

Codice con licenza MIT. Testi, tabelle e le mie figure con licenza CC BY 4.0. Dettagli e materiale di altri in [NOTICE.md](NOTICE.md).
