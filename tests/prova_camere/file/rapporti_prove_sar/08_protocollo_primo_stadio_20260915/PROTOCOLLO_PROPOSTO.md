# Ultimo controllo del primo stadio: proposta da approvare

15 settembre 2026. Nessuna nuova simulazione scientifica o intensita' SAR
letta per preparare questo documento. Sono stati consultati codice, metadata,
protocolli e risultati storici: non e' una ricerca integralmente cieca.
La presente impronta identifica una PROPOSTA, non un sigillo di esecuzione.

## La domanda e il limite

Vogliamo sapere se il misuratore ereditato distingue una scena con moto
prescritto da scene ferme dello stesso modello, anche dopo aver diviso la
banda range. Non cerchiamo camere, profondita', pozzi o figure somiglianti.
Un risultato favorevole sarebbe sensibilita' sintetica condizionale, non
validazione fisica della piramide o replica del programma Biondi-Malanga.

Questo e' un nuovo controllo del primo stadio, separato dai cubi pinv il cui
valore probatorio e' stato ritirato. I protocolli precedenti restano intatti.
Non ripristina le 25 traslazioni come negativi geologicamente certificati.

## Che cosa resta fermo

La specifica numerica e' `SPECIFICA_PROPOSTA.json`. Due geometrie dai metadata
0916/1004 gia' presenti; 513 look rettangolari di durata T/2, 512 coppie
adiacenti, segno spettrale -1 ereditato dal 12 settembre. Non si cerca il
segno piu' favorevole. La convenzione resta condizionale, non certificata
da questo controllo come segno fisico del prodotto del fornitore.

Un solo misuratore: `capella_integrazione/correlation.py:estimate_batch`,
Hann spaziale, interpolazione parabolica, patch 96x16 pixel, lag +/-4.
Non e' l'A2 a passo 1/256 usato in B1. Nessun cambio di tracker dopo l'esito.
L'ingresso e' abs(look complesso), non abs(look)^2 o parte reale. Il risultato
e' uno shift di ALLINEAMENTO, negato prima della conversione:
d = -shift_pixel * [spacing_azimuth, spacing_range]. Gli shift firmati
costruiscono Y = spostamento range + i*spostamento azimuth,
in metri del piano immagine, NON automaticamente metri di moto della roccia.

ROI sintetica 224x48 pixel; centri (64,112,160)x(16,24,32): nove patch,
con la stessa sovrapposizione ereditata. FFT range di 256 bin, FFT azimuth
dimensionata sui metadata. Non e' la ROI terrestre del Big Void o delle camere.

## Scene e moto prima della formazione immagini

Un solo modello locale multiriflettore, completamente specificato nel JSON:
256 punti fermi con coordinate uniformi in +/-12 m nei due assi e nove punti
potenzialmente mobili sulla griglia metrica {-2,0,2}x{-2,0,2} m, con piccolo
jitter fuori griglia. Il jitter e' uniforme nei limiti del JSON, indipendente
per asse e riflettore. Fasi dei coefficienti uniformi indipendenti. Potenza
nominale complessiva ferma = 1, mobile = 1. La posizione approssimata dei punti
mobili e' assegnata: condizione favorevole di metrologia, non ricerca cieca.
Non chiamiamo questo catalogo una rappresentazione verificata dello speckle
o della popolazione di riflettori di Giza.

Rumore complesso circolare gaussiano a 20 dB NOMINALI rispetto alla somma
delle potenze dei coefficienti. E' uno scenario scelto, non SNR misurato a
Giza e non SNR garantito nelle due immagini. Il rumore del medesimo bin resta
identico nei look sovrapposti; fra acquisizioni ha seed distinto. Catalogo
metrico e fase dell'oscillazione sono condivisi nelle due geometrie locali:
non si pretende di simulare un unico vettore terrestre georegistrato.

Quattro condizioni: ampiezze LOS 1/5 mm, frequenze 0.031/0.227 Hz. Tutti i
punti mobili condividono u(t)=a*sin(2*pi*f*t+phi); nello statico a=0.
La fase iniziale phi e' uniforme in (-pi,pi), indipendente fra pacchetti e
condivisa fra le due date e le quattro condizioni dello stesso pacchetto.
Questi numeri NON vengono dalle vibrazioni dichiarate nelle conferenze.
La condizione lenta copre circa mezzo ciclo: non ne promettiamo la stima
cieca della frequenza, ne' la distinguiamo da un trend sulla sola forma.

