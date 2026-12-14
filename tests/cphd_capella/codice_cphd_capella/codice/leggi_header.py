"""Legge intestazione, XML e (se già scaricato) blocco PVP di un CPHD, anche se il file è ancora in download.
Sola lettura. Uso: python -I leggi_header.py file.cphd cartella_uscita"""
import sys, os, re, json
import xml.etree.ElementTree as ET
import numpy as np

f, out = sys.argv[1], sys.argv[2]
size = os.path.getsize(f)
with open(f, "rb") as fh:
    head = fh.read(4096)
end = head.find(b"\f\n")
txt = head[:end].decode("ascii", "replace")
print("== intestazione file"); print(txt)
kv = dict(re.findall(r"^(\w+)\s*:=\s*(.+)$", txt, re.M))
xo, xs = int(kv["XML_BLOCK_BYTE_OFFSET"]), int(kv["XML_BLOCK_SIZE"])
po, ps = int(kv["PVP_BLOCK_BYTE_OFFSET"]), int(kv["PVP_BLOCK_SIZE"])
so, ss = int(kv["SIGNAL_BLOCK_BYTE_OFFSET"]), int(kv["SIGNAL_BLOCK_SIZE"])
print(f"\nbyte sul disco ora: {size:,}   fine attesa del file: {so+ss:,}")
with open(f, "rb") as fh:
    fh.seek(xo); xml = fh.read(xs)
open(os.path.join(out, "cphd_1004.xml"), "wb").write(xml)
root = ET.fromstring(xml)
ns = re.match(r"\{(.*)\}", root.tag).group(1)
N = {"c": ns}
def g(path):
    e = root.find(path, N)
    return None if e is None else (e.text or "").strip()
print("namespace:", ns)
print("\n== CollectionID")
for k in ("CollectorName", "CoreName", "CollectType", "RadarMode/c:ModeType", "RadarMode/c:ModeID", "Classification"):
    print(f"  {k}: {g('c:CollectionID/c:'+k)}")
print("\n== Global")
for k in ("DomainType", "SGN", "Timeline/c:CollectionStart", "Timeline/c:TxTime1", "Timeline/c:TxTime2",
          "FxBand/c:FxMin", "FxBand/c:FxMax", "TOASwath/c:TOAMin", "TOASwath/c:TOAMax"):
    print(f"  {k}: {g('c:Global/c:'+k)}")
print("\n== Data")
for k in ("SignalArrayFormat", "NumBytesPVP", "NumCPHDChannels", "SignalCompressionID"):
    print(f"  {k}: {g('c:Data/c:'+k)}")
chans = []
for ch in root.findall("c:Data/c:Channel", N):
    d = {c.tag.split('}')[1]: (c.text or '').strip() for c in ch}
    chans.append(d); print("  canale:", d)
print("\n== Channel/Parameters")
for p in root.findall("c:Channel/c:Parameters", N):
    for c in p:
        t = c.tag.split('}')[1]
        if len(c) == 0: print(f"  {t}: {(c.text or '').strip()}")
        else: print(f"  {t}: " + ", ".join(f"{x.tag.split('}')[1]}={(x.text or '').strip()}" for x in c if len(x) == 0))
print("\n== SceneCoordinates")
for k in ("EarthModel", "IARP/c:ECF/c:X", "IARP/c:ECF/c:Y", "IARP/c:ECF/c:Z", "IARP/c:LLH/c:Lat", "IARP/c:LLH/c:Lon", "IARP/c:LLH/c:HAE"):
    print(f"  {k}: {g('c:SceneCoordinates/c:'+k)}")
print("\n== ReferenceGeometry")
rg = root.find("c:ReferenceGeometry", N)
if rg is not None:
    for c in rg.iter():
        if len(c) == 0 and c.text and c.text.strip(): print(f"  {c.tag.split('}')[1]}: {c.text.strip()}")
