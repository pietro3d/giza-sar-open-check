import sys, json, numpy as np
d = sys.argv[1]
lay = json.load(open(d + "/pvp_1004_layout.json")); raw = np.load(d + "/pvp_1004_raw.npy"); F = lay["fields"]
def col(name, k=0):
    f = [x for x in F if x[0] == name][0]; off = f[1] * 8 + k * 8
    return np.ascontiguousarray(raw[:, off:off + 8]).view(">i8" if f[3].startswith("I8") else ">f8").ravel()
t = col("TxTime"); dt = np.diff(t)
ch = np.flatnonzero(np.abs(np.diff(dt)) > 2e-9) + 1      # indice del primo intervallo nuovo
tc = t[ch]
print("cambi:", len(ch))
print("istanti dei primi 10 cambi (s):", np.round(tc[:10], 4))
dd = np.diff(tc)
print("distanza fra cambi (s): min %.5f  mediana %.5f  max %.5f" % (dd.min(), np.median(dd), dd.max()))
print("valori distinti arrotondati a 1 ms:", sorted(set(np.round(dd, 3))))
print("impulsi fra cambi: min %d mediana %d max %d" % (np.diff(ch).min(), np.median(np.diff(ch)), np.diff(ch).max()))
# dentro un tratto l'intervallo è davvero costante?
a, b = ch[10], ch[11]
print("dentro il tratto 11: intervallo min %.3f ns max %.3f ns" % (dt[a:b].min()*1e9, dt[a:b].max()*1e9))
# TOA1/TOA2 cambiano con gli stessi gradini?
toa1 = col("TOA1"); toa2 = col("TOA2")
c1 = np.flatnonzero(np.diff(toa1) != 0) + 1
print("cambi di TOA1:", len(c1), " coincidono con i cambi di cadenza:", int(np.isin(c1, ch + 0).sum()), "(+-1:", int(np.isin(c1, np.r_[ch - 1, ch, ch + 1]).sum()), ")")
print("TOA1 primi valori distinti (us):", np.round(np.unique(toa1)[:6] * 1e6, 4), " n distinti", len(np.unique(toa1)))
print("TOA2-TOA1 (us): min %.4f max %.4f" % ((toa2 - toa1).min()*1e6, (toa2 - toa1).max()*1e6))
amp = col("AmpSF"); ca = np.flatnonzero(np.diff(amp) != 0) + 1
print("cambi di AmpSF:", len(ca), " valori distinti:", len(np.unique(amp)))
if len(ca) < 200: print("  istanti (s):", np.round(t[ca][:12], 4))
