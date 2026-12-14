# Chi altro ha provato a replicare Biondi-Malanga (ricerca del 23/9/2026)

Letto: README e documenti di risultato dei repository, codice di Pastore. NON letti: i preprint completi, il
report di Pastore su ResearchGate (non accessibile), il repository di Pomposi (non trovato).

| Chi | Cosa | Esito dichiarato | Fonte |
|---|---|---|---|
| Hassanforeman | Ricostruzione da paper e brevetto, dati Umbra/Capella, 6 siti fra cui Cheope (Umbra 7/2/2023) e Vesuvio | Negativo: picco sempre a 2,5-3,9 m su ogni sito, contrasto 2,75-272 cambiando solo n. sotto-aperture, firme riprodotte dal rumore; errata dichiarate | github.com/Hassanforeman/subsurface-sar-tomo, Zenodo 10.5281/zenodo.21065675 |
| teoAmico (ResonarSat, C) | Catena implementata, anche «--patent-exact», Capella Giza 32,9 s | Metodo replicato, risultato no: il tracker non recupera una frequenza iniettata nota; ampiezza minima misurabile centimetrica; asse di profondità da velocità assunta e 22 kHz; paper e brevetto differiscono di un fattore 2 sulla scala. «None of that is evidence that the Giza claim is wrong» | github.com/teoAmico/ResonarSat |
| Jashua Luna (not-JASH) | Reimplementazione GPU | Sui dati pubblici non ottiene gli stessi risultati (riportato da articoli italiani) | github.com/not-JASH/sar-doppler-tomography |
| Pomposi | Valutazione indipendente, aprile 2026, codice pubblico | Negativo (benchmark Giza contro deserto, 240 run) | citato nell'addendum di Pastore |
| Emmanuel Pio Pastore (Univ. Calabria, da profilo ResearchGate) | Audit sul Vesuvio: operatore, controlli esterni (GOTCHA, shaker Umbra 1,08 mm), figura MT contro Troiano, tracce INGV | Nessuna replica del risultato. Sostiene che i test negativi di Pomposi (e controlli sul codice di Luna) non sono equivalenti al metodo pubblicato: nel benchmark di Pomposi mancano stimatore dello spostamento e coppie master-slave. «Exact replication of the Vesuvius SAR result still requires the original COSMO-SkyMed SLC» | github.com/emmanuel6474/biondirepro |
| ejhong («Pillars from Nothing») | Scene sintetiche note + poche reali (Chefren, Sacsayhuaman) | «No field depth reconstruction has been validated»; recupero solo in condizioni favorevoli, falsi allarmi con modello sbagliato | github.com/ejhong/sar |
| DavidAtenciaMondragon | sar_tomo_research | non letto | github.com/DavidAtenciaMondragon/sar_tomo_research |

Sintesi: nessuno ha replicato il risultato (camere, pozzi) dai dati. Tutti hanno lo stesso limite: senza i dati CSG e il
codice di Biondi non si distingue «non c'è niente» da «la nostra catena non funziona». Tre gruppi indipendenti
(noi, Hassanforeman, ResonarSat) concludono che la scala della profondità è una scelta, non una misura.
L'obiezione di Pastore (catene negative non equivalenti) va controllata anche sulla nostra: noi abbiamo coppie di
sotto-aperture, tracking e Y complesso.

## Approfondimento del 23/9 pomeriggio (4 letture + verifiche alla fonte)

- **DavidAtenciaMondragon**: tesi UNICAMP su SAR bistatico da drone, simulazione MATLAB. Nessun legame con Biondi. Escluso.
- **Pomposi**: Simone Pomposi, github.com/simossss/sar-tomography-reproduction, Zenodo 10.5281/zenodo.19574701 (14/4/2026). Umbra Giza 5aa49658 (8/3/2023) e Vesuvio a73184a7 (15/11/2023). Piramide favorita in 0 run su 240.
- **BiondiProtocol** (NUOVO, account creato il 17/9/2026, ultimo caricamento 23/9 02:00 UTC, anonimo, scritto per un certo «Ed»):
  «Biondi-Style» sub-aperture tomography su Cheope con Capella SLC CAPELLA_C03_SP_SLC_HH_20210421192008_20210421192009
  (3030x4565; NON trovata nel catalogo aperto Capella attuale, cartelle 2021/4/20 e 4/21). K=50 coppie, B_shift 88,42 Hz,
  32x32 phase correlation upsample 100, sottrazione del disturbo comune con due archi laterali (q_arc = Y - G_arc),
  finestre W=25, selezione a ellisse armonica, fit a due componenti reali. **λ_eff = 0,2406 m tarata sulla camera di
  Campbell** («calibrated from the Campbell control»); fetta a -11 m «near the KC-height region». Dichiarano un
  «residual depth mismatch» non spiegato. «A calibration anchor is not an independent validation.» Testi in biondiprotocol/.
- **Brevetto**: v = 6600 m/s verificato sull'immagine della formula (brevetto_formule_6600.png). Il «3000 m/s» di
  Hassanforeman (FIVE_SITE §5) è un suo errore.
- **Commento YouTube attribuito a Biondi** (28/7/2026, identità non verificata, riportato da Hassanforeman):
  coregistratore «DORIS or GeFolki», «Double precision», «Hamming window».
- **Controllo positivo vibrante**: Rollo, Vattulainen, Ilioudis, Milillo, Clemente, IEEE TechDefense 2024
  (strathprints 90731): Umbra Glasgow 14/3/2024, shaker 2 Hz, 1,08 mm, 49 sotto-aperture da 0,25 s. Dati non pubblici.
- **Trappole**: somma cumulata (NON nella nostra catena, verificato); segno di Y (noi abbiamo provato due convenzioni);
  specchiatura in range dei CPHD Capella (da controllare se tocca le nostre georeferenze); profondità non ambigua
  2πN/Kz_max (da controllare sulla nostra griglia); seconda armonica che raddoppia la profondità.
