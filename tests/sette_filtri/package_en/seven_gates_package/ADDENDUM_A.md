# Addendum A al protocollo | L'ipotesi del riflettore di lato

Scritto il 1/12/2026 dopo la fine del tracking e PRIMA di eseguire qualunque fit sulle 3.360 coppie (il sigillo del protocollo è
intatto, nessuna mappa esiste ancora). Nasce da un conto fatto controllando la coerenza fra banco lungo e banco corto.

## Il conto
Nel banco descritto in pubblico l'immagine O è l'immagine R a cui si toglie 1 bin da 1 Hz al bordo basso della maschera e se ne
aggiunge 1 al bordo alto (R-O = 1 Hz). Quindi O - R, sul riquadro, è la somma di 2 sole sinusoidi lungo l'azimut:
(1/PRF)·[X(b)·exp(2πi·b·n/PRF) - X(a)·exp(2πi·a·n/PRF)], dove X(f) è la trasformata dell'INTERA colonna di azimut (76.182 righe,
circa 5 km) alla frequenza f. Un bin da 1 Hz non è locale: ci entrano con lo stesso peso tutti i riflettori della colonna.
Lo spostamento misurato fra R e O è, al primo ordine, una funzione lineare di O - R. Per un riflettore alla riga m, visto da un
riquadro alla riga n0, X(f) vale A·exp(-2πi·f·m/PRF): passando da una coppia alla successiva (f aumenta di 1 Hz) la sua fase gira di
2π·(n0-m)/PRF. La serie dei vettori q(k) contiene quindi una sinusoide con (n0-m)/PRF cicli per coppia.
Il fit cerca proprio sinusoidi in k e chiama «profondità» la loro frequenza: con il fuoco lineare la quota z corrisponde a z·dt/s cicli
per coppia (dt = T/B = 0,000204972 s per Hz, s = 2,17681 m·s). Uguagliando:

    z = s·Δn / (PRF·dt) = 0,1003 m per riga di distanza in azimut   (PRF = 105.899,339 Hz)

Con righe da 0,0656 m: **z = circa 1,53 volte la distanza in azimut fra il riquadro e il riflettore.**
Se il conto è giusto, l'asse «profondità» del tomogramma è la distanza in azimut dai riflettori forti della stessa colonna di range, e
una fascia a quota costante lungo una linea è un allineamento di riflettori (un muro, un bordo) parallelo alla linea. Con maschere
rettangolari i lobi laterali non si smorzano, ed è il motivo per cui il rettangolare accende più celle di Hamming (27/11: 65% contro 13%).
Limite del conto: l'accoppiamento fra la sinusoide e l'immagine locale cambia lentamente con k (l'immagine R si rinnova in circa 1.773
coppie), quindi la riga è allargata; il segno di Δn non si distingue.

## Prova A1, sui dati veri (nessun calcolo nuovo di tracking)
Per le 5 linee reali (L1, L2, L3, piana, piana sud) e W = 1300 e 1990: mappa T(x, z) a P=1, b/a>0,10, Track 1, settore tutto, S
aperto, modo aperto. Luminosità attesa: I(x, Δn) = somma, sulle 32 colonne di range del riquadro fine, di |s(n0+Δn)|² + |s(n0-Δn)|²,
lisciata lungo Δn su PRF/W righe. Si confronta T(x, z) con I(x, z/(0,1003·κ)) con la correlazione di Spearman sulle celle con z ≥ 8 m,
linea per linea, per κ da 0,5 a 2,0 a passi di 0,1. Controllo: stessa cosa con la luminosità presa 200 colonne di range più in là.
**Previsione:** la correlazione media sulle 5 linee ha il massimo per κ fra 0,9 e 1,1, a κ=1 supera 0,2, e col controllo spostato resta
sotto la metà di quel valore. Se il massimo cade altrove o la correlazione è sotto 0,1 l'ipotesi è smentita.

## Prova A2, riflettore piantato in superficie
Nella striscia SLC della linea «piana» si aggiunge una fila di riflettori puntiformi parallela alla linea, 300 righe di azimut più in
là (19,7 m), su tutte le colonne della striscia, con fase casuale per colonna (seme 7) e ampiezza pari a 3, 10 e 30 volte lo scarto
quadratico medio dell'ampiezza della striscia; la riga aggiunta è limitata in banda come la scena (|f| ≤ 0,373·PRF). Si rifà il tracking
K=3360 della linea piana e il fit a W=1990 (b/a>0,10, Track 1, P=1 e P=8).
**Previsione:** compare una fascia a 30,1 m di «profondità» (0,1003·300), entro ±3 m, su tutte le posizioni; il profilo medio a quella
quota supera di almeno 3 volte quello della piana senza riflettore già con ampiezza 10. Se la fascia non compare o compare a un'altra
quota l'ipotesi è smentita.

## Cosa cambierebbe
Se A1 e A2 confermano, il confronto con i controlli (pozzo, piana, rumore) ha una spiegazione: ogni scena con riflettori sparsi accende
celle a tutte le quote, e i filtri scelgono fra lobi laterali. Non proverebbe che sotto Giza non ci sono vuoti: proverebbe che questo
banco, così com'è descritto, non misura la profondità.