Il moto entra nella fase del segnale prima delle IFFT: -4*pi*f_eff*u(t)/c,
nel forward PFA dichiarato in `capella_punto/point_model.py`. Il misuratore
non riceve u, a, f, phi, catalogo o una risposta statica esatta da sottrarre.
Non si generano dati mediante l'inversa tomografica o traslando PNG.

Nuovi seed non bastano a certificare la fisica del forward. Prima del
sigillo occorre un controllo indipendente della costruzione della fase
da distanze di propagazione; un secondo calcolo della stessa IFFT controlla
soltanto il software. Se manca un forward indipendente completo, il limite
deve restare esplicito: test condizionale del modello PFA, non verifica
fisica indipendente end-to-end su dati grezzi del fornitore.

## Due bande, senza indipendenza inventata

Si divide il supporto processato nell'asse range PFA q_r, non la ROI spaziale:
q_r<0 e q_r>=0, DC solo nel secondo gruppo, nessuna guardia, maschere binarie
disgiunte su segnale E rumore. q_r = sign*fftfreq(Nrange, spacing_range).
Supporto comune: abs(q_r)<=B_range/c. Non sono due RF costanti per ogni tempo
PFA: conservare anche tempi effettivi e frequenze RF campionate nei due gruppi.

Prima di misurare: verificare disgiunzione, numero di bin, supporto completo
e identita' complessa immagine_completa = immagine_bassa + immagine_alta.
Controllo diretto contro streaming a errore relativo L2 <=1e-7, con casi zero
trattati separatamente e non divisi per zero. Conservare PSF e risoluzione
ottenute su fixture note: dimezzare la banda non conserva la stessa PSF.
Non si assume che le due Y siano uguali o statisticamente indipendenti.

Il codice attuale non contiene questa divisione: `range_support_fraction`
restringe un intervallo centrale, NON realizza due semibande disgiunte.
L'estensione va implementata in un modulo separato, senza modificare B1.

## Statistica senza camere e senza 512 campioni indipendenti

Per ciascuna patch si sottrae la sola media temporale a Y_bassa e Y_alta.
rho = sum(Y_bassa_c * conj(Y_alta_c)) / sqrt(sum(abs(Y_bassa_c)^2)*sum(abs(Y_alta_c)^2)).
S_data = media dei nove abs(rho)^2. Nessun fit di frequenza, scan di lag,
selezione di patch o cancellazione del trend lineare. Le ampiezze e frequenze
iniettate vengono usate dal valutatore per etichettare gli esiti, non nel fit.

Una serie costante/quasi costante contribuisce zero ed e' segnalata, senza
eliminare la patch dal denominatore. Tolleranza relativa nel JSON, dopo
scalatura numerica sicura. Nonfiniti: incidente tecnico, non imputazione.
Saturazioni e qualita' restano registrate; nessuna esclusione retroattiva.
Una patch costante non dimostra che l'immagine o il rumore siano identici.

L'unita' statistica e' un nuovo PACCHETTO di scena, con tutte le patch, bande
e le due geometrie; non il pixel, il look o la data. Non si assumono
indipendenti le patch sovrapposte o i 512 shift.

## Calibrazione, verifica e numeri da pubblicare comunque

Ruoli distinti, base_seed 2026091501. Prima del sigillo salvare cataloghi
espliciti e seed, con derivazione SHA-256 da base/ruolo/id/stream/data per
il rumore; catalogo e fase condivisi non includono data nella derivazione.
Le estrazioni devono avere algoritmo RNG e ordine dichiarati nell'ambiente.

- 99 pacchetti statici di calibrazione, id 1000..1098. Soglia per data =
  MASSIMO dei 99 S, superamento strettamente maggiore. Salvare valori e
  impronta delle soglie prima della validazione, senza aggiustarle dopo.
- 59 nuovi pacchetti statici, id 2000..2058. Falso allarme di pacchetto se
  ALMENO UNA data supera la propria soglia. Requisito: al massimo 1/59.
