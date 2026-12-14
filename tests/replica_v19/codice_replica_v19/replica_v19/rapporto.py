"""Rigenera ESITO.md e l'inventario tabellare dai risultati numerici sigillati."""
import csv
import json
from collections import Counter
from datetime import datetime, timezone
from math import pi

from esegui import HERE, impronta, verifica
from valuta import esito_sezioni

NOMI = {'1004': 'Capella 4/10/2024', '0916': 'Capella 16/9/2024', 'X50': 'ICEYE X50'}
ABB = {'1004': '4/10', '0916': '16/9', 'X50': 'X50'}
PRIMARI = ['Re', 'Regina', 'Osiride L1', 'Osiride L2', 'Osiride L3']
TUTTI = PRIMARI[:2]+['Grande Galleria', 'Sotterranea']+PRIMARI[2:]+['Ovest', 'L']
POSITIVO, NEGATIVO, NV = 'POSITIVO', 'NEGATIVO', 'NON VALUTABILE'
AMPIEZZE_INIEZIONE = (1, 3, 10, 30, 100, 300, 1000)
CONDIZIONI = ('D positivo', 'D sopra la permutazione', 'D sopra il rumore',
              'Controlli locali', 'Controlli ambientali', 'Prima metà', 'Seconda metà')


def num(x):
    if x is None:
        return '—'
    return f'{x:.5g}'.replace('.', ',')


def rango(x):
    return '—' if x is None else f'{x[0]}/{x[1]}'


def prove(q):
    return f"{q['criteri'].count(True)}/{sum(v is not None for v in q['criteri'])}/7"


def verdetto(quadri):
    conti = {}
    for bersaglio in TUTTI:
        righe = [q for q in quadri if q['bersaglio'] == bersaglio and q['K'] == 3360]
        conti[bersaglio] = Counter(q['esito'] for q in righe)
    primari = [conti[b] for b in PRIMARI]
    if all(c[POSITIVO] >= 2 and c[NEGATIVO] == 0 for c in primari):
        return POSITIVO, conti
    if all(c[NEGATIVO] >= 2 and c[POSITIVO] == 0 for c in primari):
        return NEGATIVO, conti
    return NV, conti