# PVP
print("\n== PVP (campi)")
fmt_map = {"F8": ">f8", "I8": ">i8", "U8": ">u8", "F4": ">f4", "I4": ">i4", "I2": ">i2", "I1": ">i1", "U4": ">u4", "U2": ">u2", "U1": ">u1", "CF16": ">c16", "CF8": ">c8"}
fields = []
for p in root.find("c:PVP", N):
    name = p.tag.split('}')[1]
    off, sz, fm = p.find("c:Offset", N), p.find("c:Size", N), p.find("c:Format", N)
    if name == "AddedPVP":
        name = p.find("c:Name", N).text.strip()
    if off is None: continue
    fields.append((name, int(off.text), int(sz.text), fm.text.strip()))
    print(f"  {name}: offset {off.text} parole, size {sz.text}, formato {fm.text.strip()}")
nb = int(g("c:Data/c:NumBytesPVP")); nv = int(chans[0]["NumVectors"]); nsamp = int(chans[0]["NumSamples"])
print(f"\nvettori {nv:,}  campioni per vettore {nsamp:,}  byte PVP per vettore {nb}  blocco PVP {ps:,} byte (offset {po:,})")
if size < po + nv * nb:
    print("blocco PVP non ancora scaricato"); sys.exit()
with open(f, "rb") as fh:
    fh.seek(po + int(chans[0].get("PVPArrayByteOffset", 0))); raw = np.frombuffer(fh.read(nv * nb), dtype=np.uint8).reshape(nv, nb)
def col(name):
    for n, off, sz, fm in fields:
        if n == name:
            b = raw[:, off*8:(off+sz)*8].copy()
            if fm.startswith(("X=", "A=")):
                parts = [x for x in fm.rstrip(";").split(";")]
                dt = np.dtype([(x.split("=")[0], fmt_map[x.split("=")[1]]) for x in parts])
                a = b.view(dt).reshape(nv)
                return np.stack([a[k] for k in dt.names], axis=1)
            return b.view(fmt_map[fm]).reshape(nv)
    return None
tx, rc = col("TxTime"), col("RcvTime")
dt = np.diff(tx)
print(f"\n== tempi degli impulsi (dal blocco PVP)")
print(f"  TxTime primo {tx[0]:.9f} s  ultimo {tx[-1]:.9f} s  durata {tx[-1]-tx[0]:.6f} s")
print(f"  intervallo fra impulsi: mediana {np.median(dt)*1e6:.4f} us  min {dt.min()*1e6:.4f}  max {dt.max()*1e6:.4f}  -> PRF mediana {1/np.median(dt):.3f} Hz")
print(f"  valori distinti dell'intervallo (arrotondati a 1 ns): {len(np.unique(np.round(dt, 9)))}")
print(f"  impulsi con intervallo > 1,5 volte la mediana (buchi): {(dt > 1.5*np.median(dt)).sum()}")
for name in ("SIGNAL", "AmpSF", "SC0", "SCSS", "FX1", "FX2", "TOA1", "TOA2", "aFDOP", "aFRR1", "aFRR2", "TDTropoSRP", "TDIonoSRP"):
    c = col(name)
    if c is not None: print(f"  {name}: min {c.min():.9g}  max {c.max():.9g}  primo {c[0]:.9g}")
txp, srp = col("TxPos"), col("SRPPos")
if txp is not None and srp is not None:
    r = np.linalg.norm(txp - srp, axis=1)
    print(f"  distanza Tx-SRP: inizio {r[0]:.3f} m  minimo {r.min():.3f} m  fine {r[-1]:.3f} m")
    print(f"  SRP fisso? spostamento massimo {np.abs(srp - srp[0]).max():.6f} m   SRP ECF {srp[0]}")
    v = np.linalg.norm(col('TxVel'), axis=1); print(f"  velocità piattaforma: media {v.mean():.3f} m/s")
np.save(os.path.join(out, "pvp_1004_raw.npy"), raw)
json.dump({"header": kv, "fields": fields, "nv": nv, "nsamp": nsamp}, open(os.path.join(out, "pvp_1004_layout.json"), "w"), indent=1)
