# Fourier diretto sui dati reali: esito del confronto

13 settembre 2026. Sei elaborazioni completate, senza scegliere una data o
una frequenza dopo i risultati. Questo esperimento sostituisce davvero la
pseudoinversa con una somma di Fourier non uniforme. Non e un nuovo nome per
la vecchia inversa e non presume che il nostro software sia migliore.

**Non abbiamo ottenuto un riconoscimento delle cavita. Abbiamo ottenuto un
contrasto medio favorevole e ripetibile nel primario, ma non la firma di forma
prefissata sulle due date. Non e dimostrata l'equivalenza col software degli
autori, non sono dimostrati i pozzi a 648 m e non si produce un 3D di vuoti.**

## Che cosa e stato fatto

Stesso tracking esteso delle acquisizioni 4 ottobre e 16 settembre 2024,
stessi parametri radar ereditati e stesse geometrie Petrie. Nessun download,
nessun nuovo tracking o regolarizzatore. Tre rami, tutti pubblicati:

| Ramo | Frequenza Hz | Geometria | Trattamento delle osservazioni |
| --- | ---: | --- | --- |
| Primario | 10511.205190671428 | los_perpendicular_baseline_norm | raw |
| Diagnostico | 6250 | slant_plane_elevation | demean |
| Incrocio | 6250 | slant_plane_elevation | raw |

In tutti i casi si calcola `h(z,p) = sum_i exp(-i Kz_i z) (P Y)_i,p / 512`.
Il modulo viene preso dopo la somma complessa, non prima. Quota da -80 a
140 m rispetto al riferimento inverso, passo 0.25 m; offset Petrie -24 m,
HAE condizionale 75 m, segno -1, velocita ereditata 6000 m/s. I nomi storici
dei file con `pinv` indicano solo da quale ramo provengono i parametri.

Il protocollo JSON e stato sigillato alle **14:12:59.669212 UTC**, prima
del calcolo dei nuovi esiti, con SHA-256:

`585d1bbe0fd7feebb5108b94ef31e3512388391789f166067c33e9e6e1a83f11`

Il registro inizia alle 14:13:17.818492 UTC. Tutte e sei le risposte a punti
artificiali sono state salvate prima di aprire la prima Y reale, alle
14:13:18.293797 UTC. I sei casi sono conclusi alle 14:13:24.690648 UTC,
compresa la riverifica di input, geometrie e codice.

Si conoscevano gia questi dati e i risultati storici: non si presenta questo
confronto come un holdout interamente nuovo. Sono congelati prima dei nuovi
risultati il confronto, gli indici, le sezioni, le maschere e i criteri.

## Risultati reali, compresa la parte favorevole

R e il rapporto fra modulo medio nell'anello e nel nucleo. R>1 e soltanto
la direzione di contrasto prevista, non una soglia fisica di rilevamento.
GG e Grande Galleria; SC indica i supporti dichiarati della Sotterranea.

| Ramo | Data | R GG | R SC | Asse GG massimo | T SC |
| --- | --- | ---: | ---: | ---: | ---: |
| Primario raw | 04/10 | 1.122502 | 1.154124 | 145 gradi | -0.134307 |
| Primario raw | 16/09 | 1.020489 | 1.326564 | 90 gradi | -0.631452 |
| Diagnostico demean | 04/10 | 1.029503 | 0.700719 | 125 gradi | -0.683703 |
| Diagnostico demean | 16/09 | 1.278611 | 1.088551 | 165 gradi | -0.772365 |
| Incrocio raw6250 | 04/10 | 1.182322 | 0.975514 | 160 gradi | -0.873390 |
| Incrocio raw6250 | 16/09 | 1.124916 | 0.716209 | 155 gradi | -0.058848 |

**Il primario conserva R>1 per entrambi i bersagli su entrambe le date.**
Questo risultato favorevole non va cancellato perche gli altri test non
passano. Per GG il contrasto medio ha la direzione prevista in tutti i rami
su entrambe le date. Non sappiamo ancora attribuirlo fisicamente alle cavita.

Il controllo GG confronta 36 orientamenti del profilo gaussiano campionato,
con il medesimo fondo quadratico e senza cambiare centro o larghezze. L'asse
Petrie e 153.7222491869469 gradi: tutti i massimi devono stare entro 5 gradi
su entrambe le date nello stesso ramo. Nessun ramo soddisfa questa regola.
L'incrocio si allinea solo il 16 settembre; i 160 gradi del 4 ottobre distano
6.2777508130531 gradi. Non si allarga il margine dopo averlo visto.

Per SC tutti i minimi dei tre contrasti orientali sono negativi. Non significa
che ogni parete abbia un contrasto negativo, ma che la firma richiesta non
e comune a tutti e tre i tratti. Si conservano sette centri, 42 occorrenze
e 35 coordinate distinte. Sono campioni correlati, non 35 prove indipendenti;
non si ricava un p-value e non si generalizza alla camera intera.

Gli anelli non sono certificati come pietra piena. Un eventuale vuoto ignoto
puo alterare il riferimento: questo non autorizza a usare un esito negativo
come prova dell'assenza di cavita. Neppure un rapporto favorevole, da solo,
dimostra specificita per l'aria. Le 25 traslazioni non vengono riproposte come
controlli negativi certificati.

## Che cosa rivela la prova a un punto artificiale