def scrivi_json_csv(dati):
    p = HERE/'ESITO_NUMERICO.json'
    tmp = p.with_suffix('.json.tmp')
    tmp.write_text(json.dumps(dati, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    tmp.replace(p)
    p = HERE/'CONTROLLI.csv'
    tmp = p.with_suffix('.csv.tmp')
    campi = ['scena', 'linea', 'K', 'W', 'parte', 'tipo', 'slc', 'campioni',
             'p1_frazione', 'p8_frazione', 'p8_max', 'zeri', 'qualita', 'numero']
    with tmp.open('w', encoding='utf-8', newline='') as f:
        out = csv.DictWriter(f, fieldnames=campi, extrasaction='ignore')
        out.writeheader()
        out.writerows(dati['sezioni'])
    tmp.replace(p)


def iniezione_completa(dati):
    if 'livelli' not in dati:
        return bool(dati.get('stato'))
    previste = Counter(
        (amp, fase) for amp in AMPIEZZE_INIEZIONE for fase in (0., pi / 2, pi, 3 * pi / 2)
    )
    return Counter((l['micrometri'], l['fase']) for l in dati['livelli']) == previste


def sommario_iniezione(s, dati):
    if 'livelli' not in dati:
        return f"| {NOMI[s]} | — | — | — | {dati.get('stato', 'prova in corso')} |"
    recuperati, mappe = [], []
    livelli = dati['livelli']
    for amp in sorted({l['micrometri'] for l in livelli}):
        fasi = [l for l in livelli if l['micrometri'] == amp]
        if len(fasi) != 4:
            continue
        if all(f['r2_tono'] >= .5 and f['rapporto_tono_fondo'] > 1 for f in fasi):
            recuperati.append(amp)
        if all(f['p8_max'] > dati['p8_fondo'] for f in fasi):
            mappe.append(amp)
    tono = f'{min(recuperati)} µm' if recuperati else 'nessuno fino a 1000 µm'
    mappa = f'{min(mappe)} µm' if mappe else 'nessuno fino a 1000 µm'
    return (f"| {NOMI[s]} | {dati['riflettori_coperti']}/24 | {tono} | {mappa} | "
            f"{len(livelli)}/28 combinazioni a picco non nullo + fondo a 0 µm |")


def leggi_iniezione(s):
    p = HERE/'risultati'/s/'iniezione.json'
    return json.loads(p.read_text()) if p.exists() else {}


def chiave_sezione(riga):
    return tuple(riga[c] for c in ('scena', 'linea', 'K', 'W', 'parte', 'slc'))


def leggi_inventario():
    from riprendi import inventario

    righe = []
    for s in inventario():
        stato = s.stato
        righe.append(dict(scena=s.scena, linea=s.linea, K=s.k, W=s.w, parte=s.parte,
                          slc=s.modalita, stato=stato, posizioni=s.posizioni,
                          motivo=s.motivo if stato == 'non_valutabile' else None))
    return righe


def tabella_condizioni(quadri, concluso):
    colonna = 'NON VALUTABILI' if concluso else 'Da valutare o NON VALUTABILI'
    righe = ['### Bilancio delle condizioni', '',
             f'| Condizione | Superate | Fallite | {colonna} |', '|---|---:|---:|---:|']
    for i, nome in enumerate(CONDIZIONI):
        c = Counter(t['criteri'][i] for t in quadri)
        righe.append(f'| {nome} | {c[True]} | {c[False]} | {c[None]} |')
    return righe


def tabella_ambientali(quadri, concluso):
    righe = [
        '### Confronti ambientali per bersaglio',
        '',
        'Per ciascuna linea di controllo è riportato D con il risultato del confronto stretto. '
        'Il bersaglio supera il controllo quando il suo D è maggiore.',
        '',
        '| Scena | Bersaglio | K/W | D bersaglio | D ed esiti per linea di controllo |',
        '|---|---|---:|---:|---|',
    ]
    for t in quadri:
        valori = []
        for nome, d in t['ambientali'].items():
            if d is None or t['D'] is None:
                risultato = NV if concluso else 'confronto indisponibile'
            elif t['D'] > d:
                risultato = 'superato'
            elif t['D'] == d:
                risultato = 'pareggio'
            else:
                risultato = 'fallito'
            valori.append(f'`{nome}` {num(d)} ({risultato})')
        righe.append(f'| {ABB[t["scena"]]} | {t["bersaglio"]} | {t["K"]}/{t["W"]} | '
                     f'{num(t["D"])} | {" · ".join(valori) or "—"} |')
    return righe


def tabella_copertura(inventario):
    righe = [
        '## Copertura e limiti di valutabilità',
        '',
        'Il conteggio delle sezioni usa 1 unità per scena, linea, K/W, frazione di acquisizione e tipo di SLC. '
        'La mappa a coppie permutate è salvata insieme alla mappa osservata e ha un conteggio proprio.',
        '',
        '| Scena | Sezioni pianificate | Calcolate | NON VALUTABILI | In attesa |',
        '|---|---:|---:|---:|---:|',
    ]
    for id_ in NOMI:
        c = Counter(riga['stato'] for riga in inventario if riga['scena'] == id_)
        righe.append(f'| {NOMI[id_]} | {c.total()} | {c["calcolata"]} | {c["non_valutabile"]} | {c["mancante"]} |')
    indisponibili = {}
    for riga in inventario:
        if riga['stato'] == 'non_valutabile':
            chiave = tuple(riga[c] for c in ('scena', 'linea', 'K', 'W', 'motivo'))
            indisponibili.setdefault(chiave, []).append(f'{riga["parte"]}/{riga["slc"]}')
    if indisponibili:
        righe.extend([
            '',
            '| Scena | Linea | K/W | Sezioni NON VALUTABILI | Numero | Motivo |',
            '|---|---|---:|---|---:|---|',
        ])
        for (id_, linea, k, w, motivo), modi in indisponibili.items():
            righe.append(f'| {NOMI[id_]} | {linea} | {k}/{w} | {", ".join(modi)} | {len(modi)} | {motivo} |')
    return righe


def prepara_rapporto(dati, dati_iniezione):
    q, sezioni = dati['quadri'], dati['sezioni']
    esito, conti = verdetto(q)
    inventario = dati['inventario']
    stati = Counter(riga['stato'] for riga in inventario)
    osservate = [chiave_sezione(s) for s in sezioni if s['tipo'] == 'nominale']
    if Counter(osservate) != Counter(
        chiave_sezione(riga) for riga in inventario if riga['stato'] == 'calcolata'
    ):
        raise ValueError("L'inventario e le sezioni lette da valuta.py non coincidono. Rigenerare il rapporto.")
    concluso = not stati['mancante'] and all(iniezione_completa(r) for r in dati_iniezione.values())
    indicatore = 'Rapporto finale' if concluso else 'Rapporto parziale, calcolo incompleto'
    data = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    seal = json.loads((HERE/'SIGILLO.json').read_text())
    rumori = [s for s in sezioni if s['slc'] == 'rumore']
    ambientali = [s for s in sezioni if s['slc'] == 'reale' and s['tipo'] == 'nominale' and
                  (s['linea'] in ('piana', 'piana_sud', 'strada_e_mastabe') or 'GPR_fondo' in s['linea'])]
    attive = sum(s['numero'] > 0 for s in rumori)
    attive_amb = sum(s['numero'] > 0 for s in ambientali)
    permutate = [s for s in sezioni if s['tipo'] == 'mescolato']
    l2_breve = [s for s in sezioni if s['scena'] == 'X50' and s['linea'] == 'osiride_L2'
                and s['K'] == 295 and s['tipo'] == 'nominale' and s['parte'] == 'intera']
    l2_rumore = next((s for s in l2_breve if s['slc'] == 'rumore'), None)
    l2_reale = next((s for s in l2_breve if s['slc'] == 'reale'), None)
    confronto_l2 = l2_rumore and l2_reale and l2_rumore['numero'] > 0 and l2_reale['numero'] > 0
    frase_permutate = (f'Coppie permutate con macchie P=8 in '
                       f'{sum(s["numero"] > 0 for s in permutate)}/{len(permutate)} mappe.')
    if confronto_l2:
        frase_permutate += (' Sulla linea X50 L2 del banco breve, rumore e dato reale '
                            'producono macchie di dimensioni e intensità comparabili.')
    ampiezze_null = [c['larghezza_posizioni'] for s in rumori for c in s['componenti']]
    larghezze = (f' Larghezze da {min(ampiezze_null)} a {max(ampiezze_null)} celle.' if ampiezze_null else '')
    def riepilogo_bersaglio(b, c):
        return f"{b} {c[POSITIVO]}/{c[POSITIVO]+c[NEGATIVO]}/{c.total()}"

    principali = {b: riepilogo_bersaglio(b, c) for b, c in conti.items()}
    brevi = {
        b: riepilogo_bersaglio(b, Counter(t['esito'] for t in q if t['K'] == 295 and t['bersaglio'] == b))
        for b in PRIMARI[2:]
    }

    sez_complete = sum(v is not None for t in q for v in t['criteri'])
    cicli_iniezione = [i for i in dati_iniezione.values() if 'livelli' in i]
    livelli_iniezione = [f for i in cicli_iniezione for f in i['livelli']]
    soglia_passata = 0
    for i in cicli_iniezione:
        per_ampiezza = ([f for f in i['livelli'] if f['micrometri'] == amp] for amp in AMPIEZZE_INIEZIONE)
        soglia_passata += any(
            len(fasi) == 4 and all(f['r2_tono'] >= .5 and f['rapporto_tono_fondo'] > 1 for f in fasi)
            for fasi in per_ampiezza
        )
    sumb = ' · '.join(principali[b] for b in PRIMARI[2:])
    sumb_breve = ' · '.join(brevi.values())
    etichetta_esito = 'Verdetto secondo il protocollo' if concluso else 'Verdetto provvisorio'
    piani = (f"{stati['calcolata']}/{len(inventario)} sezioni calcolate, "
             f"{stati['non_valutabile']} NON VALUTABILI")
    if stati['mancante']:
        piani += f", {stati['mancante']} in attesa"
    testo = [
        f'# {indicatore} della replica parametrica BiondiProtocol v1.9',
        '',
        f'**{etichetta_esito} {esito}.** Aggiornato il {data}.',
        f'Per Cheope, {principali["Re"]} e {principali["Regina"]} '
        'in ordine di prove positive / con esito determinato / pianificate.',
        f'Osiride nel banco primario, {sumb}. Nel banco breve, {sumb_breve}.',
        f'Per gli altri bersagli, {principali["Grande Galleria"]} · {principali["Sotterranea"]} · '
        f'GPR {principali["Ovest"]} · GPR {principali["L"]}.',
        f'Rumore sintetico con macchie P=8 in {attive}/{len(rumori)} sezioni, '
        f'{sum(s["numero"] for s in rumori)} componenti totali.{larghezze} '
        f'Controlli ambientali con macchie in {attive_amb}/{len(ambientali)} sezioni.',
        frase_permutate,
        f'Iniezione a 2,3 Hz fino a 1000 µm con recupero alle soglie fissate in '
        f'{soglia_passata}/{len(cicli_iniezione)} scene.',
        f'Valutate {sez_complete}/{7*len(q)} condizioni dei bersagli. {piani}.',
        '',
        f"Protocollo sigillato alle {seal['sealed_utc']}. SHA-256 del protocollo "
        f"`{seal['files_sha256']['PROTOCOLLO.md']}`. SHA-256 di SIGILLO.json `{impronta(HERE/'SIGILLO.json')}`.",
        '',
        '## Bersagli e confronti con i controlli',
        '',
        'D è la media del fuoco R² aggiustato nel riquadro atteso meno la media nella corona. '
        'Il rango indica quanti controlli il bersaglio supera strettamente. '
        'Nelle metà si riportano D e rango dei controlli locali. '
        'Nella colonna Verifiche i 3 numeri sono condizioni superate / condizioni valutate / 7. '
        'Il trattino indica un dato indisponibile o un confronto non valutabile. '
        'Un esito negativo richiede almeno 1 condizione fallita.',
        '',
    ]
    for id_ in NOMI:
        testo.extend([f'### {NOMI[id_]}', '',
                     '| Bersaglio | K/W | D | Locali battuti | Ambiente battuto | D permutato | D rumore | Prima metà D e rango | Seconda metà D e rango | Verifiche | Esito |',
                     '|---|---:|---:|---:|---:|---:|---:|---|---|---:|---|'])
        for t in q:
            if t['scena'] != id_:
                continue
            m = t['meta']
            prima, seconda = (f"{num(m[p]['D'])} · {rango(m[p]['rango'])}" for p in ('prima','seconda'))
            c = t['confronti']
            testo.append(f"| {t['bersaglio']} | {t['K']}/{t['W']} | {num(t['D'])} | {rango(t['rango_locale'])} | "
                         f"{rango(t['rango_ambientale'])} | {num(c['mescolato'])} | {num(c['sintetico'])} | "
                         f"{prima} | {seconda} | {prove(t)} | {t['esito']} |")
        testo.append('')
    re_x50 = next((t for t in q if t['scena'] == 'X50' and t['bersaglio'] == 'Re'), None)
    if re_x50 and re_x50['D'] is not None:
        d = re_x50['D']
        perm = re_x50['confronti']['mescolato']
        if d > 0 and perm is not None and perm > d:
            testo.extend([f'Su X50 il riquadro del Re ha D={num(d)} e supera '
                          f'{rango(re_x50["rango_locale"])} controlli locali. '
                          f'La permutazione nello stesso riquadro ha D={num(perm)}, '
                          f'pari a {num(perm/d)} volte il valore osservato.', ''])
    testo.extend(tabella_condizioni(q, concluso))
    testo.append('')
    testo.extend(tabella_ambientali(q, concluso))
    testo.append('')
    testo.extend(tabella_copertura(inventario))
    testo.extend([
        '',
        'Su X50 le linee del Cimitero ovest, della Sotterranea e di strada/mastabe richiedono righe '
        'assenti dalla cache della scena 4806740. La linea della Regina ha 71/75 posizioni coperte. '
        'Il suo riquadro e i controlli locali e ambientali rispettano le condizioni di copertura.',
        '',
        'Per Ovest e L sulle 2 Capella la geometria del riquadro lascia 14/24 traslazioni locali '
        'idonee contro il minimo di 16. Sono NON VALUTABILI il confronto con i controlli locali '
        'della mappa intera e le 2 condizioni sulle metà per ognuno dei 4 casi. '
        'La tabella dei bersagli riporta le condizioni valutate con i dati disponibili.',
        '',
        '## Controlli negativi e conteggio delle macchie',
        '',
        'Per P=8 la minima estensione orizzontale conservata è 8 celle da 1 m. '
        'La quota è il valore nominale della matrice di steering. '
        'I massimi riportati consentono di confrontare il livello del fuoco, oltre alla larghezza imposta dal filtro. '
        'Sulla linea L1 i riquadri 128×128 adiacenti condividono in media il 98,1%, 98,2% e 95,4% dei pixel '
        'rispettivamente sulle due Capella e su X50. I nuclei 24×32 condividono il 92,2%, 92,6% e 81,4%. '
        'Le 8 posizioni sono osservazioni fortemente dipendenti.',
        '',
        '| Scena | Sezione | K/W | Controllo | Celle P1 positive | Celle P8 positive | Componenti P8 | Larghezza massima, celle | Massimo P8 |',
        '|---|---|---:|---|---:|---:|---:|---:|---:|',
    ])
    for s in sezioni:
        n, tipo, part, modo = (s[x] for x in ('linea', 'tipo', 'parte', 'slc'))
        if modo == 'rumore':
            controllo = 'Rumore'
        elif tipo == 'mescolato':
            controllo = 'Coppie permutate'
        elif part != 'intera':
            controllo = 'Metà ' + part
        elif s in ambientali:
            controllo = 'Ambiente'
        else:
            controllo = 'Osservato'
        larg = max([c['larghezza_posizioni'] for c in s['componenti']], default=0)
        testo.append(f'| {ABB[s["scena"]]} | {n} | {s["K"]}/{s["W"]} | {controllo} | '
                     f'{num(100*s["p1_frazione"])}% | {num(100*s["p8_frazione"])}% | '
                     f'{s["numero"]} | {larg} | {num(s["p8_max"])} |')
    if confronto_l2:
        def descrivi(s):
            parti = []
            for c in s['componenti']:
                x0, x1 = c['posizione_inizio']-32, c['posizione_fine']-32
                prof = num(.25+.5*c['profondita_inizio'])
                altezza = c['profondita_fine']-c['profondita_inizio']+1
                parti.append(f'x={x0}…{x1} m, z={prof} m, altezza {altezza} celle')
            return ' · '.join(parti)

        testo.extend(['', 'Nella sezione X50 L2, K=295/W=175, il rumore conserva '
                      f'{l2_rumore["numero"]} componenti con massimo {num(l2_rumore["p8_max"])} '
                      f'({descrivi(l2_rumore)}). Il dato reale conserva {l2_reale["numero"]} componenti '
                      f'con massimo {num(l2_reale["p8_max"])} ({descrivi(l2_reale)}). '
                      'Le larghezze sono 8–15 celle nel rumore e 9–12 celle nel dato reale. '
                      'Le componenti cadono fuori dal riquadro atteso di L2 e ciascuna occupa 1 quota della griglia. '
                      'Questo controllo riguarda direttamente il rilievo sugli artefatti sollevato dalla '
                      'rivista nella lettera del 20 settembre 2026. '
                      '[Confronto grafico con scala identica](X50_OSIRIDE_L2_P8.png).'])
    testo.extend([
        '',
        'Le frazioni usano le posizioni coperte. La tabella e le coordinate delle componenti sono scaricabili '
        'come [CONTROLLI.csv](CONTROLLI.csv) e [ESITO_NUMERICO.json](ESITO_NUMERICO.json).',
        '',
        '## Quanto valgono 1 Hz e 1/10.000 di pixel',
        '',
        '| Scena | Intervallo s | Banda azimutale Hz | Δt medio ms | Massima differenza LOS a 2,3 Hz con A=100 µm | Δfase massima rad | Passo nominale azimut / range, µm |',
        '|---|---:|---:|---:|---:|---:|---:|',
        '| Capella 4/10 | 32,8686 | 130.280,75 | 0,2523 | 0,365 µm | 0,000147 | 4,21 / 24,98 |',
        '| Capella 16/9 | 31,8471 | 117.716,16 | 0,2705 | 0,391 µm | 0,000158 | 4,68 / 29,98 |',
        '| ICEYE X50 | 16,1930 | 79.000,91 | 0,2050 | 0,296 µm | 0,000122 | 6,56 / 9,76 |',
        '',
        'La separazione media è T/B. Per X50 il nucleo elaborato vale 0,746 × 105.899,339 Hz, '
        'dove il secondo fattore è la PRF di elaborazione. La stima sul dato completo, 17,835 s diviso '
        '86.879,553 Hz, dà 0,2053 ms. La differenza massima istantanea fra due campioni di un tono a f '
        'è 2A·|sin(πfΔt)|. La fase LOS si ricava moltiplicando per 4πf_RF/c. Le 2 sotto-aperture Hamming '
        'integrano secondi di raccolta con una sovrapposizione nominale superiore al 99,997% sulla banda intera. Il confronto con il passo della griglia illustra gli ordini '
        'di grandezza. La sensibilità empirica alla perturbazione è quella del banco seguente.',
        '',
        '## Iniezione nel dominio della SLC',
        '',
        '| Scena | Riflettori nella finestra | Soglia tono a 2,3 Hz | Primo massimo P8 sopra il fondo in tutte le 4 fasi | Copertura prova |',
        '|---|---:|---:|---:|---|',
    ])
    iniezioni = dati_iniezione
    testo.extend(sommario_iniezione(s, r) for s, r in iniezioni.items())
    testo.extend([
        '',
        'La soglia del tono usa la sottrazione del fondo numerico noto. Il test riguarda lo spostamento LOS '
        'differenziale Re–pieno al picco, su riflettori FEM e guadagni stimati nella SLC. La geometria del '
        'tassello copre 7/24 riflettori per ciascuna Capella e 4/24 per X50. Nei riquadri centrali 128×128 '
        'cadono 2 centri puntiformi su ciascuna Capella e 0 su X50. Nel nucleo 24×32 cadono 0 centri. '
        'La rifocalizzazione e i lobi spettrali possono portare contributi in quei pixel. '
        'La prova ha quindi una copertura debole del banco originale, soprattutto su X50.',
    ])
    if livelli_iniezione:
        r2 = max(f['r2_tono'] for f in livelli_iniezione)
        tono = max(f['rapporto_tono_fondo'] for f in livelli_iniezione)
        nuove = sum(f['p8_nuove'] for f in livelli_iniezione)
        testo.extend(['', f'Il massimo R² del tono in un singolo caso è {num(r2)} e il massimo '
                      f'rapporto tono/fondo è {num(tono)}. Totale delle nuove celle P8 nei casi di iniezione '
                      f'{nuove}. Il test copre {len(livelli_iniezione)} combinazioni scena, ampiezza e fase.'])
    for id_, r in iniezioni.items():
        if 'livelli' not in r:
            continue
        testo.extend(['', f'### {NOMI[id_]}', '',
                     '| Picco LOS µm | R² del tono, minimo–massimo | Tono/fondo, minimo–massimo | Nuove celle P8, minimo–massimo |',
                     '|---:|---:|---:|---:|'])
        for a in sorted({l['micrometri'] for l in r['livelli']}):
            livelli = [l for l in r['livelli'] if l['micrometri'] == a]
            estremi = []
            for chiave in ('r2_tono','rapporto_tono_fondo','p8_nuove'):
                y = [l[chiave] for l in livelli]
                estremi.append(f'{num(min(y))}–{num(max(y))}')
            testo.append(f'| {a} | {" | ".join(estremi)} |')

    testo.extend([
        '',
        '## Le scelte nostre',
        '',
        '- Finestre Hamming e geometria Kz ereditate dalla catena 13, con conversione media 1 Hz→tempo. '
        'La ricostruzione a tassello riduce il supporto spaziale del filtro. La banda Doppler di un bin del tassello '
        'è dell’ordine di centinaia di Hz e i bordi della finestra possono attraversare un bin. '
        'La separazione di 1 Hz agisce sui pesi interpolati analiticamente e va distinta da due bande risolte.',
        '- Fianchi a ±40 pixel, 3 vicini per mediana, finestre contigue tutte valutate, ellitticità sul fit di profondità '
        'e λ uniforme. Le figure per Osiride indicano un modello a 2 strati. Le figure Cheope e Cimitero ovest '
        'utilizzano impostazioni diverse da quelle del mandato.',
        '- Linee passanti per i centri geometrici, riquadri rettangolari, profondità a segno ambiguo, '
        'finestre identiche per bersagli e controlli. I dettagli geometrici per tutte le aree sono nel '
        '[protocollo sigillato](PROTOCOLLO.md).',
        '',
        '## Cosa resta aperto',
        '',
        '- La separazione tra pattern da catena e moto reale richiede, oltre ai controlli numerici, una misura '
        'indipendente simultanea. Il filtro P=8 produce una scala orizzontale minima per costruzione. '
        'Il conteggio delle macchie valuta la possibilità di strutture spurie. Una coincidenza di dimensione '
        'non stabilisce l’origine di una macchia in una scena reale.',
        '- Per la replica diretta servono da Seyfzadeh l’identificativo e la SLC X33 della prova pubblicata, il codice v1.9 '
        'con la convenzione Doppler, i pesi, la regola di selezione di modi/finestre, i parametri a 2 strati '
        'e i vettori di prova completi di ampiezza, fase, posizione ed errore di recupero. Per il confronto '
        'georadar servirebbero anche l’X13 e il rilievo georeferenziato alla scala originale.',
        '',
        'Le impronte dei TIFF Capella coincidono con quelle archiviate nel briefing. Per X50 coincidono tutte '
        'le 76 impronte disponibili nel manifesto precedente. Sono state ricalcolate le impronte dei 114 tasselli '
        'delle 3 righe locali. [Capella](IMPRONTE_DATI.txt) · [X50](IMPRONTE_DATI_X50.txt) · '
        '[Sigillo](SIGILLO.json) · [Copertura](COPERTURA.json).',
        '',
        'Fonti geometriche e figure pubblicate. [Scheda archivio e coordinate](fonti_geometria.json) · '
        '[Figure e modelli di Seyfzadeh](https://archaeologicalrescue.org/biondi-validation/) · '
        '[Rilievo di Hawass](https://www.gizapyramids.org/static/pdf%20library/hawass_fs_oconnor.pdf) · '
        '[Studio georadar di Sato et al.](https://doi.org/10.1002/arp.1940).',
        '',
        'Ripetizione da questa cartella con Python di `/home/pietro/venv-sar`, '
        '`PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` '
        'e `prlimit --as=$((20*1024**3))` per ciascun processo. `riprendi.py` recupera le sezioni mancanti. '
        '`rapporto.py` verifica il sigillo e rigenera questo documento dal materiale presente. '
        'Le operazioni di ripresa sono documentate in [RIPRESA.md](RIPRESA.md).',
        '',
    ])
    for j in range(2, 10):
        testo[j] += '  '
    return '\n'.join(testo)


if __name__ == '__main__':
    verifica()
    inventario = leggi_inventario()
    for _ in range(3):
        dati = esito_sezioni()
        aggiornato = leggi_inventario()
        if inventario == aggiornato:
            break
        inventario = aggiornato
    else:
        raise SystemExit('Risultati in aggiornamento durante la lettura del rapporto.')
    dati['inventario'] = inventario
    testo = prepara_rapporto(dati, {s: leggi_iniezione(s) for s in NOMI})
    scrivi_json_csv(dati)
    destinazione = HERE/'ESITO.md'
    tmp = destinazione.with_suffix('.tmp')
    tmp.write_text(testo, encoding='utf-8')
    tmp.replace(destinazione)
