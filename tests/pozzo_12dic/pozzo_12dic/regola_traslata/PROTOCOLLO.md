# Regola interna spostata lungo tutta la linea, passo fine (12/12/2026)

Testo fissato alle 09:06:34 UTC del 12/12/2026, prima dei calcoli. Qui è riportato senza i nomi interni degli strumenti, quindi l'impronta dell'originale non vale per questo file.

Scopo. La regola interna (prog/misura.py, funzione lettura) è stata applicata solo nella posizione del pozzo: quiete P101-121,
bersaglio P128-148, picco a P135-145. Qui la stessa regola, identica in ogni soglia, si sposta di d posizioni, d da -101 a 0 (102 partenze),
sulle mappe a tutta la linea col banco G (850 Hz, B = 2 Hz, leap 1, 1.701 coppie, W = 1.300, b/a > 0,30, F1, passo fine 0,0001 nel primo stadio).

Serie: vera, C1, C2, rumore (vettori nuovi calcolati con lo stesso tracking, passo 0,0001),
10 permutazioni delle coppie della vera (semi 1901-1910, come in prog/interno.py). Supporto P = 10 (primaria) e P = 5.

Esito per partenza d: T = somma su P128+d..P148+d, Q = somma su P101+d..P121+d, picco cercato su P101+d..P148+d;
passa se T > 0, T >= 2 Q, picco fra P135+d e P145+d, gruppo connesso (anche in diagonale) attorno al picco dentro il bersaglio con
almeno metà di T e almeno 4 quote. Controllo di coerenza: a d = 0 la vera deve ridare l'esito di esiti/griglia_vera.csv.

Si riporta per ogni serie e P: quante partenze su 102 passano, e quali. Nessuna probabilità. La vera a d = 0 è già nota (passa): conta
come si comportano i controlli lungo tutta la linea e quante partenze passano sulla vera fuori dal pozzo.
Previsione scritta prima: i controlli passano in qualche partenza (fra 1 e 10 su 102 ciascuno), la vera in 3-8 partenze vicine a d = 0.
