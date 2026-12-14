# Stress test post-hoc

**CONFERMATO - si puo far apparire qualcosa.** Cercando 10,752 varianti downstream e 5,913,600 combinazioni variante/scala, il vincitore della prima acquisizione porta i tre target noti a p nominali `[0.01, 0.01, 0.01]`.

**FALSO - questa e una scoperta.** La camera sotterranea e stata usata per scegliere il vincitore; i p non includono il costo della ricerca. Sono descrittivi e post-hoc.

**CONFERMATO - il vincitore sfrutta liberta patologiche.** Usa pendenza di scala negativa `-1.148 m/bin`, colloca Re al bin `0` e la sotterranea al bin `61` di una FFT a 64 punti ottenuta da 32 misure. Bordo, verso della scala e zero-padding sono stati scelti dopo aver visto le camere.

**FALSO - il vincitore si trasferisce invariato.** Applicato alla seconda acquisizione produce p nominali `[0.16, 0.6, 0.03]`. Almeno un target scompare.

**CONFERMATO - si possono rendere persuasive entrambe le date riaccordandole separatamente.** Il secondo vincitore usa impostazioni e scala differenti e ottiene `[0.01, 0.01, 0.03]` sulla seconda data. Questo e esattamente il comportamento che una validazione deve vietare.

**FALSO - una sola configurazione scelta guardando entrambe le date recupera una replica forte.** L'oracle con accesso a tutti e sei i risultati ottiene p nominali `[[0.03, 0.02, 0.07], [0.14, 0.1, 0.06]]`; la selezione resta non corretta per tentativi multipli e il collo di bottiglia non diventa una rivelazione robusta.

**FALSO - scegliendo legittimamente solo Regina e Re emerge una pipeline completa.** Fra 10,752 vincitori selezionati separatamente sui due train, 0 superano insieme train, holdout e tutti e tre i target della seconda scena alla soglia nominale 0,05.

**CONFERMATO - il look-elsewhere produce falsi successi intermedi.** Fra gli stessi vincitori, 112 fanno passare nominalmente entrambi i train e il holdout gia aperto. Il fatto che nessuno completi anche la seconda scena separa l'apparizione retrospettiva dalla predizione trasferibile.

**NON VERIFICABILE - ogni variante upstream possibile.** Questa scansione parte dagli shift congelati. Non varia numero e geometria delle sotto-aperture, `B_shift`, tracker, lag o common-mode; per farlo occorre ritornare alle SLC.
