"""Passo 2, parti comuni: tempi e posizioni degli impulsi, riferimento locale di Cheope, ritardi.

Solo numpy. Il riferimento locale usa gli stessi numeri della geometria sigillata l'11/10
(centro di Cheope 29,97917982496438 N, 31,134204028499084 E, pavimento a 75,0 m sull'ellissoide,
assi Est, Nord, Su).
"""
import json
import numpy as np

C = 299792458.0
CPHD = "/mnt/d/giza_sar_dati/capella/cphd_1004.cphd"
PVP_RAW = "/mnt/d/giza_sar_dati/capella/derivati/pvp_1004_raw.npy"
LAYOUT = "/home/pietro/giza_sar_per_codex/18_capella_cphd_20261109/pvp_1004_layout.json"
DERIVATI = "/mnt/d/giza_sar_dati/capella/derivati"
SIGNAL_OFFSET = 88491584
NV, NS = 335149, 29160
SC0, SCSS = 9.3e9, 20576.131687242796      # SCSS riletto sotto dal PVP, questo e' solo il valore atteso
FC = 9.6e9
LAM = C / FC
SRP_ECF = np.array([4733374.3517, 2858811.9272, 3168010.2353])
LAT0, LON0, HAE0 = 29.97917982496438, 31.134204028499084, 75.0
A_WGS, F_WGS = 6378137.0, 1 / 298.257223563
E2 = F_WGS * (2 - F_WGS)


def geodetic_to_ecef(lat, lon, h):
    ph, la = np.radians(lat), np.radians(lon)
    n = A_WGS / np.sqrt(1 - E2 * np.sin(ph) ** 2)
    return np.array([(n + h) * np.cos(ph) * np.cos(la), (n + h) * np.cos(ph) * np.sin(la),
                     (n * (1 - E2) + h) * np.sin(ph)])


def enu_basis(lat, lon):
    ph, la = np.radians(lat), np.radians(lon)
    return np.array([[-np.sin(la), np.cos(la), 0.0],
                     [-np.sin(ph) * np.cos(la), -np.sin(ph) * np.sin(la), np.cos(ph)],
                     [np.cos(ph) * np.cos(la), np.cos(ph) * np.sin(la), np.sin(ph)]])


ORIGIN = geodetic_to_ecef(LAT0, LON0, HAE0)
BASIS = enu_basis(LAT0, LON0)            # righe E, N, U in ECEF


def enu_to_ecef(p):
    return ORIGIN + np.atleast_2d(np.asarray(p, float)) @ BASIS


def ecef_to_enu(x):
    return (np.atleast_2d(np.asarray(x, float)) - ORIGIN) @ BASIS.T


class PVP:
    def __init__(self):
        raw = np.load(PVP_RAW)
        lay = json.load(open(LAYOUT))
        fields = lay["fields"]

        def col(name, k=0):
            f = [x for x in fields if x[0] == name][0]
            off = f[1] * 8 + k * 8
            dt = ">i8" if f[3].startswith("I8") else ">f8"
            return np.ascontiguousarray(raw[:, off:off + 8]).view(dt).ravel().astype("i8" if dt == ">i8" else "f8")

        self.tx_t, self.rc_t = col("TxTime"), col("RcvTime")
        self.tx = np.column_stack([col("TxPos", k) for k in range(3)])
        self.rc = np.column_stack([col("RcvPos", k) for k in range(3)])
        self.srp = np.column_stack([col("SRPPos", k) for k in range(3)])
        self.amp = col("AmpSF")
        self.signal = col("SIGNAL")
        self.sc0, self.scss = col("SC0"), col("SCSS")
        self.afdop, self.afrr1, self.afrr2 = col("aFDOP"), col("aFRR1"), col("aFRR2")
        self.t = 0.5 * (self.tx_t + self.rc_t)      # istante di riferimento dell'impulso
        self.valid = self.signal == 1
        self.r_srp = np.linalg.norm(self.tx - self.srp, axis=1) + np.linalg.norm(self.rc - self.srp, axis=1)

    def dtoa(self, p_ecef, idx=slice(None)):
        """Ritardo andata e ritorno del punto meno quello del punto di riferimento, in secondi."""
        p = np.asarray(p_ecef, float)
        r = np.linalg.norm(self.tx[idx] - p, axis=1) + np.linalg.norm(self.rc[idx] - p, axis=1)
        return (r - self.r_srp[idx]) / C


# ---------------------------------------------------------------------------------------------
# Lettura del segnale. CONVENZIONE (passo 2c): il file dichiara SGN = +1, ma con la trasformata
# diretta la scena esce ribaltata attorno al punto di riferimento (correlazione con la SLC 0,698
# contro 0,25 al massimo per le altre tre orientazioni). Quindi si coniuga alla lettura, e da qui in
# poi vale: un punto fermo P da' nell'impulso n il segnale exp(+j 2 pi f_k dTOA_P[n]), con
# dTOA = (andata e ritorno del punto meno andata e ritorno del riferimento) / c.
# ---------------------------------------------------------------------------------------------
def leggi_impulsi(a, b, amp=None, valid=None, path=CPHD, offset=SIGNAL_OFFSET):
    """Impulsi [a, b) come complex64 (b-a, NS), gia' coniugati; se dati, applica AmpSF e azzera i vuoti."""
    raw = np.fromfile(path, dtype=">i2", count=(b - a) * NS * 2, offset=offset + a * NS * 4)
    x = raw.astype(np.float32).reshape(b - a, NS, 2)
    x[..., 1] *= -1.0
    x = x.view(np.complex64)[..., 0]
    if amp is not None:
        s = amp[a:b].astype(np.float32)
        if valid is not None:
            s = s * valid[a:b]
        x *= s[:, None]
    return x


def rampa(a_cicli, ns=NS):
    """exp(-j 2 pi a k), k = 0..ns-1, per ogni riga. a in cicli per campione (float64). Esce complex64.
    Tabella a due livelli: l'argomento si riduce modulo 1 in doppia precisione prima del coseno."""
    a = np.asarray(a_cicli, float)[:, None]
    k0 = np.arange(256)[None, :]
    k1 = np.arange(-(-ns // 256))[None, :] * 256
    p0 = a * k0; p1 = a * k1
    e0 = np.exp(-2j * np.pi * (p0 - np.rint(p0))).astype(np.complex64)
    e1 = np.exp(-2j * np.pi * (p1 - np.rint(p1))).astype(np.complex64)
    return (e1[:, :, None] * e0[:, None, :]).reshape(a.shape[0], -1)[:, :ns]


def fasore(cicli):
    """exp(-j 2 pi x) con x in cicli (float64), ridotto modulo 1 prima."""
    x = np.asarray(cicli, float)
    return np.exp(-2j * np.pi * (x - np.rint(x)))


# assi della SLC nel riferimento locale, misurati dai metadati (passo 2d)
AZ_H = np.array([-0.6210, 0.7838, 0.0])          # azimut: verso NO, orizzontale
RG_H = np.array([0.7838, 0.6210, 0.0])           # distanza al suolo: verso NE, lontano dal radar
SIN_INC = 0.6237                                 # componente orizzontale dell'asse di distanza obliqua


def obliquo_a_enu(rg, az, u=0.0):
    """Punto a quota u la cui posizione nell'immagine (rispetto al centro di Cheope a quota 0) e' circa (rg, az) metri."""
    return az * AZ_H + (rg / SIN_INC) * RG_H + np.array([0.0, 0.0, u])
