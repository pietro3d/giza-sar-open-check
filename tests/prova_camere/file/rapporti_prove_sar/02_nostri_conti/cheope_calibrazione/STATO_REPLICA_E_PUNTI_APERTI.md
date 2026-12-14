# Stato Della Replica E Punti Aperti

Aggiornamento successivo: il confronto Fourier sullo stesso Y complesso
e ora stato eseguito; [esito e limiti](fourier_verifica/ESITO.md).
La nota sotto conserva il riesame precedente alla nuova prova.

5 settembre 2026. Riesame limitato delle fonti e del nostro codice, non
una nuova elaborazione SAR. Nessuna camera o struttura profonda rilevata
in questa fase; nessuna equivalenza numerica con il software originale
dimostrata. I risultati precedenti non vengono modificati.

## Un Limite Nostro Concreto

Il paper pubblicato, Eq.24 e paragrafo successivo, descrive sia
`h = A^dagger Y` sia DFT/compressione dell'impulso. Il libro, membro
`index_split_007.html`, ancora `kobo.465.1`, specifica il modulo del
risultato della FFT. La trascrizione tecnica di Biondi, righe 6 e 40-43,
parla ripetutamente di trasformata di Fourier. Questi passi sono stati
riletti direttamente, non soltanto tramite il nostro audit.

La prova `capella_finale` esaminata ammette invece pseudoinversa troncata
e ridge (`inversion.py`, funzioni di controllo e inversione, righe 43-47
e 107 e seguenti). L'equivalenza con una focalizzazione Fourier non e
dimostrata. Una FFT storica sul modulo iniziale non sostituisce il
confronto sullo stesso osservabile complesso, senza quel pretrattamento.
Questo limite era gia documentato nella nota dagger, non e una nuova
scoperta a favore della validita fisica del metodo.

Ricalcolo in questo riesame: per A=[[1,1],[1,exp(i*pi/3)]] e Y=[1,1],
la pseudoinversa restituisce [1,0]; A^H Y/2 restituisce
[1,0.75-0.4330127018922193i]. Il modulo del secondo coefficiente passa
da 0 a 0.8660254037844386. E un controesempio algebrico, non un risultato
sulle camere. Non prova che gli autori usino proprio A^H o questi pesi.

Resta motivato verificare separatamente la lettura Fourier sul medesimo
Y complesso, con convenzioni e controlli fissati prima dei nuovi risultati.
Non e stata eseguita qui. Non si cambia retroattivamente il protocollo
congelato e non si considera questa alternativa una garanzia di successo.

## Cosa Non Manca E Cosa Non E Identificato

Abbiamo dati complessi Capella e Umbra. Orbite e tempi dei nostri prodotti
sono ricavabili dai metadati; non sono genericamente dati mancanti.
Non abbiamo ancora associato in modo affidabile una figura pubblicata
a uno specifico nostro prodotto e ai suoi parametri di elaborazione.
L'associazione e utile per una replica numericamente esatta, ma non e
un prerequisito universale per una validazione indipendente su altri dati.

Il confronto recente `identita_scene` riguarda provenienza e immagini
di superficie, NON l'inversione del sottosuolo. I due run completi hanno
1696 e 128 confronti, senza abbinamenti accettati. Nel secondo tutti i
record terminano prima di una trasformazione geometrica verificabile.
Manca ancora il controllo positivo su immagini SAR reali degradate:
questi esiti non dimostrano che le acquisizioni siano diverse. Il primo
tentativo sul paper, interrotto per un ritaglio fuori immagine di un pixel,
resta distinto dal successivo run corretto e completo.

## Limite Della Lettura E Della Conclusione

Sono stati consultati testi, trascrizioni e figure. Non e stata verificata
ogni parola sull'audio o ogni formula in ogni fotogramma delle conferenze.
Le ricerche testuali non provano che un dettaglio non sia mai stato mostrato.
Anche la selezione di celle a singolo scattering, richiesta dalla sezione
5.2 del paper, non e certificata dal nostro tracking.

Il risultato resta: questa indagine non ha validato le camere o i pozzi,
ma non ha nemmeno riprodotto esattamente il programma degli autori.
Ottenere una figura simile sarebbe un passo di riproduzione, non ancora
la prova che una macchia localizzi una cavita reale.

Riferimenti: [audit fisico](audit_finale_fisica/AUDIT_FISICO.md),
[nota dagger e convenzioni](audit_finale_fisica/NOTA_DAGGER_T_2PI.md),
[risultati sulle camere](capella_finale/RELAZIONE.md),
[audit del confronto radar](identita_scene/diagnostics/AUDIT_RADAR.json).
