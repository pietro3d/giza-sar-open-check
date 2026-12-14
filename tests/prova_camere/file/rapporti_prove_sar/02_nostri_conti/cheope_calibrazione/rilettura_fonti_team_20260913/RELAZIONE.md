# Rilettura con team: cosa ci era sfuggito

13 settembre 2026. Tre lettori indipendenti su paper, libro e conferenze,
seguiti dal confronto del responsabile con fonti e codice. Nessuna nuova
elaborazione radar, nessun cambiamento dei protocolli o dei risultati.

## La risposta

**La rilettura ha trovato omissioni documentali reali e una rettifica
importante a nostro carico. Non abbiamo pero' trovato una ricetta completa,
univoca e verificata che oggi ci permetta di dichiarare replicate le loro
immagini o localizzate le camere.**

La conclusione scientifica rimane circoscritta: le nostre elaborazioni
non hanno dimostrato una localizzazione affidabile delle cavita'. Non sono
una confutazione numericamente equivalente dell'intero metodo degli autori.
Il nuovo audit cambia la lista delle pendenze, non retroattivamente i dati.

## Le correzioni che contano

1. **Il modo di costruire il segnale complesso non e' soltanto nostro.**
   L'articolo Biondi 2019, Remote Sensing 11,766, sezione 4 pagina 9,
   riferimento [49] del Cheope, assegna lo spostamento range alla componente
   reale e quello azimuth all'immaginaria. E' la convenzione del nostro
   `Y=range+i*azimuth`. La precedente attribuzione esclusiva a noi era
   troppo forte. Il responsabile ha verificato direttamente il PDF.

2. **Alcuni parametri e passaggi sono pubblicati nei riferimenti citati.**
   Gli articoli su navi e diga descrivono punti stabili/ad alta energia,
   soglie, correzione degli offset iniziali, correlazione subpixel e
   interpolazione. Il nostro tracker attuale non applica tutte queste
   selezioni e correzioni, e usa una sua configurazione Hann/parabolica.
   Questa e' una differenza concreta, non soltanto il limite generico
   di non possedere il loro programma. Le configurazioni cambiano fra
   gli esperimenti e talvolta testo e tabelle discordano: non possiamo
   importare una soglia da Mosul a Giza senza dichiarare e motivare la scelta.

3. **Il QR del libro portava a una figura persa nella copia EPUB.**
   Recuperato dall'editore lo spettro 32A, sostituito nell'EPUB da una
   figura duplicata. E' una simulazione acustica k-wave dello Zed, non
   una misura radar. L'asse e' `Frequenza incidente (pixel)`, non Hz:
   recuperiamo una figura e un collegamento banda-risposta, non il valore
   numerico da assegnare al nostro kernel.

4. **Loro descrivono anche proiezioni e contributi fuori piano.**
   Il libro indica doppia riflessione nella specifica Figura 44(c);
   Spoleto 02:26-02:32 parla di impronte degli oggetti davanti e dietro
   la sezione. Il riferimento sui vulcani specifica DFT e geocodifica 3D.
   Questo impedisce di trattare automaticamente ogni loro immagine come
   una sezione metrica diretta del nostro volume. Non risolve da solo
   il problema: richiede un operatore geometrico riproducibile.

La distinzione fra PDF preliminare e finale, il modulo preso dopo
l'inversione, la differenza pinv/Fourier e il piano nullo del demean erano
gia' presenti nell'audit del 5 settembre. Non vengono presentati come
scoperte nuove. I rinvii metodologici approfonditi e il recupero del QR
rendono questa rilettura piu' completa e correggono punti precisi.

## Che cosa rimane irrisolto

La Fourier non e' l'operazione che abbiamo dimenticato: il codice attuale
contiene una vera somma Fourier sul segnale complesso e il nuovo controllo
algebrico la confronta con la DFT. Restano da ricondurre a una specifica
unica il pretrattamento del segnale, i tempi e le finestre, la scelta delle
frequenze, il `2*pi*t` dell'esponente stampato e le trasformazioni metriche.

Gli articoli citati descrivono confronti con sismometri INGV sul Vesuvio
e altri controlli: non e' corretto dire che non esistano tentativi di
validazione. Questo audit non ha ricalcolato quei confronti dai segnali
originali. Non certifica quindi la loro correttezza e non li trasferisce
automaticamente alla localizzazione delle camere di Giza.