- 40 nuovi pacchetti positivi, id 3000..3039, ciascuno valutato nelle quattro
  condizioni a/f. Catalogo e rumore condivisi fra condizioni dello stesso
  pacchetto: non sono 160 scene statisticamente indipendenti.
- Successo positivo globale di un pacchetto solo se TUTTE e quattro le
  condizioni superano la soglia su ENTRAMBE le date. Requisito: >=30/40.
  Pubblicare anche tutti gli esiti parziali, senza promuoverli al globale.

Totale: 198 identita' indipendenti di scena, 318 valutazioni-pacchetto,
636 casi orbitali, due bande ciascuno, 651264 confronti di immagini e
5861376 confronti di patch. Non sono milioni di repliche indipendenti.

Il massimo di 99 nulli equivale a rango Monte Carlo minimo 1/100 PER DATA,
solo sotto scambiabilita' con quel modello nullo. Per almeno una delle due
date, il limite marginale per unione e' 2/100, senza ipotizzare indipendenza.
Non e' FPR reale certificato di 1% o 2%.
1/59 ha limite superiore binomiale esatto unilaterale 95% circa 7.79%;
30/40 ha limite inferiore circa 61.29%. Sono criteri ingegneristici di
fattibilita', non garanzia di sensibilita' 80-95% o prova di moto a Giza.
Le dipendenze interne al pacchetto sono conservate; gli intervalli riguardano
eventi globali di pacchetto, non una moltiplicazione di probabilita' per data.

## Arresto e passaggio ai dati veri

Se controlli software, disponibilita' delle serie, falsi allarmi o potenza
globale non passano, questo gate non e' qualificato nell'intero insieme
provato. Riportare i regimi eventualmente sensibili; non alzare ampiezze,
cambiare frequenze o abbassare soglie per salvarne l'esito. Nessuna prova
di impossibilita' universale e nessuna cavita' dichiarata assente.

Il limite di calcolo e' quattro ore per il batch approvato. Runtime ignoto:
prima si misura il costo su fixture software diverse dai casi scientifici.
Se non entra nel budget, fermarsi prima del batch e comunicare la stima.
Se un batch avviato supera il limite, salvare checkpoint e dichiarare
arresto TECNICO, non fallimento scientifico; nessuna riduzione postuma di N.
Massimo quattro processi, un thread numerico ciascuno, 15 GiB di riserva
sia sulla RAM sia sul filesystem host C:, massimo 5 GiB di nuovi file.
Niente stack raster, download SAR, cancellazioni o compattazioni.

Anche se il controllo sintetico passa, la FASE REALE NON PARTE AUTOMATICAMENTE.
Servono prima raccordo con il taper spaziale full-range ereditato (assente
nel B1 locale), verifica delle assunzioni di scena/SNR, trattamento dei
disturbi comuni e supporto spaziale fissato senza leggere le nuove Y.
Una calibrazione su nove patch non vale per il massimo scelto fra migliaia.
Occorre un blocco geometrico prefissato o calibrare l'aggregato effettivo.
Se la rappresentativita' non e' dimostrabile, il confronto reale puo' essere
solo esplorativo, non test certificato di vibrazione o rumore puro.

Resta poi un ostacolo distinto: collegare il moto misurato alle profondita'
attraverso un modello fisico verificato. Nessun successo di questo protocollo
dimostra camere, pozzi a 648 m o equivalenza con il software degli autori.

## Consegna e preregistrazione

Questo documento precede i nuovi risultati, ma non autorizza l'esecuzione.
Dopo la revisione dell'utente: implementazione isolata, test e revisione
indipendente, benchmark, manifest di codice/ambiente/cataloghi/metadata e
sigillo SHA-256 prima di qualunque caso di calibrazione o verifica.
Calibrazione, casi completi, incidenti, esiti parziali e globali vanno
conservati senza sovrascritture. Hash/orari locali non sono marca temporale
esterna. Il semplice preflight attuale legge solo metadata e file leggeri.

Fonti di progetto: `07_riscontro_codex_20260914/RETTIFICA_E_LIMITI.md`,
`06_audit_claude_20260914/PROPOSTA_ESPERIMENTO.md`, codice e relazione B1.
Il precedente sperimentale sulle vibrazioni superficiali, non sulle cavita',
e' [Vattulainen et al. 2026](https://doi.org/10.1109/ACCESS.2026.3652346).
