# Un limite del nostro test, non nuove camere viste dal SAR

13 settembre 2026. Completati 18 casi sintetici, con protocollo sigillato
prima dei risultati. Nessun dato radar reale nuovo e stato interrogato.
**Non abbiamo ancora riconosciuto camere reali in modo affidabile.**
Questa prova controlla se la catena conserva due firme artificiali gia
usate nei vecchi test, non se i vuoti producano davvero quelle firme.

## Il risultato che cambia il peso della prova precedente

La Galleria artificiale e perfettamente allineata con l'asse noto. La
formula continua supera il criterio di forma e orientamento. Ma passando
alla sola griglia nativa, PRIMA dell'inversa, il massimo cambia:

| Stadio | 4 ottobre | 16 settembre |
|---|---:|---:|
| Asse atteso, modulo 180 gradi | 153.72 gradi | 153.72 gradi |
| Massimo della firma continua, scan a 5 gradi | 155 gradi | 155 gradi |
| Massimo dopo griglia e interpolazione | 170 gradi | 145 gradi |

Il ricalcolo indipendente conferma questi massimi.
Entrambe le date escono dai 5 gradi consentiti. Il test angolare non ha
quindi dimostrato sufficiente sensibilita neppure a questa firma ideale
campionata. **Il mancato allineamento nei dati reali non puo essere usato
come una prova forte contro la presenza di una struttura.** E un limite
nostro documentato, non un motivo per allargare ora la soglia sui dati.

Questo non cancella i punteggi storici, non dimostra che il loro software
funzioni e non trasforma le macchie reali nella Galleria. Distingue il
mancato superamento di un criterio dalla validita del criterio stesso.
[Curve della simulazione](GRIGLIA_E_ANGOLO.png).

## Sotterranea e stabilita del calcolo

La firma artificiale delle pareti passa il campionamento: T=0.883 e 0.873.
Il ramo primario la conserva descrittivamente sulle due date: T=0.771 e
0.713. I due rami a 6250 Hz non conservano questa firma parziale. Sono
risultati del campo fittizio, non rilevamenti della Camera Sotterranea.

15 dei 18 casi eccedono il limite prudenziale dei controlli di calcolo
indipendente. Gli scarti relativi massimi sono piccoli, fino a circa
0.0044%, contro il limite prefissato 0.0002%. Non significano che tutti
i risultati siano sbagliati; impediscono pero il superamento formale
del controllo di stabilita scelto. Anche il risultato favorevole delle
pareti rimane pubblicato con questo limite, senza cambiare la tolleranza.

L'audit indipendente e parziale: conferma tutti i punteggi dai campioni,
ma non supera ogni controllo di ricalcolo dei prodotti e della catena.
I suoi mancati superamenti sono conservati nel rapporto, non nascosti.

Il campo costante sul dominio finito delle quote non supera il criterio
completo di forma. Nel ramo
con demean viene comunque deformato lungo la quota: la differenza L2
del modulo e circa 43%, pur senza una struttura nel generatore. Questo
mostra una risposta dell'operatore, non la causa dimostrata di ogni
contrasto visto nei dati reali.

## Conclusione operativa

**Non e emersa una nuova capacita di vedere dentro o sotto la piramide.**
E emerso un problema concreto da risolvere nel nostro test angolare prima
di attribuire peso a un suo insuccesso. Occorrerebbe verificare un criterio
che tenga conto del campionamento, prima su simulazioni e poi con un nuovo
protocollo esplicito; non correggere retroattivamente l'esito del 12 settembre.

Le firme qui usate non sono volumi finiti: GG e infinita lungo l'asse,
SC e estrusa a tutte le quote. Non viene testata la localizzazione in
profondita. Generazione con lo stesso dizionario dell'inversa e assenza
di rumore sono condizioni favorevoli, non validazione fisica indipendente.
**Nessuna equivalenza dimostrata col software Biondi-Malanga e nessuna
prova degli otto pozzi a 648 metri.** Big Void e corridoio nord restano fermi.

Protocolli e risultati precedenti conservati. Nuovi file circa 10 MiB,
nessun download o cubo radar pesante. Dettagli, stato delle verifiche e
comandi in [LEGGIMI.md](LEGGIMI.md).
