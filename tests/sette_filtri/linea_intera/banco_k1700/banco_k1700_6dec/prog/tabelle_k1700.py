"""Tabelle di ESITO.md e RESULT_EN.md dal file esiti/LETTURE_k1700.json: nessun numero trascritto a mano. Uso: tabelle_k1700.py
Scrive esiti/TABELLE_it.md e esiti/TABELLE_en.md (le intestazioni di sezione dell'esito le scrivo a mano sopra queste tabelle)."""
import json
from pathlib import Path
Q = Path(__file__).resolve().parent.parent
R = json.load(open(Q / "esiti/LETTURE_k1700.json"))
S = R["serie"]
NOMI = {
    "it": {"manu_intera": "linea vera, banco centrale", "c1_intera": "controllo C1, 138 m a nord", "manu_seconda": "linea vera, fetta a meno 19.750 Hz",
           "manu_prima": "linea vera, fetta a più 19.750 Hz", "manu_rumore": "linea vera, rumore a moduli conservati", "manu_mescolato": "linea vera, coppie mescolate",
           "manu_L1700": "linea vera, maschera da 1.700 Hz", "c1_L1700": "C1, maschera da 1.700 Hz", "manu_1701": "linea vera, 1.701 coppie", "c1_1701": "C1, 1.701 coppie"},
    "en": {"manu_intera": "his line, central bank", "c1_intera": "control C1, 138 m north", "manu_seconda": "his line, slice at minus 19,750 Hz",
           "manu_prima": "his line, slice at plus 19,750 Hz", "manu_rumore": "his line, noise with the moduli kept", "manu_mescolato": "his line, pairs shuffled",
           "manu_L1700": "his line, 1,700 Hz mask", "c1_L1700": "C1, 1,700 Hz mask", "manu_1701": "his line, 1,701 pairs", "c1_1701": "C1, 1,701 pairs"}}
FI = {"it": {"F1": "parallele a 5 m", "F3": "miei fianchi del 1 dicembre"}, "en": {"F1": "parallels at 5 m", "F3": "my flanks of 1 December"}}
MAPPA = {"aperta": {"it": "aperta", "en": "open"}, "0.3_1_5": {"it": "b/a 0,3 P5", "en": "b/a 0.3 P5"}, "0.3_1_10": {"it": "b/a 0,3 P10", "en": "b/a 0.3 P10"},
         "0.3_10_5": {"it": "b/a 0,3 Track10 P5", "en": "b/a 0.3 Track10 P5"}, "0.3_10_10": {"it": "b/a 0,3 Track10 P10", "en": "b/a 0.3 Track10 P10"},
         "0.1_1_5": {"it": "b/a 0,1 P5", "en": "b/a 0.1 P5"}, "0.1_1_10": {"it": "b/a 0,1 P10", "en": "b/a 0.1 P10"}, "0.3_1_1": {"it": "b/a 0,3 P1", "en": "b/a 0.3 P1"}}
ORD = ["manu_intera", "c1_intera", "manu_seconda", "manu_prima", "manu_rumore", "manu_mescolato", "manu_L1700", "c1_L1700", "manu_1701", "c1_1701"]


def f(l):
    it = l == "it"
    def dec(x, d=2):
        if x is None:
            return "-"
        s = f"{x:.{d}f}"
        return s.replace(".", ",") if it else s
    return dec


