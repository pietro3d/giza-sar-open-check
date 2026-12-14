import sys, json, numpy as np
d = sys.argv[1]
lay = json.load(open(d + "/pvp_1004_layout.json"))
raw = np.load(d + "/pvp_1004_raw.npy")
F = lay["fields"]
def col(name, k=0):
    f = [x for x in F if x[0] == name][0]
    off = f[1] * 8 + k * 8
    dt = ">i8" if f[3].startswith("I8") else ">f8"
    return np.ascontiguousarray(raw[:, off:off + 8]).view(dt).ravel()
t = col("TxTime"); sig = col("SIGNAL"); amp = col("AmpSF")
n = len(t)
print("vettori", n, " SIGNAL=0:", int((sig == 0).sum()), " SIGNAL=1:", int((sig == 1).sum()))
z = np.flatnonzero(sig == 0)
if len(z):
    # tratti consecutivi
    br = np.flatnonzero(np.diff(z) > 1)
    st = np.r_[z[0], z[br + 1]]; en = np.r_[z[br], z[-1]]
    print("tratti senza segnale:", len(st))
    for a, b in list(zip(st, en))[:12]:
        print(f"   indici {a}-{b}  ({b - a + 1} vettori)  t {t[a]:.4f}-{t[b]:.4f} s")
    print("AmpSF sui vettori SIGNAL=0: min", amp[z].min(), "max", amp[z].max())
v = sig == 1
print("AmpSF sui vettori validi: min", amp[v].min(), "max", amp[v].max(), "mediana", np.median(amp[v]))
dt = np.diff(t)
print("PRF media", (n - 1) / (t[-1] - t[0]), "Hz")
# andamento dell'intervallo nel tempo: media su 20 blocchi
bl = np.array_split(dt, 20)
print("intervallo medio (us) in 20 blocchi di tempo:")
print("  ", " ".join(f"{b.mean()*1e6:.3f}" for b in bl))
u, c = np.unique(np.round(dt * 1e9).astype(np.int64), return_counts=True)
o = np.argsort(-c)[:8]
print("intervalli più frequenti (ns: conteggio):", ", ".join(f"{u[i]}: {c[i]}" for i in o))
# cambi di intervallo: quante volte cambia e lunghezza dei tratti a intervallo costante
ch = np.flatnonzero(np.abs(np.diff(dt)) > 2e-9)
print("cambi di intervallo (>2 ns):", len(ch), " tratto costante medio:", (n - 1) / (len(ch) + 1), "impulsi")
# risoluzione in frequenza lenta e Nyquist
T = t[-1] - t[0]
print(f"durata {T:.6f} s  risoluzione 1/T {1/T:.5f} Hz  Nyquist circa {0.5*(n-1)/T:.1f} Hz")
# distanza e R/V
tx = np.stack([col("TxPos", k) for k in range(3)], 1); vel = np.stack([col("TxVel", k) for k in range(3)], 1)
srp = np.stack([col("SRPPos", k) for k in range(3)], 1)
R = np.linalg.norm(tx - srp, axis=1); V = np.linalg.norm(vel, axis=1)
i0 = R.argmin()
print(f"distanza minima {R[i0]:.3f} m a t {t[i0]:.4f} s  velocità lì {V[i0]:.3f} m/s  R/V {R[i0]/V[i0]:.3f} s")
# angolo di vista spazzato (angolo fra le linee di vista primo e ultimo impulso)
u0 = (tx[0] - srp[0]) / R[0]; u1 = (tx[-1] - srp[-1]) / R[-1]
print(f"angolo spazzato {np.degrees(np.arccos(np.clip(u0 @ u1, -1, 1))):.4f} gradi")
# rx-tx
tr = col("RcvTime")
print(f"ritardo Rcv-Tx: min {((tr - t).min())*1e3:.4f} ms  max {((tr - t).max())*1e3:.4f} ms")
