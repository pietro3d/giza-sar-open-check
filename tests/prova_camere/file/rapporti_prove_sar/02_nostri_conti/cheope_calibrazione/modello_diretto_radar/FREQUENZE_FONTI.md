# Frequenze: Fonti E Uso Nel Modello Diretto

Verifica del 6 settembre 2026. Ricerca pubblica senza contatti, account o
download di nuovi dati sperimentali. Letto prima
[MISURE_REALI_HVSR.md](../elasticita_incertezze/MISURE_REALI_HVSR.md).
Questa nota non modifica esperimenti o protocolli precedenti.

## Il Riferimento Sismico Di Circa 2.3 Hz

La fonte e' ELGabry et al., *Architectural and geotechnical aspects affecting
earthquake resilience for the antique Egyptian Khufu pyramid*, Scientific
Reports 16, 14032, pubblicato il 21 maggio 2026. Il 2026 identifica la
pubblicazione: non assumiamo che identifichi le date delle registrazioni.

Sono riportati 37 punti, un accelerometro triassiale, 15 minuti per punto,
100 campioni/s, finestre di 2048 campioni e smoothing Parzen di 0.25 Hz.
Il 76% delle misure presenta picchi tra 2.0 e 2.6 Hz, media circa 2.3 Hz;
il terreno circostante circa 0.6 Hz. L'osservabile e'
`H/V = sqrt((P_NS + P_EW) / P_UD)`, non lo spostamento assoluto.
Gli autori precisano che non e' la vera funzione di trasferimento
dell'edificio e non fornisce una caratterizzazione modale completa.
[Fonte primaria, metodi e discussione](https://www.nature.com/articles/s41598-026-49962-6).

Rimangono le incongruenze Mp35/Mp37 gia' annotate nella nota locale.
Non abbiamo recuperato serie grezze pubbliche, calibrazioni complete o
simultaneita' con le nostre acquisizioni SAR. Non attribuiamo quindi
un'incertezza statistica inventata alla media 2.3 Hz.

Ricalcolo eseguito: `2048/100 = 20.48 s`, `100/2048 = 0.048828125 Hz`,
`100/2 = 50 Hz`. Il primo valore e' la durata della finestra, il secondo
il passo DFT, non un errore sperimentale. Il terzo e' Nyquist:
queste registrazioni non possono identificare senza ambiguita' un tono
a 110 Hz, indipendentemente dalla banda nominale dello strumento.
Questo non dimostra che una vibrazione a 110 Hz non esista.

## L'Attribuzione Dei 110 Hz Al Coffer

Aggiornamento, stesso giorno: l'utente precisa "I 110 li misura Reid e Dunn
credo". Le attribuzioni sono verificate separatamente; la pista Danley
qui sotto rimane il controllo della precedente formulazione, non una
risposta sostitutiva alla nuova indicazione.

### Pista Danley

Non ho trovato una fonte primaria che documenti la specifica affermazione
"Tom Danley misuro' 110 Hz nel coffer nel 1990". La sua ripetizione
nel [Lab dell'utente](https://www.accadradinuovo.com/Lab/chladni_coffer_v2_en.html)
non costituisce una conferma indipendente.

Ho letto entrambe le pagine del resoconto in prima persona di **Tom Danley**,
*The Great Pyramid: Early Reflections & Ancient Echoes*: prima pubblicazione
luglio/agosto 2000, ripubblicazione 29 maggio 2024. Descrive altoparlanti,
microfono B&K e analizzatore TEF; uno sweep 200-10 Hz evidenzia modi della
stanza attorno a 90 e 30 Hz. Riferisce anche risonanze del sarcofago,
senza assegnargli qui 110 Hz. Il tentativo con accelerometro sulle travi
e' dichiarato non informativo: il segnale era sommerso da rumore elettrico
a 50 Hz e altro rumore. La successiva analisi DAT riguarda il segnale
microfonico. Il testo non verifica ne' il numero 110 ne' la data 1990.
[Danley, pagina 1](https://www.prosoundweb.com/the-great-pyramid-early-reflections-ancient-echoes/),
[pagina 2, sezioni Complimentary Slopes e Let Me Take You Higher](https://www.prosoundweb.com/the-great-pyramid-early-reflections-ancient-echoes/2/).

### Pista Reid

La precisazione dell'utente individua effettivamente un altro sperimentatore.
Nel resoconto in prima persona dell'intervista a Lauren Clark, Reid
distingue **1996: misura acustica** e **1997: cimatica**. Per la prima
descrive oscillatore a toni puri, altoparlante nel coffer, microfono che
dichiara calibrato e analizzatore di spettro. Variando il tono osserva un
forte aumento del livello sonoro e, poco oltre, battimenti. Letta la
trascrizione pubblica della parte pertinente; audio non ascoltato,
trascrizione ospitata da un aggregatore e non verificata parola per parola.
[Intervista The Good Sounds, pubblicata 30 marzo 2026](https://www.listennotes.com/podcasts/the-good-sounds/john-stuart-reid-on-cymatics-SkowEFciQKy/).

Il valore **117 Hz** compare nella didascalia di una sua immagine e nel
resoconto pubblicato dalla sua intervistatrice Tia Kansara, sezione
"Granite that remembers". Quest'ultimo attribuisce il valore alle prove
del 1996: e' una testimonianza retrospettiva, non il registro sperimentale.
Queste fonti non documentano 110 Hz esatti, ne' autorizzano a identificare
110 e 117 come una stessa misura con errore noto.
[Didascalia di Reid](https://pixels.com/featured/sarcophagus-in-kings-chamber-john-stuart-reid.html),
[intervista e resoconto Kansara, 26 agosto 2026](https://togetherwerisepodcast.substack.com/p/together-we-rise-john-stuart-reid).

Il resoconto sul **sito di Reid** documenta invece la prova cimatica del
1997: membrana PVC, sabbia, altoparlante e oscillatore; la risposta
dell'altoparlante non venne equalizzata. Frequenza e livello erano variati
per ottenere le figure. Non e' una misura senza perturbazioni del coffer
aperto, ne' separa automaticamente aria, membrana e granito.
[Reid, Cymatics Experiment](https://cymascope.com/egyptology/).

**Interpretazione tecnica:** usare un'eccitazione forzata e' un modo valido
di cercare risonanze. Il problema non e' che ci fosse un altoparlante.
Una frequenza impostata diventa pero' un parametro di risonanza identificato
solo attraverso la risposta misurata e il controllo della sorgente e
dell'apparato. Nei materiali recuperati non ho curve numeriche
pressione/ingresso, incertezze, ampiezze di spostamento, misura con
accelerometro sul coffer, decadimento meccanico o Q. Non ricavo damping da
un tempo di riverbero della stanza e non invento un coefficiente di
accoppiamento coffer-piramide-superficie.

### Pista Dunn E Limiti Della Ricerca

Nei materiali primari pubblici consultati di **Christopher Dunn** non ho
individuato una sua misura autonoma a 110 Hz. La scheda del libro
*Giza: The Tesla Connection* presenta analisi acustiche ma non espone
apparato o risultato 110/117. Il testo *Giza Chant*, firmato Robert Vawter
sul sito ufficiale di Dunn, dichiara invece una ricreazione musicale e
frequenze modellate con AMROC: non va trasformato in un rilievo del coffer.
[Sito ufficiale Dunn](https://gizapower.com/gizeh/),
[Giza Chant, sezione The Frequencies](https://gizapower.com/gizeh/2016/07/18/the-giza-chant/).

Controllato anche il testo HTML dell'EPUB locale *Khnum-Khufu* indicato
dall'utente, SHA256
`b7bf40b12e3ec036d0562659ea61d461cd565fbfa316d41ac2d9aafb85299b2a`:
nessuna occorrenza di Reid, Dunn, 110, 117, centodieci o centodiciassette
nel testo privato dei tag. Questo e' un controllo testuale mirato, non
una nuova ispezione OCR di tutte le figure.

Non escludo ulteriori documenti: non sono stati letti integralmente i
libri di Dunn o *Egyptian Sonics*. Quest'ultimo e' disponibile come PDF
a pagamento nello [shop ufficiale Reid](https://soundmadevisible.com/product/egyptian-sonics/);
nessun acquisto effettuato. La citazione Klark Teknik/117 Hz trovata su
[SVPwiki](https://www.svpwiki.com/Great-Pyramid) resta una pista secondaria
non verificata sul registro originale,
non la base di una calibrazione. Il sito principale Dunn ha dato errore
406, ma il percorso pubblico `/gizeh/` e gli articoli citati erano leggibili.

## Decisione Proposta

- **2.0-2.6 Hz:** riferimento esterno per la plausibilita' della risposta
  dinamica. Un confronto quantitativo deve simulare H/V nelle posizioni
  dei sensori, includendo sorgente, smorzamento e terreno. Far coincidere
  un autovalore a base incastrata con 2.3 Hz non identifica una camera.
- **110/117 Hz:** la pista acustica Reid merita distinzione dalla precedente
  attribuzione Danley, ma nessuno dei due valori entra in questa fase come
  frequenza strutturale calibrata. Non usarli per scegliere rigidezza o
  danno del coffer. Un'eventuale prova a una di queste frequenze deve
  essere uno scenario sintetico dichiarato, con adeguata convergenza
  della discretizzazione e accoppiamento aria-solido, non una validazione
  derivata dal solo numero citato.
- **Passaggio al SAR:** pressione acustica in aria e moto del solido sono
  osservabili diversi. Il modello deve produrre lo spostamento esterno
  lungo la linea di vista, con ampiezza, fase e accoppiamento fisico.
  Un rapporto H/V o una frequenza da soli non forniscono tali grandezze.
  Nessuna ampiezza reale viene stimata in questa nota.
