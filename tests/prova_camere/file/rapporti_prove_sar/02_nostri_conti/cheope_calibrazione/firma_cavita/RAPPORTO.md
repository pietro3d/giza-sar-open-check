# Esito del criterio di deficit interno

Unica quantita' provata: rapporto guscio/box delle MEDIE DEL MODULO |h|. Non e' il reciproco del precedente criterio sulla potenza. Protocollo congelato il 2026-09-05T07:18:05.216537+00:00, prima dei nuovi punteggi.

| Geometria / segno | Re 1004 | Regina 1004 | Punteggio / max controllo 1004 | Re 0916 | Regina 0916 | Punteggio / max controllo 0916 |
|---|---:|---:|---:|---:|---:|---:|
| slant_plane_elevation, sign_plus | 1.1982 | 3.3633 | 1.1982 / 1.5949 | 1.0500 | 2.5775 | 1.0500 / 1.2175 |
| los_perpendicular_baseline_norm, sign_plus | 1.1743 | 1.2219 | 1.1743 / 1.3123 | 0.9881 | 0.9899 | 0.9881 / 1.1856 |
| slant_plane_elevation, sign_minus | 1.1430 | 1.1704 | 1.1430 / 1.4288 | 1.1524 | 0.6754 | 0.6754 / 1.3402 |
| los_perpendicular_baseline_norm, sign_minus | 1.2492 | 1.2602 | 1.2492 / 1.3246 | 1.2271 | 0.9041 | 0.9041 / 1.2630 |

Screening euristico superato in 0 confronti su 8: nessuno.

## Piano non osservabile

P A annulla per costruzione la colonna z=0, riferita al piano HAE condizionale di 75 m. Un deficit che la attraversa non e' una prova di vuoto. Questa diagnostica usa solo coordinate, non ha modificato selezioni, maschere o punteggi. Gli intervalli sotto valgono anche sulla 0916, dove gli offset restano congelati.

| Ramo 1004 | Camera | z box m | z supporto guscio m | Box interseca z=0 | Distanza box da z=0 m |
|---|---|---|---|---|---:|
| slant_plane_elevation, sign_plus | king_chamber | [20.96156, 26.861980000000003] | [12.961559999999999, 34.86198] | False | 20.962 |
| slant_plane_elevation, sign_plus | queen_chamber | [-0.806239999999999, 5.434539999999998] | [-8.806239999999999, 13.434539999999998] | True | 0.000 |
| los_perpendicular_baseline_norm, sign_plus | king_chamber | [12.961559999999999, 18.861980000000003] | [4.961559999999999, 26.861980000000003] | False | 12.962 |
| los_perpendicular_baseline_norm, sign_plus | queen_chamber | [-8.806239999999999, -2.5654600000000016] | [-16.80624, 5.434539999999998] | False | 2.565 |
| slant_plane_elevation, sign_minus | king_chamber | [64.96155999999999, 70.86198] | [56.96155999999999, 78.86198] | False | 64.962 |
| slant_plane_elevation, sign_minus | queen_chamber | [43.19376, 49.43454] | [35.19376, 57.43454] | False | 43.194 |
| los_perpendicular_baseline_norm, sign_minus | king_chamber | [68.96155999999999, 74.86198] | [60.96155999999999, 82.86198] | False | 68.962 |
| los_perpendicular_baseline_norm, sign_minus | queen_chamber | [47.19376, 53.43454] | [39.19376, 61.43454] | False | 47.194 |

Nel JSON sono registrati anche tutti i controlli traslati e la distanza dei campioni effettivi dal piano nullo. I gusci non sono certificati roccia; patch di circa 4 m possono mescolare interno e bordi delle camere, e il passo di campionamento 2 m non rende i campioni indipendenti.

Ogni coppia traslata conserva nella 0916 la PROPRIA selezione della 1004. La soglia 2 e la classifica contro le traduzioni non costituiscono una validazione statistica o fisica. I controlli non sono certificati vuoti e le posizioni note erano gia' state esplorate: non e' un esperimento veramente cieco.

La motivazione nel libro riguarda il modulo di un loro risultato FFT; l'identita' con il nostro h non e' dimostrata. Nessun esito autorizza a equiparare buio a vuoto o segnale forte a roccia. Il paper pubblicato stesso non presenta una distinzione solido/vuoto gia' risolta. Vedere PROTOCOLLO.md e il separato RAPPORTO_FONTI.md.

Tutti i cubi sono quelli preesistenti della strip a 1024 colonne, ancora strumentalmente provvisori rispetto al controllo full-width separato. Nessun filtro, inversione, frequenza aggiuntiva, firma di bordo, holdout o ricerca a 648 m e' stato introdotto in questo test.