def tabella(l):
    it = l == "it"; dec = f(l); N = NOMI[l]; F = FI[l]; su = "su" if it else "of"; o = []
    def titolo(n, t): o.append(f"\n## {n}. {t}\n")
    def righe(intest, rows):
        o.append("| " + " | ".join(intest) + " |\n|" + "---|" * len(intest))
        o.extend("| " + " | ".join(str(c) for c in r) + " |" for r in rows)

    titolo(1, "Il tracking è lo stesso del 4 dicembre" if it else "The tracking is that of 4 December")
    o.append(("Differenza massima in pixel fra il tracking K=1700 e le coppie 830-2528 del tracking del 4/12 (K=3360), tutti i vettori (centro, fianchi). Scala: 1 pixel.\n" if it else
              "Largest difference in pixels between the K=1700 tracking and pairs 830-2528 of the 4 December tracking (K=3360), all vectors (centre, flanks). Scale: 1 pixel.\n"))
    righe(["serie" if it else "series", "coppie" if it else "pairs", "differenza massima" if it else "largest difference"],
          [[N.get({"manu_reale_intera": "manu_intera", "c1_reale_intera": "c1_intera", "manu_reale_seconda": "manu_seconda", "manu_reale_prima": "manu_prima"}[k]), v["coppie"], f"{v['differenza_massima_pixel']:.1e}"]
           for k, v in R["tracking_uguale_al_4dic"].items()])

    titolo(2, "Mappa aperta (K=1700, W=1300) contro le mappe del 4 e 3 dicembre" if it else "Open map (K=1700, W=1300) against the maps of 4 and 3 December")
    o.append(("Spearman su tutte le celle fra 0 e 100 m, fra 8 e 100 m, e sulle mappe normalizzate per quota. Mappe di confronto: 4/12 (banco K=3360 a 2 Hz, W 1990), 3/12 (banco a 1 Hz, K=3360, W 1990 e W 1300).\n" if it else
              "Spearman over all cells from 0 to 100 m, from 8 to 100 m, and on the maps ranked per depth. Comparison maps: 4 December (K=3360 bank at 2 Hz, W 1990), 3 December (1 Hz bank, K=3360, W 1990 and W 1300).\n"))
    rows = []
    for chiave, nome in (("contro_4dic_W1990", "4/12 W1990" if it else "4 Dec W1990"), ("contro_3dic_W1990", "3/12 W1990" if it else "3 Dec W1990"), ("contro_3dic_W1300", "3/12 W1300" if it else "3 Dec W1300")):
        for k, v in R["mappe_aperte"][chiave].items():
            a, fi = k.split("|"); rows.append([N[a], F[fi], nome, dec(v["rho_0_100"]), dec(v["rho_8_100"]), dec(v["rho_norm_0_100"]), dec(v["mediana_rapporto"])])
    righe(["serie" if it else "series", "fianchi" if it else "flanks", "contro" if it else "against", "0-100 m", "8-100 m", "normalizzate" if it else "ranked", "rapporto dei punteggi" if it else "score ratio"], rows)

    titolo(3, "Contro la figura X50 di Seyfzadeh del 25 novembre" if it else "Against Seyfzadeh's X50 figure of 25 November")
    o.append(("Spearman fra 8 e 100 m, banco centrale, e quanti scorrimenti lungo la linea fanno uguale o meglio.\n" if it else "Spearman from 8 to 100 m, central bank, and how many shifts along the line do as well.\n"))
    rows = []
    for k, v in R["mappe_aperte"]["figura_25nov"].items():
        a, fi = k.split("|"); nm = {"nuova": "K=1700, W=1300", "4dic_W1990": "4/12, W1990" if it else "4 Dec, W1990", "3dic_W1300": "3/12, W1300" if it else "3 Dec, W1300"}[a]
        rows.append([nm, F[fi], dec(v["rho"]), f"{v['uguali_o_meglio']} {su} {v['su']}", dec(v["nullo_max"])])
    righe(["mappa" if it else "map", "fianchi" if it else "flanks", "Spearman", "scorrimenti uguali o migliori" if it else "shifts as high", "massimo degli scorrimenti" if it else "best shift"], rows)

    titolo(4, "La striscia P131-143 (e P134-146) lungo la linea" if it else "The stretch P131-143 (and P134-146) along the line")
    o.append(("Massa = somma dei punteggi nella finestra di 13 posizioni, fra 0 e 35 m. Rango = quante delle altre 136 finestre fanno uguale o meglio (0 = la migliore). Celle = celle accese nella finestra. "
              "Mappe non normalizzate. Regola di posizione del 3/12 nella tabella 5.\n" if it else
              "Mass = sum of the scores in the 13-position window, from 0 to 35 m. Rank = how many of the other 136 windows do as well (0 = the best). Cells = lit cells in the window. "
              "Maps not ranked. The 3 December position rule is in table 5.\n"))
    rows = []
    for ser in ORD:
        for fi in ("F1", "F3"):
            r = S.get(f"{ser}|{fi}")
            if not r:
                continue
            for mk in ("aperta", "0.3_1_5", "0.3_1_10", "0.3_10_10", "0.1_1_10"):
                a, b = r["strisce"][mk]["P131|z<=35"], r["strisce"][mk]["P134|z<=35"]
                rows.append([N[ser], F[fi], MAPPA[mk][l], dec(a["massa"], 3), f"{a['massa_uguali_o_meglio']}", a["celle"], f"{b['massa_uguali_o_meglio']}", dec(a["massa_massima"], 3), a["finestra_con_piu_massa"]])
    righe(["serie" if it else "series", "fianchi" if it else "flanks", "mappa" if it else "map", "massa P131-143" if it else "mass P131-143", "rango P131-143" if it else "rank P131-143", "celle" if it else "cells",
           "rango P134-146" if it else "rank P134-146", "massa della migliore" if it else "mass of the best", "partenza della migliore" if it else "start of the best"], rows)

    titolo(5, "Sagoma A dei 3 livelli (posizione e quota)" if it else "Outline A of the 3 levels (position and depth)")
    o.append(("Mappe normalizzate per quota (come il 3 e 4/12) e, accanto, grezze. Posizione = finestre da 13 che fanno uguale o meglio della striscia P131-143 fra 0 e 35 m (limite 6 su 136). "
              "Quota = traslazioni in quota che fanno uguale o meglio (limite 5 su 230). Livelli 1, 2, 3 = media della mappa sul riquadro.\n" if it else
              "Maps ranked per depth (as on 3 and 4 December) and, beside them, raw. Position = windows of 13 doing as well as the stretch P131-143 from 0 to 35 m (limit 6 of 136). "
              "Depth = depth shifts doing as well (limit 5 of 230). Levels 1, 2, 3 = map mean over the box.\n"))
    rows = []
    for ser in ORD:
        for fi in ("F1", "F3"):
            r = S.get(f"{ser}|{fi}")
            if not r:
                continue
            for mk in ("aperta", "0.3_1_5", "0.3_1_10"):
                x, y = r["sagome"][mk]["A|norm"], r["sagome"][mk]["A|grezza"]
                rows.append([N[ser], F[fi], MAPPA[mk][l], x["posizione"].replace("/", f" {su} "), x["quota"].replace("/", f" {su} "), ", ".join(dec(v) for v in x["livelli"]),
                             y["posizione"].replace("/", f" {su} "), y["quota"].replace("/", f" {su} ")])
    righe(["serie" if it else "series", "fianchi" if it else "flanks", "mappa" if it else "map", "posizione" if it else "position", "quota" if it else "depth", "livelli (norm.)" if it else "levels (ranked)",
           "posizione grezza" if it else "raw position", "quota grezza" if it else "raw depth"], rows)

    titolo(6, "Il complesso intorno a P140: componenti connesse" if it else "The complex around P140: connected components")
    o.append(("Celle accese (punteggio positivo dopo b/a, Track e P) unite a 4 vicini, quote fino a 100 m. Per ogni mappa: celle accese in percentuale fra 0 e 100 m, numero di componenti, la più massiccia in assoluto "
              "e la più massiccia che tocca P134-146 (fino a 100 m).\n" if it else
              "Lit cells (positive score after b/a, Track and P) joined by 4 neighbours, depths to 100 m. For each map: lit cells in percent from 0 to 100 m, number of components, the most massive one "
              "and the most massive one touching P134-146 (to 100 m).\n"))
    rows = []
    def comp(c):
        return "-" if not c else f"P{c['P'][0]}-{c['P'][1]}, {dec(c['z'][0], 1)}-{dec(c['z'][1], 1)} m, {c['celle']} " + ("celle" if it else "cells")
    for ser in ORD:
        for fi in ("F1", "F3"):
            r = S.get(f"{ser}|{fi}")
            if not r:
                continue
            for mk in ("0.3_1_5", "0.3_1_10"):
                c = r["componenti"][mk]
                rows.append([N[ser], F[fi], MAPPA[mk][l], dec(c["accese_pct_0_100"], 1), c["prime"]["n_componenti"], comp(c["prime"]["prime"][0]) if c["prime"]["prime"] else "-", comp(c["su_P134_146_100"])])
    righe(["serie" if it else "series", "fianchi" if it else "flanks", "mappa" if it else "map", "accese %" if it else "lit %", "componenti" if it else "components",
           "la più massiccia" if it else "the most massive", "quella che tocca P134-146" if it else "the one touching P134-146"], rows)

    titolo(7, "La massa della striscia P131-143 della linea vera contro le finestre dei controlli" if it else "The mass of the stretch P131-143 on his line against the windows of the controls")
    o.append(("Per ogni controllo, quante delle sue 137 finestre da 13 posizioni (fra 0 e 35 m, stessa mappa) hanno massa uguale o maggiore di quella della striscia della linea vera, "
              "e la massa della sua finestra migliore.\n" if it else
              "For each control, how many of its 137 windows of 13 positions (0 to 35 m, same map) have a mass equal to or larger than that of the stretch on his line, and the mass of its best window.\n"))
    rows = []
    for k, v in R["controlli"].items():
        fi, mk, z = k.split("|")
        if z != "z<=35":
            continue
        for c, x in v.items():
            if c == "massa_striscia_vera":
                continue
            rows.append([F[fi], MAPPA[mk][l], dec(v["massa_striscia_vera"], 3), N[c], f"{x['finestre_uguali_o_meglio']} {su} {x['su']}", dec(x["massima"], 3), dec(x["alla_stessa_P131"], 3)])
    righe(["fianchi" if it else "flanks", "mappa" if it else "map", "massa vera" if it else "true mass", "controllo" if it else "control", "finestre uguali o migliori" if it else "windows as high",
           "massa della migliore" if it else "mass of its best", "massa a P131" if it else "mass at P131"], rows)

    titolo(8, "Contro la figura a P=10 che ha pubblicato il 4 dicembre" if it else "Against the P=10 figure he posted on 4 December")
    o.append(("La sua figura è letta dai colori (0-50 m). La sua quota z vale la nostra z più dz. Spearman sulle celle, frazione delle sue celle accese che sono accese anche da noi (e la frazione di celle accese nella nostra mappa, "
              "cioè il caso), e quanti dei 134 scorrimenti circolari lungo la linea fanno uguale o meglio. Primario dz = 2,5 m. In fondo il dz con lo Spearman più alto fra 0 e 6 m.\n" if it else
              "His figure is read from its colours (0 to 50 m). His depth z corresponds to our z plus dz. Spearman over cells, fraction of his lit cells that we also light (and the fraction of lit cells in our map, "
              "that is chance), and how many of the 134 circular shifts along the line do as well. Primary dz = 2.5 m. Last column, the dz with the highest Spearman between 0 and 6 m.\n"))
    rows = []
    for ser in ORD:
        for fi in ("F1", "F3"):
            r = S.get(f"{ser}|{fi}")
            if not r:
                continue
            for mk in ("0.3_1_10", "0.3_1_5"):
                p = r["sua_P10"][mk]["primario"]
                sc = max(r["sua_P10"][mk]["scansione_dz"], key=lambda x: (x["rho"] if x["rho"] == x["rho"] else -9))
                rows.append([N[ser], F[fi], MAPPA[mk][l], dec(p["rho"]), f"{p['uguali_o_meglio_rho']} {su} {p['su']}", dec(p["sua_accese_che_sono_accese_da_noi"]), dec(p["nostra_frazione_accesa"]),
                             f"{p['uguali_o_meglio_copertura']} {su} {p['su']}", f"{dec(sc['dz'], 1)} m: {dec(sc['rho'])}"])
    righe(["serie" if it else "series", "fianchi" if it else "flanks", "mappa" if it else "map", "Spearman", "scorrimenti uguali o migliori" if it else "shifts as high", "sue accese, accese da noi" if it else "his lit, lit by us",
           "caso" if it else "chance", "scorrimenti, copertura" if it else "shifts, coverage", "dz migliore" if it else "best dz"], rows)

    titolo(9, "Luminosità di lato" if it else "Side brightness")
    o.append(("Spearman fra la mappa e la luminosità di lato prevista dalla sola ampiezza (W=1300, kappa 1, celle da 8 m in giù) e quanti dei scorrimenti lungo la linea fanno uguale o meglio.\n" if it else
              "Spearman between the map and the side brightness predicted from amplitude alone (W=1300, kappa 1, cells from 8 m down) and how many of the shifts along the line do as well.\n"))
    rows = []
    for ser in ORD:
        for fi in ("F1", "F3"):
            r = S.get(f"{ser}|{fi}")
            if not r:
                continue
            for mk in ("aperta", "0.3_1_5", "0.3_1_10"):
                x = r["L"][mk]
                rows.append([N[ser], F[fi], MAPPA[mk][l], dec(x["rho"]), f"{x['uguali_o_meglio']} {su} {x['su']}"])
    righe(["serie" if it else "series", "fianchi" if it else "flanks", "mappa" if it else "map", "Spearman", "scorrimenti uguali o migliori" if it else "shifts as high"], rows)
    return "\n".join(o)


for l in ("it", "en"):
    (Q / "esiti" / f"TABELLE_{l}.md").write_text(tabella(l) + "\n", encoding="utf-8")
print("scritte")
