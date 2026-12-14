# Controllo coerente di un punto noto

Esperimento sintetico separato dalla replica e dalla profondita.

| Caso | SNR dB | f stimata Hz | Ampiezza stimata mm | Errore fase rad | Screening moto | Controllo prefissato |
|---|---:|---:|---:|---:|---|---|
|moving_low|20|3.1732410|0.504695|0.007178|True|True|
|moving_low|40|3.1730081|0.500243|0.000829|True|True|
|moving_high|20|7.4190679|1.193787|0.005732|True|True|
|moving_high|40|7.4190007|1.200480|0.000189|True|True|
|stationary|20|11.6858534|0.021736|n/a|False|True|
|stationary|40|6.5531154|0.002239|n/a|False|True|

Il fit non ha ricevuto frequenza, ampiezza o fase del generatore. Il punto e pero isolato, con risposta statica, RF e segno noti. Nessun dato SAR reale o camera e stato usato.

Il caso fermo produce comunque una frequenza ottima e una piccola ampiezza stimata: senza lo screening non si dovrebbe chiamarle movimento. Due controlli non certificano un tasso generale di falsi allarmi.

Questo e un recupero di ampiezza fisica nel forward coerente dichiarato. Non e un confronto alla pari con i circa73 micrometri di shift apparente del precedente tracker a1 mm/5 Hz: cambiano osservabile, supporto noto, rumore e campionamento. Non dimostra una prestazione migliore del software privato degli autori, ne una sensibilita a camere o648 m.

Per trasferire il risultato alla roccia reale occorrerebbe isolare un bersaglio con risposta coerente nota e controllare clutter, decorrelazione, propagazione e moto con misure indipendenti.