La verifica di forma e posizione di un bersaglio noto rimane una domanda
sensata, ma i nostri rapporti fra medie e le nostre geometrie non sono
automaticamente il criterio interpretativo usato dagli autori. Nei loro
stessi materiali il colore puo' dipendere dal materiale, dalla risposta
vibratoria e dalla rappresentazione. Non e' una misura universale di aria.

**Non abbiamo una replica esatta dimostrata. Non abbiamo validato le
camere con il SAR. Non abbiamo dimostrato o escluso gli otto pozzi a
648 metri.** Nemmeno un futuro successo sui bersagli di Cheope basterebbe
da solo a dimostrare i pozzi di Chefren.

## La strada concreta rimasta

Se si decide una nuova prova, la priorita' non e' aggiungere frequenze o
ritoccare le sezioni finche' appaiono stanze. E' una verifica separata del
primo stadio: ricostruire dalle fonti una variante esplicita di selezione,
correlazione e correzione degli offset; verificarne la risposta a movimenti
noti e a segnali fermi prima di leggere risultati sulle camere. Poi
confrontarla con il tracker attuale, lasciando ferme le altre variabili.

Le soglie e la scelta fra le configurazioni pubblicate richiedono un
protocollo nuovo e motivato, non una sostituzione silenziosa di quello
congelato. Se non resta un insieme di punti utilizzabile, va detto prima
del confronto sulle cavita'. La correzione del frontend potrebbe cambiare
i risultati; non abbiamo una probabilita' di successo misurabile e non
promettiamo che possa risolvere il passaggio dalla superficie alla profondita'.

Un esempio numerico degli autori, anche piccolo, da SLC a spostamenti
complessi e poi a tomogramma con coordinate, resterebbe il modo piu'
diretto per verificare l'equivalenza. Non richiederebbe necessariamente
il codice privato. Nel frattempo esistono dettagli pubblici da utilizzare
meglio: non e' corretto presentare la richiesta di quel codice come
l'unica attivita' possibile.

## La migliore obiezione contro di noi

Un ingegnere dalla loro parte puo' ora obiettare con un riferimento
concreto: *i nostri articoli prescrivono selezione di punti e correzioni;
avete usato un tracker diverso, poi cambiato l'inversa. Il suo insuccesso
non dimostra l'insuccesso del nostro procedimento.*

Questa obiezione **regge** come limite alla nostra pretesa di replica
esatta. Non dimostra che le loro strutture siano reali: un'immagine
convincente richiede comunque coordinate verificabili e controlli che
non dipendano dall'interpretazione dopo aver visto il risultato.

## Documenti e limiti di copertura

- [Paper e riferimenti metodologici](PAPER.md): versioni, equazioni,
  tabelle, validazioni dichiarate e allegati della review non recuperati.
- [Libro e immagini incorporate](LIBRO.md): lettura dei capitoli tecnici,
  inventario delle 94 immagini, note e recupero della Figura 32A.
- [Conferenze e screenshot](CONFERENZE.md): timestamp, parti effettivamente
  lette e distinzione fra trascrizioni, frame e registrazioni non ascoltate.
- [Confronto con il codice](CONFRONTO_CODICE.md): provenienza degli stadi
  e differenze implementative. Revisionato anche dai lettori paper/libro.
- [Recupero dell'allegato](RECUPERO_ALLEGATO_LIBRO.md) e
  [ricalcoli](RICALCOLI.json): provenienza e sei controlli algebrici superati.

Il responsabile ha letto inoltre il testo integrale del riepilogo primario
`identita_scene/fonti/project-khafre-2025_extracted.txt` (7 pagine PDF):
dichiara uso di Capella/Umbra, ricostruzioni e 648 metri, ma non aggiunge
una ricetta numerica in quel testo. Le relative tavole raster e tutte le
gallerie web archiviate non sono state riesaminate integralmente in questo
giro. Non dichiariamo controllato ogni materiale mai pubblicato dagli autori.

Le risposte ai revisori rinviano ad allegati non recuperati per i limiti
di accesso al sito; restano una pendenza reale. Trascrizioni e nomi dei file
non certificano ogni parola dell'audio o la data effettiva dell'evento.
Il registro finale delle impronte e' una verifica di provenienza di questo
audit, non il sigillo di un nuovo esperimento cieco. Big Void e corridoio
nord non sono stati interrogati.
