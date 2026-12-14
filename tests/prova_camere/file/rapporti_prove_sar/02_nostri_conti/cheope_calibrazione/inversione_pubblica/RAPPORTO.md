# Operatore pubblico: audit geometrico e algebrico

Il paper fornisce A e la pseudoinversa. Qui vengono rese eseguibili convenzioni esplicite e confrontate due geometrie, senza elaborare camere.

| Scena | Geometria | f assunto (Hz) | Span Kz (rad/m) | Scala2pi/span (m), non risoluzione misurata | Modi sopra ridge1% |
|---|---|---:|---:|---:|---:|
| 1004 | slant_plane_elevation | 4.32 | 2.86065e-06 | 2196421.210 | 1 |
| 1004 | los_perpendicular_baseline_norm | 4.32 | 0.00220154 | 2853.996 | 2 |
| 1004 | slant_plane_elevation | 432 | 0.000286065 | 21964.212 | 1 |
| 1004 | los_perpendicular_baseline_norm | 432 | 0.220154 | 28.540 | 12 |
| 1004 | slant_plane_elevation | 12500 | 0.00827733 | 759.083 | 3 |
| 1004 | los_perpendicular_baseline_norm | 12500 | 6.3702 | 0.986 | 32 |
| 1004 | slant_plane_elevation | 25000 | 0.0165547 | 379.542 | 3 |
| 1004 | los_perpendicular_baseline_norm | 25000 | 12.7404 | 0.493 | 32 |
| 0916 | slant_plane_elevation | 4.32 | 2.05676e-06 | 3054892.841 | 1 |
| 0916 | los_perpendicular_baseline_norm | 4.32 | 0.00174311 | 3604.576 | 2 |
| 0916 | slant_plane_elevation | 432 | 0.000205676 | 30548.928 | 1 |
| 0916 | los_perpendicular_baseline_norm | 432 | 0.174311 | 36.046 | 10 |
| 0916 | slant_plane_elevation | 12500 | 0.00595128 | 1055.771 | 2 |
| 0916 | los_perpendicular_baseline_norm | 12500 | 5.04373 | 1.246 | 32 |
| 0916 | slant_plane_elevation | 25000 | 0.0119026 | 527.885 | 3 |
| 0916 | los_perpendicular_baseline_norm | 25000 | 10.0875 | 0.623 | 32 |

La differenza fra geometrie non e cosmetica: la norma del baseline perpendicolare alla LOS include l'apertura azimutale, mentre la sensibilita di quota a indici PFA fissi dipende dalla componente fuori dal piano slant.

Il riferimento basato sulla norma puo dare picchi stretti ma repliche lontane. La PSF regolarizzata del ramo geometrico dipende anche dal supporto di quota imposto e non deve essere presentata come risoluzione strumentale.

Per ogni caso AUDIT_OPERATORE.json conserva rango, gradi di liberta, coerenza fra colonne, ambiguita non locali e PSF; geometria_e_psf.npz conserva gli array. La verifica a differenze finite controlla Kz, non la validita acustica.

I centri di apertura sono nominali, solo per l'audit: nel test reale vanno sostituiti dai tempi estratti dal front-end PFA, senza riaccordare Kz con la camera esclusa.

Il JSON include il controllo senza dati a128/256/512 coppie e la risposta Aeff=(Wslave-Wmaster)A con finestre rettangolari lineari. Quest'ultima non e automaticamente l'operatore del pixel tracking, che stima traslazioni di PSF da una correlazione non lineare. Nessuno dei due controlli calibra camere.

Specifiche, correzioni dimensionali dichiarate, API e protocollo di calibrazione limitata: 03_codice/cheope_calibrazione/inversione_pubblica/README.md.
