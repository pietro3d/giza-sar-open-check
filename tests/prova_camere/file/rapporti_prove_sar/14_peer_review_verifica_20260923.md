# Verifica della ricostruzione "peer review e ritrattazione" (testo portato da Pietro, 23/9/2026)

Ogni punto è stato riletto su `01_loro/peer_review_report.txt` (pagina review_report MDPI conservata) o sulla fonte
online indicata.

## Verificato

- Date del paper: ricevuto 30/8/2022, rivisto 28/9, accettato 12/10, pubblicato 19/10/2022 (peer_review_report righe
  783-789).
- «This manuscript is a resubmission of an earlier submission» (riga 846).
- Revisori della seconda sottomissione: R1 anonimo, R2 Lawrence B. Conyers, R3 Gaetano Ranieri (righe 771-776).
  - R1: «validation of the results is missing» e «The conclusions are poor and weak, especially from the point of view
    of the validation».
  - R2 Conyers: «this is very well done. The equations put me off a little and I have no idea what to make of those.
    But the modeling was super. Good job.»
  - R3 Ranieri: «demonstrate with appropriate calculations the goodness of the method», «well described from the maths
    point of view», «the article is rigorous ... deserves to be accepted even if with the minor revisions».
- Retraction Watch, Helen Santoro, 31/8/2026: un lettore «brought concerns to the attention of the Editorial Office»;
  Conyers disse all'editor che non avrebbe raccomandato la pubblicazione senza un revisore capace di capire le
  equazioni, e oggi dice «I don't care what magical properties you are using, it just doesn't work»; gli autori non
  hanno risposto a Retraction Watch.
- Nota di ritrattazione: «serious methodological flaws and statistical errors», gli autori in disaccordo, nessun
  dettaglio tecnico degli errori (Crossref, 01_loro/ritiro_notice.json). La pagina MDPI oggi dà 403 al fetch
  automatico: le date 5/8 e 6/8 della nota NON sono state rilette.
- Allegati: Author Response.pdf e Comments.pdf non recuperati. Wayback: 404 (già documentato il 14/9). Non c'è prova che
  MDPI li abbia cancellati di proposito.

## Il punto più forte, sottovalutato nel testo portato

Il Revisore 2 della PRIMA sottomissione, anonimo, nel 2022 scrive (righe 857-870):
- «whether the tomogram features represent real objects / cavities or whether these are just artefacts of the technique»
- «I would have expected to see some careful validation experiments on well-known targets ... The effectiveness of the
  approach needs to first be demonstrated before tackling the mysterious pyramids problem»
- «none of the tomograms have meaningful axes, providing an indication of size, for example in metres»
- «The tomograms are overlayed with a pyramid sketch, leading to the impression that the authors have stretched and
  translated the tomograms and the sketch until by eye, they give the impression of a possible match in features»
- «The analysis of the known features are important, as these constitute the method control experiment, and without
  this control experiment analysis being well conducted, the rest of the conclusions are brought into doubt»
- chiede sovrapposizioni «as much as possible automatic (without the need for arbitrary user stretches and translations)».

Il paper pubblicato mostra ancora le camere note «partially overlapped» con lo schema (sezione 5.3). Il test di
controllo che quel revisore chiedeva nel 2022 è quello eseguito da noi il 23/9/2026 (13_biondistyle_camere): esito
negativo.

## Da correggere o non verificato

- «Biondi chiede a MDPI di ritirare anche il paper sul Vesuvio»: NON trovato in nessuna fonte consultata. Le fonti
  riportano solo che Biondi contesta la ritrattazione e chiede che gli errori siano specificati. Serve la fonte originale.
- «Pastore dimostra che il metodo è numericamente consistente»: il suo test positivo genera Y con la stessa matrice A
  che poi inverte. È una verifica di coerenza dell'operatore, non della fisica, come avverte il suo stesso codice
  («Passing Y=A h confirms the inverse operator behaves correctly under its assumed observation model»).
- Ranieri «matematica ben descritta»: vero, ma la sua lettera dice anche che la validità «can only be verified in
  reality with targeted excavations ... or by using appropriate geophysical methods».
- Conyers: la sua frase pubblica «very well done» va sempre accompagnata dalla sua ammissione di non saper valutare le
  equazioni e dalla dichiarazione del 2026.
