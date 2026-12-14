"""Dove stanno i punti più luminosi dell'immagine attorno al tratto P120-P148 della linea (sola ampiezza)."""
from comune import *
from scipy import ndimage
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
S = Scena("X50")
t = np.arange(NPOS, dtype=float)
L = pixel_linea(t)
A0, A1, R0, R1 = 39900, 40900, 13250, 13800
pot = np.abs(S.leggi(np.array([A0, R0]), np.array([A1, R1])))**2
rms2 = np.median(pot) / np.log(2)                    # potenza media di fondo (mediana di un'esponenziale)
liscia = ndimage.uniform_filter(pot, (5, 5))
print("potenza mediana/ln2 =", f"{rms2:.3e}")
# massimi locali forti
mx = (liscia == ndimage.maximum_filter(liscia, (41, 41))) & (liscia > 30 * rms2)
aa, rr = np.nonzero(mx)
ordine = np.argsort(liscia[aa, rr])[::-1]
for j in ordine[:14]:
    a, r = aa[j] + A0, rr[j] + R0
    # posizione lungo la linea che ha lo stesso range, e scarto in azimut da quella posizione
    p = (GCF5["range"] - r) / (GCF5["range"] - GCF6["range"]) * LUNGHEZZA
    az_linea = GCF5["azimut"] + p / LUNGHEZZA * (GCF6["azimut"] - GCF5["azimut"])
    d = a - az_linea
    print(f"azimut {a} range {r}: {10*np.log10(liscia[aa[j], rr[j]]/rms2):5.1f} dB sul fondo | stesso range di P{p:6.1f} | {d:+7.0f} px di azimut = {d*S.passo[0]:+6.1f} m ({'sud' if d > 0 else 'nord'}) -> quota apparente {abs(d)*0.1003:5.1f} m")
fig, ax = plt.subplots(figsize=(16, 9))
db = 10 * np.log10(ndimage.uniform_filter(pot, (3, 3)) / rms2)
ax.imshow(db.T, cmap="gray", vmin=-5, vmax=30, extent=[A0, A1, R1, R0], aspect=S.passo[1] / S.passo[0] * (A1 - A0) / (R1 - R0) * 0 + 1.0, interpolation="nearest")
ax.plot(L[:, 0], L[:, 1], color="#ff00ff", lw=1)
for i in (100, 110, 120, 131, 137, 143, 148):
    ax.plot(*L[i], "o", color="#ff00ff", ms=3); ax.annotate(f"P{i}", L[i], color="#ff00ff", fontsize=8, xytext=(4, 0), textcoords="offset points")
for s in (-76, 76):
    ax.plot(L[:, 0] + s, L[:, 1], color="#ff00ff", lw=.5, ls=":")
ax.set_xlim(A0, A1); ax.set_ylim(R1, R0); ax.set_xlabel("azimut"); ax.set_ylabel("range")
ax.set_title("Ampiezza X50 attorno al tratto est della linea GCF5-GCF6 (dB sul fondo). Puntinate: le 2 parallele dei fianchi F1")
fig.savefig(QUI / "fig/riflettori_tratto_est.png", dpi=80, bbox_inches="tight")
