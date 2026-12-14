# Fourier, tempo e distanza nel ragionamento di Spoleto

## Perimetro e lettura favorevole

Questa nota verifica soltanto il ragionamento esposto oralmente da Malanga.
Non usa gli esiti dei nostri esperimenti SAR per attribuirgli un algoritmo che
non ha specificato. Non contesta penetrazione elettromagnetica, PRF o la
possibilita generale di ricostruire un interno da vibrazioni superficiali.

Fonte letta: `01_loro/conferenza_spoleto_2026-07-27_GIZA_punta_iceberg.md`,
trascrizione automatica, con possibili errori. Le formule delle due slide sono
state riportate dall'agente principale dopo l'esame degli screenshot: qui non
si dichiara una nuova verifica visiva indipendente degli screenshot.

Il discorso passa dalla vibrazione osservata alla separazione dei suoi
componenti tramite Fourier (02:17:24-02:19:25, righe 837-846); sostituisce poi
tempo con spazio/velocita, assumendo 4000 m/s nel granito, per identificare
l'origine della vibrazione e selezionare un punto a 30 m (02:21:16-02:22:09,
righe 855-859). A 02:24:59-02:25:26, righe 871-873, attribuisce alla separazione
la conoscenza dell'origine spaziale e temporale dei componenti.

Accettiamo il caso migliore: spostamento superficiale misurato perfettamente,
mezzo omogeneo, lineare, non dispersivo, una sola velocita c=4000 m/s nota
esattamente e nessun rumore. Questo valore e un'ipotesi della verifica, non una
nostra determinazione della velocita effettiva nella piramide.

## Cosa permette davvero la sostituzione

La coppia mostrata nella seconda slide e:

```text
X(f) = integral x(t) exp(-i 2 pi f t) dt
x(t) = integral X(f) exp(+i 2 pi f t) df
```

E una coppia Fourier valida. L'inversa ricostruisce la stessa traccia x(t);
non produce automaticamente tracce separate delle particelle interne.
Frequenza e particella non sono sinonimi: una particella puo partecipare a piu
modi, mentre uno stesso modo coinvolge molte particelle.

Definendo q(r)=x(r/c), la sostituzione r=ct e matematicamente lecita:

```text
Q(kappa) = integral q(r) exp(-i 2 pi kappa r) dr
X(f) = Q(f/c)/c
q(r) = integral X(f) exp(+i 2 pi f r/c) df = x(r/c).
```

Il fattore 1/c deriva da dt=dr/c; kappa=f/c si misura in cicli per metro.
Questa identita da sola cambia la coordinata della traccia: non dimostra che
q(r) sia una distribuzione di sorgenti, cavita o particelle a distanza r.

La sostituzione consente una localizzazione quando t e un **ritardo di
propagazione identificato**, non semplicemente l'istante dell'orologio di
acquisizione. Nel modello favorevole di un cammino diretto:

```text
y(t) = a_R s(t - tau),       tau = R/c
Y(f)/S(f) = a_R exp(-i 2 pi f tau).
```

Se la sorgente e il suo riferimento temporale sono noti, le frequenze utili
sono presenti e la fase puo essere disambiguata, il ritardo si puo stimare
dalla traccia o dalla pendenza della fase. L'inversa della risposta di
trasferimento idealmente fornisce un impulso ritardato. Questo e un impiego
corretto di Fourier per misurare un cammino, non la negazione dell'imaging
acustico. Per un'eco con sorgente e ricevitore coincidenti il cammino e invece
di andata e ritorno: tau=2R/c. Un solo R non fornisce ancora una posizione 3D
unica, senza vincoli direzionali o altri dati.

## Controesempio esatto, con sorgenti causali

Ipotesi limitate: un solo canale, propagazione scalare 1D a guadagno unitario,
mezzo omogeneo, sorgente e istante di emissione ignoti. Non e un modello
completo della piramide e non pretende di escludere un sistema multicanale.

Poniamo g(u)=u exp(-u) per u>=0 e g(u)=0 altrimenti. Vogliamo la medesima
registrazione y(t)=g(t-1) in due configurazioni:

