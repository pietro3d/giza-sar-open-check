"""Taratura del criterio della sagoma su mappe casuali e su sagome piantate.
I 2 blocchi qui sotto sono stati lanciati da riga di comando il 3 dicembre 2026 alle 17:40:08 e alle 17:45:35 UTC, prima del sigillo 1
(18:02:12 UTC), e NON erano stati salvati come file: per questo non sono coperti dal sigillo. Il testo è stato ripreso dal
registro della sessione di lavoro e salvato qui la sera del 3 dicembre, dopo il rapporto del revisore avversario. Unica modifica: tolta la
riga che aggiungeva questa cartella al percorso di Python (si lancia da prog/). Rilanciato la stessa sera, uscita in esiti/log_taratura_rifatta.txt. Da questi blocchi vengono
i numeri di PROTOCOLLO.md sezione 7.1 (16 su 200, 30 su 30, 28 su 30).
Le mappe casuali sono rumore gaussiano lisciato (3 posizioni, 5 celle di quota): NON hanno la tessitura delle mappe vere. La taratura sulla
tessitura vera è in addendum_dopo5.py (A11).
Uso: taratura_prima_del_sigillo.py"""
import numpy as np
import sagome as sg
from scipy import ndimage

# ---- blocco delle 17:40:08 UTC
rng = np.random.default_rng(0)
# 1) mappe casuali lisciate: i ranghi devono essere uniformi (controllo della taratura del criterio)
ric = {"quota": 0, "quota_libera": 0, "posizione": 0, "una_delle_2": 0}
N = 200
for i in range(N):
    t = ndimage.gaussian_filter(rng.standard_normal((149, 300)), (3, 5))
    t *= np.exp(-sg.Z / 60)[None, :] + 0.2            # fasce in profondità comuni a tutta la linea
    r = sg.tutte(t, sg.SAGOME["A"])
    for k in ("quota", "quota_libera", "posizione"):
        ric[k] += r[k]["riconosciuta"]
    ric["una_delle_2"] += r["riconosciuta"]
print("falsi positivi su", N, "mappe casuali lisciate:", ric)
# 2) sagoma piantata: deve essere riconosciuta
t = ndimage.gaussian_filter(rng.standard_normal((149, 300)), (3, 5))
for (p0, p1), (z0, z1) in sg.SAGOME["A"]:
    m = (sg.Z >= z0) & (sg.Z <= z1)
    t[p0:p1+1][:, m] += 2 * t.std()
r = sg.tutte(t, sg.SAGOME["A"])
print("sagoma piantata a 2 sigma:", {k: (r[k]["uguali_o_meglio"], r[k]["su"]) for k in ("posizione", "quota", "quota_libera", "due_d")}, r["riconosciuta"])
# 3) sagoma piantata 20 posizioni a ovest: quota_libera deve trovarla a dp = -20
t = ndimage.gaussian_filter(rng.standard_normal((149, 300)), (3, 5))
for (p0, p1), (z0, z1) in sg.SAGOME["A"]:
    m = (sg.Z >= z0) & (sg.Z <= z1)
    t[p0-20:p1+1-20][:, m] += 2 * t.std()
r = sg.tutte(t, sg.SAGOME["A"])
print("sagoma piantata 20 a ovest:", {k: (r[k]["uguali_o_meglio"], r[k]["su"]) for k in ("posizione", "quota", "quota_libera")}, "dp", r["quota_libera"]["dp_del_massimo"])
# 4) colonna accesa a tutte le quote: la posizione si', la quota no
t = ndimage.gaussian_filter(rng.standard_normal((149, 300)), (3, 5)); t[131:144] += 2 * t.std()
r = sg.tutte(t, sg.SAGOME["A"])
print("colonna accesa a tutte le quote:", {k: (r[k]["uguali_o_meglio"], r[k]["su"]) for k in ("posizione", "quota", "quota_libera")}, r["riconosciuta"])

# ---- blocco delle 17:45:35 UTC
rng = np.random.default_rng(1)
for amp in (1, 2, 3, 4):
    for sposta in (0, -20):
        ok = {"quota": 0, "quota_libera": 0, "dp_giusto": 0}
        for i in range(30):
            t = ndimage.gaussian_filter(rng.standard_normal((149, 300)), (3, 5))
            s = t.std()
            for (p0, p1), (z0, z1) in sg.SAGOME["A"]:
                m = (sg.Z >= z0) & (sg.Z <= z1)
                t[p0+sposta:p1+1+sposta][:, m] += amp * s
            n = sg.normalizza(t)
            q = sg.quota(n, sg.SAGOME["A"]); l = sg.quota_libera(n, sg.SAGOME["A"])
            ok["quota"] += q["uguali_o_meglio"] / q["su"] < sg.SOGLIA
            ok["quota_libera"] += l["uguali_o_meglio"] / l["su"] < sg.SOGLIA
            ok["dp_giusto"] += l["dp_del_massimo"] == sposta
        print(f"ampiezza {amp} sigma, sagoma spostata di {sposta}: riconosciuta su 30 prove ->", ok)