Prima dei dati reali si e inserita nel dizionario la colonna
`a0 = exp(i Kz z0)`. Le quote medie dei nuclei, con offset, sono 12.5018418217 m
per GG e -51.8224 m per SC; i nodi provati sono 12.5 e -51.75 m. Si tratta
solo di queste quote medie e degli altri sei indici dichiarati, non di ogni
punto della camera. Nessun rumore o modello indipendente di propagazione.

Nel primario raw il massimo cade sulla quota artificiale corretta per GG e
SC su entrambe le date. Il tratto campionato sopra meta potenza e lungo
1.0 m e non tocca i bordi. **Non e una risoluzione fisica misurata di 1 m:**
generatore e ricostruzione usano lo stesso dizionario; non sono state
interpolate le posizioni esatte degli attraversamenti di meta potenza.

Nel raw6250 slant il massimo cade anch'esso sulla quota corretta, ma la
risposta resta sopra meta potenza su tutti i 220 m della griglia, per
entrambi i bersagli e le date. La larghezza completa e troncata: non si
puo assegnarle un valore esatto. Un massimo formale su una risposta cosi
larga non dimostra separazione delle quote delle camere.

Nel demean6250 slant il massimo dei quattro casi GG/SC finisce a +140 m,
al bordo superiore, non sulla sorgente. Lo spostamento e +127.5 m per la
sorgente GG e +191.75 m per SC. Il guadagno alla sorgente e:

| Data | Guadagno GG | Guadagno SC |
| --- | ---: | ---: |
| 04/10 | 0.0002657582763 | 0.004546629771 |
| 16/09 | 0.0001400881913 | 0.002398731177 |

Il guadagno si controlla con `||P a0||^2 / 512`. La formula equivalente
`1 - |mean(a0)|^2` e riportata separatamente per non nascondere cancellazioni
numeriche. La sorgente a quota inversa zero viene annullata dal demean:
il corrispondente piano Petrie e z=24 m. La banda scura orizzontale nelle
sezioni demean e coerente con questo zero imposto dall'operatore, non e
una camera scoperta. Questi limiti riguardano questo ramo Fourier, non una
confutazione universale di qualunque tecnica radar o inversa.

## Figure e verifiche

L'[atlante completo](figure/SEZIONI_TUTTI_I_RAMi.png) mostra sei coppie di
sezioni, tutte calcolate dai nuovi cubi, senza immagini generate o ritocchi.
La scala P99 della prima data resta uguale nella seconda, per ogni ramo e
bersaglio. Blu significa modulo basso, non aria. Il tratteggio delimita
l'inviluppo proiettato dei punti del supporto nominale, non pareti misurate
o rilevate; nella Sotterranea riguarda soltanto il settore orientale.

La copertura di ogni sonda quantitativa e 100% su entrambe le date. Solo
i rettangoli grafici SC hanno piccole parti esterne alla copertura:
99.7115% coperto il 4 ottobre e 99.4591% il 16 settembre. Sono grigie e non
vengono usate per cambiare supporti o eliminare sonde quantitative.

Sono passati 91 test, di cui 22 sul nuovo codice. Il prodotto complesso e
ricontrollato su nove colonne prefissate e tutte le quote: errore relativo
massimo prima del cast 7.4410254211e-15, contro 2e-6 fissato. L'errore globale
di cast dichiarato dal produttore e al massimo 2.5335821513e-8. Il controllo
su nove colonne non e una certificazione numerica separata di ogni voxel.

L'[audit indipendente](AUDIT_INDIPENDENTE.json) e concluso: **1.336 controlli
superati, nessuna discrepanza**, sui sei casi e su tutte le 48 sorgenti PSF
dichiarate. Ricalcola la somma complessa su nove colonne per ogni caso,
tutte le interpolazioni quantitative, le sezioni, i fit GG tramite QR,
i contrasti SC, i rapporti, i massimi e le componenti PSF a meta potenza.
Errore massimo somma indipendente contro cubo memorizzato 2.58e-8;
curve GG 1.28e-15, coefficienti 3.77e-13 relativi al riferimento indipendente,
T SC 7.77e-16. Tutte le classificazioni concordano, incluse quelle favorevoli.
Il confronto con complex64 include il cast: non ricertifica il prodotto
BLAS precedente al cast o il cast globale da sole nove colonne. La geometria
metrica e quella ereditata gia sottoposta ad audit, non una nuova misura.

## Che cosa resta necessario

Non basta scegliere un algoritmo piu sofisticato o una rappresentazione piu
convincente. Il tracking Y combina due componenti di spostamento in un numero
complesso; non abbiamo validato che tale osservabile segua la legge di fase
del dizionario per una sorgente interna. Questo collegamento non nasce
automaticamente dalla trasformata di Fourier.

Il ramo primario e il solo dei tre che, in questa prova puntuale, separa
numericamente le quote senza i limiti sopra descritti e conserva entrambi
i contrasti medi sulle due date. E un motivo circoscritto per esaminarlo,
non una scoperta. Un prossimo test dovrebbe chiedere se l'anomalia seleziona
la quota nota contro quote alternative, con coordinate E/N fisiche fisse e
copertura verificata. Quel nuovo confronto verticale richiede un criterio
separato prima dei punteggi; qui non e stato eseguito. Le quote alternative
non sarebbero automaticamente zone certificate senza cavita.

Prima di dire che vediamo dentro restano sia la localizzazione ripetibile,
sia la distinzione da risposte non dovute a cavita, sia una validazione del
legame fisico con l'osservazione. Big Void e corridoio nord non sono stati
interrogati. Nessun punto 3D viene etichettato come aria a partire da queste
immagini.
