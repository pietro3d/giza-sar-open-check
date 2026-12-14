# Nota indipendente: dagger, tempo e convenzioni di Fourier

Data: 2026-09-05. Controllo di fonti e algebra, non nuovo esperimento su immagini.
Nessuna modifica alla pipeline congelata e nessun accesso a `04_replica_precedente`.

## Esito essenziale

Il paper **fornisce** una matrice A e la relazione `h = A^dagger Y`. Nel testo pubblicato esaminato, tuttavia, **dagger non viene definito esplicitamente** ne' come pseudoinverso di Moore-Penrose ne' come trasposto coniugato. Il nostro `raw_pinv` e' una lettura matematica difendibile del passaggio, non una equivalenza dimostrata con il programma degli autori. Anche il nostro kernel `exp(i*Kz*z)` e' una convenzione dimensionale dichiarata: non coincide letteralmente con l'esponente stampato, che contiene anche `2*pi*t`.

## Cosa dicono le fonti

Fonte principale: [paper pubblicato, sezione 4](https://www.mdpi.com/2072-4292/14/20/5231#sec4-remotesensing-14-05231), copia locale `01_loro/paper_2022_pagina_MDPI.txt`. I numeri seguenti sono le righe di questa copia, non del preprint.

- Righe 418-435, Eq.20-21: si passa dall'oscillatore nel dominio del tempo ai suoi k campioni, raccolti in Y complesso. La costruzione operativa di un fasore acustico a partire dai due spostamenti del correlatore non e' specificata univocamente.
- Righe 441-468, Eq.22: A e' dichiarata k per F; le voci stampate contengono `exp(j*2*pi*kz_i*t*z_j)` e si definisce `Kz=4*pi*B_perp/(lambda*r_i*sin(theta))`. Non compare qui una nuova definizione o normalizzazione del fattore t.
- Righe 478-501, Eq.23-24: si scrive che la relazione viene invertita e si usa `A^dagger Y`; il seguito parla di DFT e compressione dell'impulso. Non specifica algoritmo SVD, troncamento, regolarizzazione o definizione del dagger. La ricerca testuale sull'intero testo pubblicato non ha trovato definizioni Moore-Penrose, pseudoinverse, conjugate transpose, adjoint o Hermitian.
- La forma grafica della matrice in Eq.22 sembra avere F righe e k colonne, contrariamente alla dimensione dichiarata; h e' scritto `C^(1 x F)`, ma il prodotto di Eq.23 con A k per F richiede una colonna F per 1. Queste incongruenze di orientamento vanno risolte per programmare la formula, non considerate istruzioni numeriche complete.
- Righe 145-149, Eq.3: la precedente DFT radar usa esplicitamente gli indici discreti e `-j*2*pi*k*n/N`. Questa e' una definizione della DFT del primo stadio, non una definizione automatica di dagger nello stadio sonoro. Analogamente, i matched filter radar delle righe 111 e 181 non dimostrano quale inversore venga usato in Eq.24.

Libro: EPUB `Khnum-Khufu`, membro `index_split_007.html`, letto direttamente senza estrazione persistente.

- Riga 323, ancora `kobo.465.1`: l'energia visualizzata e' definita come **modulo del risultato della FFT**, impiegata per la compressione dell'impulso tomografico sonoro. Quindi modulo del risultato, non modulo quadro, e non istruzione di sostituire Y con `abs(Y)` prima dell'operatore.
- Riga 324, `kobo.466.1`: il tempo e' descritto come impiegato nell'apertura orbitale. Questo non fornisce un valore, unita' o normalizzazione per il t della matrice Eq.22.
- Il passaggio `kobo.327.4`-`kobo.335.1` parla di coniugazione/Hermitiana nel prodotto pixel a pixel dell'interferogramma. Non definisce il dagger dell'inversione sonica. La ricerca dei termini dagger, Penrose, pseudoinverso, inversa/inversione, trasposizione e coniugazione negli HTML del libro non ha trovato una definizione esplicita pertinente. Questo controllo riguarda il testo degli HTML, non una lettura OCR esaustiva di tutte le immagini incorporate.

Conferenza di Spoleto, trascrizione locale `01_loro/conferenza_spoleto_2026-07-27_GIZA_punta_iceberg.md`:

- Righe 509-510, circa 00:58:43-00:58:57, e 652-654, circa 01:32:49-01:33:16: inversione tomografica presentata come trasformata di Fourier delle vibrazioni.
- Righe 844-859, 02:18:52-02:22:09: si descrivono trasformata e antitrasformata con segni opposti, il prodotto adimensionale frequenza per tempo e la sostituzione concettuale tempo uguale spazio diviso velocita'. Non viene collegato questo discorso a una definizione numerica del t in Eq.22, ne' a un inversore Moore-Penrose o adjoint.
- Nessuna definizione dei termini dagger/Penrose/pseudoinverso/trasposto coniugato e' emersa dalla ricerca testuale nelle trascrizioni locali `conferenza*.txt`, `conferenza*.md` e nell'intervista Rogan disponibile. Una ricerca testuale non esclude spiegazioni presenti solo in slide, formule nelle immagini o altre registrazioni.

## Algebra: che cosa cambia davvero

Scrivendo `A=U*S*V^H`, il pseudoinverso usa `V*S^+*U^H`, mentre il trasposto coniugato usa `V*S*U^H`: il primo pesa i modi osservabili con `1/s`, il secondo con `s`. Sono equivalenti, a un fattore globale, soltanto se i valori singolari non nulli sono tutti uguali. Questo include la DFT completa opportunamente normalizzata e particolari matrici a righe o colonne ortogonali; non include automaticamente un dizionario non uniforme e mal condizionato. La parola DFT, da sola, **non prova** che gli autori intendessero l'adjoint e **non prova** che il nostro pseudoinverso sia equivalente al loro FFT.

Controesempio ricalcolato, senza dati SAR: con `A=[[1,1],[1,exp(i*pi/3)]]` e `Y=[1,1]`, il pseudoinverso restituisce `[1,0]`, mentre `A^H Y=[2,1.5-0.866025404i]`. Anche dividendo quest'ultimo per 2, il secondo coefficiente ha modulo 0.866025404, non zero. La differenza puo' modificare la struttura della mappa, non soltanto la luminosita'.

Per le unita', la definizione stampata di Kz ha dimensione `1/m`; la nostra convenzione la interpreta come numero d'onda angolare in rad/m, dato il fattore `4*pi`. Allora `Kz*z` e' un angolo. Un ulteriore `2*pi` resta **adimensionale**: non e' da solo un errore dimensionale, ma cambia la scala rispetto a questa convenzione. Per interpretarlo come conversione cicli/radianti servirebbe dichiarare se il Kz utilizzato nel codice sia il Kz stampato oppure `Kz/(2*pi)`.

Il fattore t e' piu' problematico: se e' tempo in secondi, `Kz*t*z` conserva dimensione temporale e non costituisce un esponente adimensionale. E' necessario che t sia normalizzato/adimensionale, che Kz abbia una definizione diversa, o che la stampa contenga un errore. Il testo verificato non permette di scegliere in modo univoco. Il tempo dell'oscillatore, il tempo orbitale del satellite e il ritardo di propagazione acustica non sono automaticamente intercambiabili.

Solo nell'ipotesi aggiuntiva di t costante e adimensionale si puo' assorbire `2*pi*t` in una scala globale di Kz, quindi di frequenza a velocita' fissata. Per esempio t=1 renderebbe f=12,500 Hz nel kernel stampato equivalente a f=78,539.8163397 Hz nel nostro kernel. Questo e' un'identita' condizionale, **non** la frequenza che gli autori avrebbero realmente usato e non una proposta di nuova variante. Se t cambia con i campioni, in generale la modifica non e' assorbibile in un'unica frequenza o traslazione della quota.

## Confronto esatto con la nostra implementazione

`03_codice/cheope_calibrazione/inversione_pubblica/tomography.py:15` costruisce una matrice campioni per quote con `exp(i*Kz*z)`. `capella_finale/inversion.py:107` applica la SVD; in `raw_pinv`, i valori singolari sono invertiti solo se `s > 1e-12*s_max`. Questo e' un pseudoinverso **numericamente troncato**, non un troncamento ricavato dal paper. Il ramo ridge usa invece `s/(s^2+alpha^2)`, con `alpha=.01*s_max`, nostra scelta diagnostica esplicita.

`capella_finale/inversion.py:405` verifica `Y=shift_range+i*shift_azimuth`, con segni conservati. Il ramo raw non toglie la media temporale; i rami demean applicano P sia ad A sia a Y. Non e' stata trovata una prescrizione di P nelle fonti qui controllate, quindi questi ultimi non vanno chiamati letterali. Il modulo viene preso soltanto sul risultato complesso per il confronto delle mappe.

Anche l'impacchettamento complesso resta un'assunzione: dichiarare Y complesso in Eq.21 non basta a specificare asse reale, asse immaginario e fase di riferimento. Un cambio globale di segno di Y cambia solo la fase globale di h; coniugare soltanto Y o soltanto A, invece, non e' in generale innocuo. Coniugando coerentemente **entrambi**, il pseudoinverso restituisce il coniugato di h e ne preserva il modulo. Le due convenzioni PFA gia' testate non costituiscono automaticamente una copertura di tutte queste convenzioni acustiche.

## Migliore obiezione dalla parte degli autori

Un ingegnere puo' obiettare: avete eseguito un vostro pseudoinverso troncato, con un esponente interpretato e un vostro impacchettamento degli spostamenti; noi potremmo aver usato una focalizzazione Fourier/matched-filter con coordinate, pesi o normalizzazioni diverse. Quindi un vostro esito negativo non prova che il nostro programma produrrebbe lo stesso risultato sui nostri dati.

L'obiezione regge contro la pretesa di **replica numericamente identica** e contro un'impossibilita' universale dedotta da questa sola prova. Non dimostra che le immagini degli autori localizzino cavita': per questo resta necessario il collegamento fisico e una verifica predittiva indipendente. L'ambiguita' non deve ne' essere occultata da noi ne' diventare una giustificazione illimitata a posteriori di qualsiasi immagine.

Per decidere l'equivalenza numerica basterebbe un piccolo esempio degli autori con Y complesso, campioni Kz e z, significato/unita' di t, definizione operativa di dagger e h complesso prima del modulo, piu' tutti i pesi/pretrattamenti. Si confrontano cosi' numeri, non somiglianze visive. Questa nota **non avvia** ulteriori varianti o ricerche di parametri.

## Integrita' e portata

SHA256 ricontrollati durante questa lettura:

```text
paper_2022_pagina_MDPI.txt
f5b83096ec4d687cb04b07d27099486078c7432770ed8956f3a11f795de3064b
conferenza_spoleto_2026-07-27_GIZA_punta_iceberg.md
42897c42f40e60c4a78825cffa8e81db5df4cd81a6ceb84447c8a06fa66346ba
EPUB originale Khnum-Khufu
b7bf40b12e3ec036d0562659ea61d461cd565fbfa316d41ac2d9aafb85299b2a
capella_finale/inversion.py
410e0dff57d4ae6207e8139189eebf44ebc42f86bbeb95d2f862c0ed93468052
inversione_pubblica/tomography.py
01d6886a84382f18e92114530786ae9331ff6f7f6459f57037150459f1ae5ec8
```

Ricalcolo dell'esempio 2 per 2 e del fattore `2*pi*12500` eseguito con NumPy nel venv del progetto, con due thread. Nessuna matrice o immagine reale e' stata aperta per questo controllo. Le conclusioni di assenza di definizione sono limitate al testo delle fonti specificate, non a ogni possibile comunicazione pubblica o privata degli autori.
