# ÉTER-16: el coordinador que aprende a elegir, con datos reales.
# Regla: claude/laboratorio-eter-16-regla.md (escrita y subida ANTES de este código).
import math, time, json
import numpy as np
import torch, torch.nn as nn
from scipy.signal import resample_poly
from sklearn.metrics import roc_auc_score

torch.set_num_threads(1)
FS, NFFT, HOP, NMEL = 16000, 1024, 512, 64
CTX = 8                      # cuadros de contexto para los predictores
ESPECIALISTAS = ['A', 'C', 'K']
TEMP = 5.0                   # temperatura del softmax (puntos de AUC), fija en la regla
MARGEN_ABST = 2.0            # abstención si la mejor predicción no le saca 2 a la segunda
Z_ABST = 2.0                 # abstención si una señal queda a más de 2 desviaciones de lo visto


# ---------------- ESPECTRO MEL ----------------
def _mel_fb():
    def hz2mel(f): return 2595 * np.log10(1 + f / 700)
    def mel2hz(m): return 700 * (10 ** (m / 2595) - 1)
    pts = mel2hz(np.linspace(hz2mel(0), hz2mel(FS / 2), NMEL + 2))
    bins = np.floor((NFFT + 1) * pts / FS).astype(int)
    fb = np.zeros((NMEL, NFFT // 2 + 1))
    for i in range(NMEL):
        a, b, c = bins[i], bins[i + 1], bins[i + 2]
        if b > a: fb[i, a:b] = (np.arange(a, b) - a) / (b - a)
        if c > b: fb[i, b:c] = (c - np.arange(b, c)) / (c - b)
    return fb


FB = _mel_fb()
VENT = np.hanning(NFFT)


def mel(x):
    """x: señal float a 16 kHz -> (cuadros, 64) en log."""
    n = 1 + (len(x) - NFFT) // HOP
    idx = np.arange(NFFT)[None, :] + HOP * np.arange(n)[:, None]
    S = np.abs(np.fft.rfft(x[idx] * VENT, axis=1)) ** 2
    return np.log(S @ FB.T + 1e-8).astype(np.float32)


# ---------------- DATOS ----------------
def cargar_mimii(ruta_fan, ruta_valve):
    maqs = {}
    for ruta, tipo in ((ruta_fan, 'fan'), (ruta_valve, 'valve')):
        d = np.load(ruta)
        audio = d['audio'].astype(np.float32) / 32768.0
        for mid in np.unique(d['maquina']):
            sel = d['maquina'] == mid
            X = [mel(a) for a in audio[sel]]
            maqs['%s_%s' % (tipo, mid)] = dict(mels=X, y=d['etiqueta'][sel].astype(int))
    return maqs


def cargar_cwru(ruta):
    """Cada carga es una máquina. Sano: archivo 97-100, partido en el tiempo (mitad aprender, mitad examen).
    Fallas: 105-108, 118-121, 130-133 de la misma carga. Clips de 2 s. Igual que el exp 8."""
    d = np.load(ruta)
    meta = json.loads(str(d['meta']))
    por = {}
    for m in meta:
        por.setdefault(m['carga_hp'], {})[m['clase']] = d['f%d' % m['archivo']]
    maqs = {}
    L = 2 * FS
    for hp, dd in sorted(por.items()):
        sano = resample_poly(dd['normal'], 4, 3).astype(np.float32)   # 12 kHz -> 16 kHz
        sano /= (np.std(sano) + 1e-9)
        mitad = len(sano) // 2
        aprender = [mel(sano[i:i + L]) for i in range(0, mitad - L, FS // 2)]
        sanos_ex = [mel(sano[i:i + L]) for i in range(mitad, len(sano) - L + 1, L)]
        fallas = []
        for cl in ('pista_interna', 'bola', 'pista_externa'):
            x = resample_poly(dd[cl], 4, 3).astype(np.float32); x /= (np.std(x) + 1e-9)
            fallas += [mel(x[i:i + L]) for i in range(0, len(x) - L + 1, L)]
        maqs['cwru_%dhp' % hp] = dict(aprender=aprender, examen=sanos_ex + fallas,
                                      y=np.array([0] * len(sanos_ex) + [1] * len(fallas)))
    return maqs


def particion_mimii(maq, semilla, n_aprender=30, n_sanos_ex=30):
    rng = np.random.RandomState(semilla)
    sanos = np.where(maq['y'] == 0)[0]; fallas = np.where(maq['y'] == 1)[0]
    rng.shuffle(sanos)
    ap = sanos[:n_aprender]; ex_s = sanos[n_aprender:n_aprender + n_sanos_ex]
    examen = list(ex_s) + list(fallas)
    return [maq['mels'][i] for i in ap], [maq['mels'][i] for i in examen], np.array([0] * len(ex_s) + [1] * len(fallas))


# ---------------- ESPECIALISTAS (aprenden solo con sanos) ----------------
def _ventanas(X, k):
    out = []
    for m in X:
        if len(m) > k:
            out.append(np.stack([m[i:i + k].reshape(-1) for i in range(len(m) - k + 1)]))
    return np.concatenate(out)


class Gauss:
    """A. Mahalanobis sobre 5 cuadros seguidos (con PCA a 64 dims para que sea estable con 30 clips)."""
    nombre = 'A'

    def aprender(self, X, semilla):
        V = _ventanas(X, 5)
        self.mu = V.mean(0)
        C = np.cov((V - self.mu).T) + 1e-3 * np.eye(V.shape[1])
        w, U = np.linalg.eigh(C)
        self.U, self.w = U[:, -64:], w[-64:]

    def puntuar(self, m):
        V = _ventanas([m], 5) - self.mu
        z = (V @ self.U) / np.sqrt(self.w)
        return float(np.mean(np.sum(z * z, 1)))


class _Predictor:
    """Base de C y K: predice el cuadro siguiente a partir de CTX cuadros; puntaje = error."""

    def _xy(self, X):
        xs, ys = [], []
        for m in X:
            for i in range(len(m) - CTX):
                xs.append(m[i:i + CTX]); ys.append(m[i + CTX])
        return np.stack(xs), np.stack(ys)


class Transformer(_Predictor):
    """C. Transformer pequeño (1 bloque, 4 cabezas, d=64) que predice el cuadro siguiente."""
    nombre = 'C'

    def aprender(self, X, semilla, epocas=20):
        torch.manual_seed(semilla)
        xs, ys = self._xy(X)
        self.mu, self.sd = ys.mean(0), ys.std(0) + 1e-6
        xs = torch.tensor((xs - self.mu) / self.sd); ys = torch.tensor((ys - self.mu) / self.sd)
        d = 64
        self.pos = nn.Parameter(torch.zeros(1, CTX, d))
        self.enc = nn.TransformerEncoderLayer(d, 4, 128, dropout=0.0, batch_first=True)
        self.out = nn.Linear(d, NMEL)
        params = list(self.enc.parameters()) + list(self.out.parameters()) + [self.pos]
        opt = torch.optim.Adam(params, 1e-3)
        n = len(xs)
        for ep in range(epocas):
            perm = torch.randperm(n)
            for i in range(0, n, 256):
                b = perm[i:i + 256]
                loss = ((self.out(self.enc(xs[b] + self.pos)[:, -1]) - ys[b]) ** 2).mean()
                opt.zero_grad(); loss.backward(); opt.step()
        self.n_param = sum(p.numel() for p in params)

    def puntuar(self, m):
        xs, ys = self._xy([m])
        with torch.no_grad():
            x = torch.tensor((xs - self.mu) / self.sd)
            p = self.out(self.enc(x + self.pos)[:, -1]).numpy()
        return float(np.mean((p - (ys - self.mu) / self.sd) ** 2))


class Resonadores(_Predictor):
    """K. Banco de 64 resonadores de segundo orden con geometría AL AZAR fija (el K1 del exp 7),
    aplicados a la secuencia de cuadros mel; lectura: ridge que predice el cuadro siguiente."""
    nombre = 'K'

    def _estados(self, m):
        # cada resonador j: s_j[t] = a_j s_j[t-1] + b_j s_j[t-2] + (e_j · m[t]); energía de los estados
        T = len(m)
        s1 = np.zeros(64); s2 = np.zeros(64); out = np.zeros((T, 64), np.float32)
        ent = m @ self.E
        for t in range(T):
            s = self.a * s1 + self.b * s2 + ent[t]
            s2, s1 = s1, s
            out[t] = s
        return out

    def aprender(self, X, semilla):
        rng = np.random.RandomState(1000 + semilla)
        f0 = rng.uniform(0.02, 0.45, 64) * math.pi      # frecuencias de resonancia (por cuadro)
        q = rng.uniform(0.80, 0.98, 64)                  # amortiguamiento
        self.a, self.b = 2 * q * np.cos(f0), -q * q
        self.E = rng.randn(NMEL, 64).astype(np.float32) / math.sqrt(NMEL)
        mu = np.concatenate(X).mean(0); self.mu = mu
        H, Y = [], []
        for m in X:
            s = self._estados(m - mu)
            H.append(s[CTX - 1:-1]); Y.append((m - mu)[CTX:])
        H, Y = np.concatenate(H), np.concatenate(Y)
        H = np.hstack([H, np.ones((len(H), 1))])
        self.W = np.linalg.solve(H.T @ H + 1.0 * np.eye(H.shape[1]), H.T @ Y)
        self.sd = Y.std(0) + 1e-6
        self.n_param = 64 * 2 + NMEL * 64 + self.W.size

    def puntuar(self, m):
        s = self._estados(m - self.mu)
        H = np.hstack([s[CTX - 1:-1], np.ones((len(s) - CTX, 1))])
        p = H @ self.W
        return float(np.mean(((p - (m - self.mu)[CTX:]) / self.sd) ** 2))


FABRICA = {'A': Gauss, 'C': Transformer, 'K': Resonadores}


def entrenar_especialistas(aprender, semilla):
    esp, costo = {}, {}
    for n, F in FABRICA.items():
        e = F(); t0 = time.perf_counter(); e.aprender(aprender, semilla)
        esp[n] = e; costo[n] = dict(entreno=time.perf_counter() - t0)
    return esp, costo


def puntuar_todos(esp, examen, costo=None):
    P = {}
    for n, e in esp.items():
        t0 = time.perf_counter()
        P[n] = np.array([e.puntuar(m) for m in examen])
        if costo is not None:
            costo[n]['clip_ms'] = 1000 * (time.perf_counter() - t0) / len(examen)
    return P


def auc(p, y):
    return 100 * roc_auc_score(y, p)


def rangos(p):
    r = np.empty(len(p)); r[np.argsort(p)] = np.arange(len(p)); return r / max(len(p) - 1, 1)


# ---------------- SEÑALES DEL COORDINADOR (solo con los sanos de aprendizaje) ----------------
NOMBRES_SENALES = (['curtosis', 'cresta', 'pendiente', 'variab', 'centroide'] +
                   ['%s_%s' % (n, k) for n in ESPECIALISTAS for k in ('media', 'disp')] +
                   ['acuerdo_AC', 'acuerdo_AK', 'acuerdo_CK'])


def senales(aprender, semilla, con_caracter=True):
    """Carácter de la señal + autoconsistencia (5 pedazos) + acuerdo entre especialistas."""
    car = []
    for m in aprender:
        e = np.exp(m).sum(1)                           # energía por cuadro
        z = (e - e.mean()) / (e.std() + 1e-9)
        car.append([np.mean(z ** 4), e.max() / (np.sqrt(np.mean(e ** 2)) + 1e-9),
                    np.polyfit(np.arange(NMEL), m.mean(0), 1)[0], np.mean(m.std(0)),
                    float(np.sum(np.arange(NMEL) * np.exp(m).mean(0)) / np.exp(m).mean(0).sum())])
    car = np.mean(car, 0)
    # autoconsistencia: 5 pedazos
    rng = np.random.RandomState(semilla); idx = np.arange(len(aprender)); rng.shuffle(idx)
    pedazos = np.array_split(idx, 5)
    punt = {n: [] for n in ESPECIALISTAS}
    for k in range(5):
        tr = [aprender[i] for j, p in enumerate(pedazos) if j != k for i in p]
        te = [aprender[i] for i in pedazos[k]]
        esp, _ = entrenar_especialistas(tr, semilla * 10 + k)
        P = puntuar_todos(esp, te)
        for n in ESPECIALISTAS:
            punt[n] += list(P[n])
    auto = []
    for n in ESPECIALISTAS:
        p = np.array(punt[n]); auto += [np.log(p.mean() + 1e-9), p.std() / (p.mean() + 1e-9)]
    ac = []
    for a, b in (('A', 'C'), ('A', 'K'), ('C', 'K')):
        ac.append(np.corrcoef(rangos(np.array(punt[a])), rangos(np.array(punt[b])))[0, 1])
    s = np.array(list(car) + auto + ac, float)
    if not con_caracter:
        s[:5] = 0.0
    return s


# ---------------- COORDINADOR APRENDIDO (CA) ----------------
class Coordinador:
    def __init__(self, con_caracter=True, abstencion=True):
        self.con_caracter, self.abstencion = con_caracter, abstencion

    def entrenar(self, S, AUCS):
        """S: (n, señales); AUCS: (n, 3) AUC de cada especialista en desarrollo (ahí sí se usan etiquetas)."""
        S, AUCS = np.asarray(S, float), np.asarray(AUCS, float)
        self.mu, self.sd = S.mean(0), S.std(0) + 1e-9
        Z = np.hstack([(S - self.mu) / self.sd, np.ones((len(S), 1))])
        self.W = np.linalg.solve(Z.T @ Z + 1.0 * np.eye(Z.shape[1]), Z.T @ AUCS)

    def decidir(self, s):
        z = (np.asarray(s, float) - self.mu) / self.sd
        pred = np.append(z, 1.0) @ self.W
        fuera = bool(np.any(np.abs(z) > Z_ABST))
        orden = np.sort(pred)[::-1]
        abst = self.abstencion and (orden[0] - orden[1] < MARGEN_ABST or fuera)
        if abst:
            w = np.array([1.0, 0.0, 0.0])
        else:
            e = np.exp((pred - pred.max()) / TEMP); w = e / e.sum()
        return w, pred, abst

    def mezclar(self, w, P):
        return sum(w[i] * rangos(P[n]) for i, n in enumerate(ESPECIALISTAS))


class Stacking:
    """Un solo peso por especialista para todas las máquinas, aprendido en desarrollo (sin señales)."""

    def entrenar(self, AUCS):
        a = np.asarray(AUCS, float).mean(0)
        e = np.exp((a - a.max()) / TEMP); self.w = e / e.sum()

    def mezclar(self, P):
        return sum(self.w[i] * rangos(P[n]) for i, n in enumerate(ESPECIALISTAS))
