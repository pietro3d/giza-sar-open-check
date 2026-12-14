"""Verifica delle previsioni scritte in PREVISIONE_L.md (sigillo 2), da lanciare dopo il tracking e le mappe.
 a) matrice 3x3: la mappa di ogni linea contro la luminosità di lato di ogni linea (la diagonale deve vincere);
 b) media della mappa normalizzata sul 5% di celle che la sola ampiezza indicava come più luminose, contro la stessa maschera fatta scorrere lungo la linea;
 c) media della mappa normalizzata dentro le macchie previste."""
import json
from comune import *
import analisi as an
import sagome as sg

K, W1, Z = an.K, an.W1, sg.Z
prev = json.loads((RADICE / "esiti" / f"PREVISIONE_L_K{K}.json").read_text())
linee = [l for l in an.LINEE_L if an.nome_mappa(f"{l}_reale_intera", "nominale", "F1", "ar", W1).exists()]
ris = {"K": K, "W": W1, "matrice_rho": {}, "top5": {}, "macchie": {}}
mappe = {l: an.carica_mappa(f"{l}_reale_intera") for l in linee}
for l in linee:
    ris["matrice_rho"][l] = {m: sg.spearman(mappe[l], an.carica_L(m)) for m in an.LINEE_L}
    n = sg.normalizza(mappe[l])
    mask = np.load(RADICE / "esiti" / f"L_top5_{l}_K{K}.npy")
    oss = float(n[mask].mean())
    nulli = np.array([n[np.roll(mask, s, axis=0)].mean() for s in range(8, mask.shape[0] - 7)])
    ris["top5"][l] = {"media": oss, "uguali_o_meglio": int((nulli >= oss).sum()), "su": len(nulli), "nullo_medio": float(nulli.mean()), "nullo_max": float(nulli.max())}
    ris["macchie"][l] = []
    for m in prev["linee"][l]["macchie_5pct"][:6]:
        zz = (Z >= m["z_da"] - 1e-9) & (Z <= m["z_a"] + 1e-9)
        ris["macchie"][l].append({**{k: m[k] for k in ("P_da", "P_a", "z_da", "z_a", "celle")}, "media_mappa_normalizzata": float(n[m["P_da"]:m["P_a"] + 1][:, zz].mean())})
(RADICE / "esiti" / f"VERIFICA_PREVISIONE_K{K}.json").write_text(json.dumps(ris, ensure_ascii=False, indent=1) + "\n")
for l in linee:
    print("==", l, "| rho con L di", {m: round(v, 3) for m, v in ris["matrice_rho"][l].items()})
    t = ris["top5"][l]
    print(f"   5% di celle più luminose per l'ampiezza: media {t['media']:.3f} (a caso 0,5), scorrimenti uguali o meglio {t['uguali_o_meglio']}/{t['su']}, massimo degli scorrimenti {t['nullo_max']:.3f}")
    for m in ris["macchie"][l]:
        print(f"   macchia P{m['P_da']}-{m['P_a']} z {m['z_da']:.1f}-{m['z_a']:.1f}: {m['media_mappa_normalizzata']:.3f}")