| Distanza R | Ritardo R/c | Istante di emissione t0 | Arrivo t0+R/c |
|---|---|---|---|
| 30 m | 0.0075 s | 0.9925 s | 1 s |
| 648 m | 0.162 s | 0.838 s | 1 s |

In entrambi i casi s_R(t)=g(t-t0) e una sorgente causale. Per **ogni** t:

```text
y_R(t) = s_R(t-R/c) = g(t-t0-R/c) = g(t-1).
```

Non coincidono soltanto alcuni picchi o il modulo: coincidono l'intera traccia
e l'intero spettro complesso. Infatti, con G(f)=1/(1+i 2 pi f)^2:

```text
Y_R(f) = G(f) exp(-i 2 pi f t0) exp(-i 2 pi f R/c)
       = G(f) exp(-i 2 pi f).
```

Nessuna Fourier o inversa applicata soltanto a questa stessa registrazione
puo distinguere le due configurazioni. Anche un guadagno geometrico noto a_R
non basta se l'ampiezza della sorgente resta libera: basta sostituire la
sorgente con g(t-t0)/a_R. Qui non si suppone che le sorgenti reali abbiano
questa forma; un solo esempio ammesso dalle ipotesi dimostra che queste
ipotesi non garantiscono una soluzione unica.

Test ripetibile, senza dati SAR o dipendenze esterne:
`03_codice/cheope_calibrazione/lettura_malanga_spoleto/test_tempo_distanza.py`.
Controlla identita dei tempi con frazioni esatte, tracce numeriche, spettro
complesso analitico, Jacobiano e recupero del ritardo quando la sorgente e
nota. La prova algebrica sopra vale per tutti i tempi, non soltanto per i
campioni del test.

Esecuzione del 2026-09-05: 5 test superati. Errore assoluto massimo sulle
tracce campionate 1.1102230246251565e-16, sugli spettri analitici campionati
3.469446951953614e-17; entrambi sono arrotondamenti numerici della stessa
identita esatta, non errori di un modello SAR.

## Polarizzazione e obiezione migliore

A 02:58:07-02:58:18, righe 1010-1011, Malanga spiega la polarizzazione come
selezione dei pixel che si muovono lungo X, Y o a 45 gradi. E una prescrizione
qualitativa effettivamente presente: non va descritta come totalmente assente,
ne confusa qui con la sola polarizzazione elettromagnetica del radar.

Una selezione direzionale puo separare contributi o ridurre interferenze.
Tuttavia nel controesempio i due segnali possono avere la stessa direzione
vettoriale fissa: qualunque identica proiezione o selezione X/Y/45 gradi
produce ancora gli stessi dati. Se due componenti sono gia note, quella a
45 gradi e una loro combinazione, non un terzo canale indipendente. Se invece
si ottengono componenti o posizioni di misura realmente aggiuntive, queste
possono aumentare l'informazione e vanno incluse nell'operatore fisico.

La migliore obiezione e che il lavoro reale usi molte posizioni superficiali,
componenti direzionali e un modello di propagazione, non la singola traccia
del controesempio. Sarebbe un'obiezione valida contro una pretesa impossibilita
generale, che qui NON viene fatta. Con una sorgente comune e registrazioni
sincronizzate, per esempio, le differenze di tempo tra ricevitori possono
eliminare l'istante ignoto di emissione. Anche un sistema modale noto puo
essere osservabile da un solo canale in condizioni opportune; nodi e modi
indistinguibili devono essere verificati, non presunti.

Resta pero da dimostrare, per lo schema effettivamente spiegato, come i dati
individuino quei ritardi o quei modi e come questi determinino la geometria.
Il semplice accoppiamento tra tutte le particelle non implica che ogni loro
movimento sia recuperabile univocamente da una particella osservata.
Le formule generiche delle slide, la sostituzione t=r/c e la selezione
direzionale, prese da sole, non forniscono tale dimostrazione.

**Conclusione circoscritta:** Fourier e conversione ritardo-distanza sono
strumenti validi. Nel ragionamento presentato manca il passaggio che identifica
il tempo della trasformata con un ritardo di propagazione attribuibile a una
specifica sorgente interna. Non e una prova che ogni algoritmo ulteriore degli
autori sia impossibile; e un difetto sufficiente a impedire che questa
spiegazione, da sola, giustifichi le localizzazioni dichiarate.
