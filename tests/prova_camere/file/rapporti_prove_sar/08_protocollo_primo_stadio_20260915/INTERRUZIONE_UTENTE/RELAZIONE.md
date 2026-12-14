# Che cosa mostrano i risultati gia' disponibili

Il calcolo e' stato interrotto su richiesta dell'utente. Sono completi
447 casi su 636: 198 di calibrazione, 118 statici
di verifica e 131 con moto.
Non c'e' un esito finale del protocollo completo e nessun caso incompleto
e' stato contato come un fallimento.

## Il risultato pratico

La procedura provata non mostra, finora, un riconoscimento ripetibile dei
movimenti artificiali. Nessuno dei 16
pacchetti positivi completi supera il criterio globale. Nei 59 pacchetti
fermi nuovi ci sono 0 falsi allarmi.
Non basta restare silenziosi sullo statico: occorre riconoscere il moto.

| Ampiezza LOS, mm | Frequenza, Hz | Superamenti 0916 | Superamenti 1004 | Entrambe le date |
|---|---|---|---|---|
| 1 | 0.031 | 0/17 | 0/17 | 0/17 |
| 1 | 0.227 | 0/17 | 0/16 | 0/16 |
| 5 | 0.031 | 2/16 | 0/16 | 0/16 |
| 5 | 0.227 | 0/16 | 0/16 | 0/16 |

Ci sono soltanto due superamenti isolati, a 5 mm e 0.031 Hz, sulla geometria
0916. Non si ripetono sull'altra data e non costituiscono un rilevamento
ripetibile. Le ampiezze e frequenze sono imposte nella simulazione, non misurate
a Giza; il misuratore non riceve i valori veri per rispondere.

Soglie: 0.112571922 e
0.134133557, fissate come massimi dei 99 pacchetti
di calibrazione per geometria, prima della validazione. Non sono state abbassate.

## Che cosa avrebbe potuto cambiare finendo il calcolo

Il protocollo richiedeva 30 successi globali su 40. Con
16 pacchetti completi gia'
non riusciti, perfino ipotizzando successo per TUTTI gli altri pacchetti si
arriverebbe al massimo a
24/40.
Questo limite aritmetico e' sotto 30: il criterio globale non e' piu'
raggiungibile dai casi mancanti. Non e' una stima dei risultati mancanti,
ne' sostituisce la distribuzione completa che non abbiamo misurato.

Il risultato riguarda questa combinazione di forward sintetico, tracker e
confronto fra bande. Non dimostra che nessun misuratore SAR possa cogliere
vibrazioni, e non e' una replica esatta del software Biondi-Malanga.
Non dichiara il loro metodo impossibile e non dimostra l'assenza di cavita'.

## Dentro e sotto la piramide

Non abbiamo ottenuto una vista verificata dell'interno o del sottosuolo.
Questo controllo usa Fourier per formare le sottoaperture ma non produce
una tomografia, non usa la pseudoinversa problematica e non apre nuovi SLC.
Applicare a questo punto un'inversione in profondita' non darebbe valore
probatorio a eventuali colonne o camere disegnate dal software.

L'obiezione migliore dalla parte di Biondi resta che il suo tracker e i suoi
dati intermedi potrebbero essere diversi, e che il nostro scenario sintetico
non e' la piramide reale. E' un limite reale del confronto: impedisce una
confutazione universale, ma non offre una prova positiva delle camere o dei
pozzi a 648 metri. Per ora non abbiamo una replica verificata che li mostri.

## Controlli e file

Il processo e' stato fermato con SIGINT, senza riscrivere codice, soglie o casi
salvati. `ARRESTO_TECNICO.json` registra KeyboardInterrupt: la causa e' la
richiesta dell'utente, non un errore numerico. I casi interrotti restano tali.

`AUDIT_PARZIALE.json` contiene la verifica separata delle impronte e il
ricalcolo di rho/S dalle Y: 9773 controlli, zero anomalie sui
447 casi. `STATISTICHE_PARZIALI.json` contiene i conteggi.
`CONFRONTO_PARZIALE.png` confronta punteggi, non rappresenta cavita' rilevate.
Hash e orari locali non costituiscono una marca temporale esterna.
