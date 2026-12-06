# ÉTER-17: el Transformer resonante.
# Regla: claude/laboratorio-eter-17-regla.md (escrita y subida ANTES de este código, con el Anexo A del teatrero).
# El Transformer C y los Resonadores K salen de eter16.py SIN CAMBIOS.
import math, time
import numpy as np
import torch, torch.nn as nn

import eter16 as E

torch.set_num_threads(1)
NMEL, CTX = E.NMEL, E.CTX
N_OSC = 32                  # osciladores de segundo orden
RHO_MAX = 0.99              # radio espectral máximo del sistema acoplado completo (Anexo A.1)
Q_MAX = 0.98                # amortiguamiento máximo de cada oscilador (por debajo de RHO_MAX)
FF_R = 112                  # capa interna del Transformer de R (achicada para que quepan los osciladores)
FF_C = 128                  # capa interna de C (igual al 16)
FF_ANCHO = 154              # capa interna de C ancho (mismo tamaño que R)
EPOCAS, LOTE, LR = 20, 256, 1e-3
PARAM_C = 38144             # tamaño de C del 16 (se comprueba al correr)
RANGO = (0.9 * PARAM_C, 1.1 * PARAM_C)


# ---------------- banco de osciladores acoplados ----------------
class Banco(nn.Module):
    """s[t] = a⊙s[t-1] + b⊙s[t-2] + E·m[t] + G·s[t-1], con a = 2q·cos f, b = −q²."""

    def __init__(self, semilla, acople=True):
        super().__init__()
        g = torch.Generator().manual_seed(5000 + semilla)
        self.f_raw = nn.Parameter(torch.randn(N_OSC, generator=g))
        self.q_raw = nn.Parameter(torch.randn(N_OSC, generator=g))
        self.E = nn.Parameter(torch.randn(NMEL, N_OSC, generator=g) / math.sqrt(NMEL))
        G0 = torch.randn(N_OSC, N_OSC, generator=g) * (0.05 / math.sqrt(N_OSC)) if acople else torch.zeros(N_OSC, N_OSC)
        self.G = nn.Parameter(G0)
        self.acople = acople

    def coef(self):
        f = (0.02 + 0.43 * torch.sigmoid(self.f_raw)) * math.pi
        q = 0.5 + (Q_MAX - 0.5) * torch.sigmoid(self.q_raw)
        return 2 * q * torch.cos(f), -q * q

    def transicion(self):
        """Matriz 64x64 del sistema completo: [s[t]; s[t-1]] = T·[s[t-1]; s[t-2]] + entrada."""
        a, b = self.coef()
        G = self.G if self.acople else torch.zeros_like(self.G)
        arriba = torch.cat([torch.diag(a) + G, torch.diag(b)], 1)
        abajo = torch.cat([torch.eye(N_OSC), torch.zeros(N_OSC, N_OSC)], 1)
        return torch.cat([arriba, abajo], 0)

    @torch.no_grad()
    def radio(self):
        return float(torch.linalg.eigvals(self.transicion()).abs().max())

    @torch.no_grad()
    def proyectar(self):
        """Anexo A.1: si el radio espectral pasa de RHO_MAX, se reescala G (bisección) hasta dejarlo en RHO_MAX."""
        if not self.acople:
            self.G.zero_()
            return self.radio()
        r = self.radio()
        if r <= RHO_MAX:
            return r
        G0 = self.G.clone(); lo, hi = 0.0, 1.0
        for _ in range(30):
            c = (lo + hi) / 2; self.G.copy_(G0 * c)
            if self.radio() <= RHO_MAX:
                lo = c
            else:
                hi = c
        self.G.copy_(G0 * lo)
        return self.radio()

    def forward(self, M):
        """M: (clips, T, 64) normalizado -> estados (clips, T, 32), causales (solo pasado)."""
        a, b = self.coef()
        G = self.G if self.acople else torch.zeros_like(self.G)
        ent = M @ self.E
        s1 = torch.zeros(M.shape[0], N_OSC); s2 = torch.zeros_like(s1); out = []
        for t in range(M.shape[1]):
            s = a * s1 + b * s2 + ent[:, t] + s1 @ G.T
            s2, s1 = s1, s
            out.append(s)
        return torch.stack(out, 1)


def contar(mods):
    vistos, n = set(), 0
    for m in mods:
        for p in (m.parameters() if isinstance(m, nn.Module) else [m]):
            if id(p) not in vistos:
                vistos.add(id(p)); n += p.numel()
    return n


def _ventanas_idx(n_clips, T):
    c, i = np.meshgrid(np.arange(n_clips), np.arange(T - CTX), indexing='ij')
    return c.ravel(), i.ravel()


# ---------------- modelos ----------------
class TransformerFF(E._Predictor):
    """C del 16 con la capa interna configurable (FF_C = el C original; FF_ANCHO = C ancho). Mismo entrenamiento."""

    def __init__(self, ff=FF_C, nombre='C'):
        self.ff, self.nombre = ff, nombre

    def aprender(self, X, semilla, epocas=EPOCAS):
        torch.manual_seed(semilla)
        xs, ys = self._xy(X)
        self.mu, self.sd = ys.mean(0), ys.std(0) + 1e-6
        xs = torch.tensor((xs - self.mu) / self.sd); ys = torch.tensor((ys - self.mu) / self.sd)
        d = 64
        self.pos = nn.Parameter(torch.zeros(1, CTX, d))
        self.enc = nn.TransformerEncoderLayer(d, 4, self.ff, dropout=0.0, batch_first=True)
        self.out = nn.Linear(d, NMEL)
        params = list(self.enc.parameters()) + list(self.out.parameters()) + [self.pos]
        opt = torch.optim.Adam(params, LR)
        n = len(xs)
        for ep in range(epocas):
            perm = torch.randperm(n)
            for i in range(0, n, LOTE):
                b = perm[i:i + LOTE]
                loss = ((self.out(self.enc(xs[b] + self.pos)[:, -1]) - ys[b]) ** 2).mean()
                opt.zero_grad(); loss.backward(); opt.step()
        self.n_param = contar([self.enc, self.out, self.pos])

    def puntuar(self, m):
        xs, ys = self._xy([m])
        with torch.no_grad():
            p = self.out(self.enc(torch.tensor((xs - self.mu) / self.sd) + self.pos)[:, -1]).numpy()
        return float(np.mean((p - (ys - self.mu) / self.sd) ** 2))


class Resonante:
    """R: Transformer resonante. Variantes: 'R' (todo aprende), 'R_congelado' (banco al azar fijo),
    'R_sin_acople' (G = 0), 'R_placebo' (los estados vienen de otro clip sano)."""

    def __init__(self, variante='R'):
        self.nombre = variante

    def _modelo(self, semilla):
        self.banco = Banco(semilla, acople=(self.nombre != 'R_sin_acople'))
        self.proy = nn.Linear(N_OSC, 64)
        self.ln = nn.LayerNorm(64)                                   # Anexo A.2
        self.pos = nn.Parameter(torch.zeros(1, CTX, 64))
        self.enc = nn.TransformerEncoderLayer(64, 4, FF_R, dropout=0.0, batch_first=True)
        self.out = nn.Linear(64, NMEL)
        self.n_param = contar([self.banco, self.proy, self.ln, self.pos, self.enc, self.out])
        entrenables = [self.proy, self.ln, self.pos, self.enc, self.out]
        if self.nombre == 'R_congelado':
            for p in self.banco.parameters():
                p.requires_grad_(False)
        else:
            entrenables.append(self.banco)
        ps, vistos = [], set()
        for m in entrenables:
            for p in (m.parameters() if isinstance(m, nn.Module) else [m]):
                if p.requires_grad and id(p) not in vistos:
                    vistos.add(id(p)); ps.append(p)
        if self.nombre == 'R_sin_acople':
            ps = [p for p in ps if p is not self.banco.G]
        return ps

    def _fichas(self, M, S, c, i):
        """M (clips,T,64), S (clips,T,32); ventana de CTX cuadros que termina en i+CTX-1 -> fichas (n,CTX,64)."""
        k = i[:, None] + np.arange(CTX)[None, :]
        cc = c[:, None].repeat(CTX, 1)
        return M[cc, k] + self.ln(self.proy(S[cc, k])) + self.pos

    def aprender(self, X, semilla, epocas=EPOCAS):
        torch.manual_seed(semilla)
        T = min(len(m) for m in X)
        Xn = np.stack([m[:T] for m in X])
        self.mu = Xn[:, CTX:].reshape(-1, NMEL).mean(0); self.sd = Xn[:, CTX:].reshape(-1, NMEL).std(0) + 1e-6
        M = torch.tensor((Xn - self.mu) / self.sd)                  # solo sanos de aprendizaje (Anexo A.2)
        ps = self._modelo(semilla)
        self.banco.proyectar()
        rng = np.random.RandomState(9000 + semilla)
        # placebo: cada clip recibe los estados de OTRO clip sano (barajado sin puntos fijos)
        self.fuente = np.roll(np.arange(len(X)), 1 + rng.randint(len(X) - 1)) if self.nombre == 'R_placebo' else np.arange(len(X))
        self.M_apr = M
        c, i = _ventanas_idx(len(X), T)
        n = len(c)
        opt = torch.optim.Adam(ps, LR)
        self.radio_max = 0.0
        for ep in range(epocas):
            perm = torch.randperm(n).numpy()
            for j in range(0, n, LOTE):
                b = perm[j:j + LOTE]
                S = self.banco(M)[self.fuente]
                pred = self.out(self.enc(self._fichas(M, S, c[b], i[b]))[:, -1])
                loss = ((pred - M[c[b], i[b] + CTX]) ** 2).mean()
                opt.zero_grad(); loss.backward(); opt.step()
                self.radio_max = max(self.radio_max, self.banco.proyectar())
        self.rng_puntuar = np.random.RandomState(9500 + semilla)

    def puntuar(self, m):
        x = torch.tensor(((m - self.mu) / self.sd)[None])
        with torch.no_grad():
            if self.nombre == 'R_placebo':      # estados de un clip sano de aprendizaje, no del clip que se juzga
                src = self.M_apr[self.rng_puntuar.randint(len(self.M_apr))][None]
                T = min(src.shape[1], x.shape[1]); x = x[:, :T]; S = self.banco(src[:, :T])
            else:
                S = self.banco(x)
            T = x.shape[1]
            c, i = _ventanas_idx(1, T)
            p = self.out(self.enc(self._fichas(x, S, c, i))[:, -1])
            return float(((p - x[0, i + CTX]) ** 2).mean())


MODELOS = ['C', 'C_ancho', 'R', 'R_congelado', 'R_sin_acople', 'R_placebo', 'K']


def fabricar(nombre):
    if nombre == 'C':
        return E.Transformer()                       # el C del 16, sin tocar una línea
    if nombre == 'C_ancho':
        return TransformerFF(FF_ANCHO, 'C_ancho')
    if nombre == 'K':
        return E.Resonadores()
    return Resonante(nombre)


def tamanos():
    """Anexo A.3: cuenta todo y se detiene si algún modelo comparable sale del ±10 % de C."""
    out = {}
    for n in ['C_ancho', 'R', 'R_congelado', 'R_sin_acople', 'R_placebo']:
        mdl = fabricar(n)
        if isinstance(mdl, Resonante):
            mdl._modelo(0); out[n] = mdl.n_param
        else:
            enc = nn.TransformerEncoderLayer(64, 4, mdl.ff, dropout=0.0, batch_first=True)
            out[n] = contar([enc, nn.Linear(64, NMEL), nn.Parameter(torch.zeros(1, CTX, 64))])
    enc = nn.TransformerEncoderLayer(64, 4, FF_C, dropout=0.0, batch_first=True)
    out['C'] = contar([enc, nn.Linear(64, NMEL), nn.Parameter(torch.zeros(1, CTX, 64))])
    malos = {n: v for n, v in out.items() if not (RANGO[0] <= v <= RANGO[1])}
    return out, malos


def prueba_estabilidad(n_bancos=1000, pasos=10000, semilla=0):
    """Anexo A.1: 1.000 bancos al azar (G grande a propósito, luego proyectado), cada uno simulado 10.000 pasos con
    entrada al azar; ningún estado puede crecer sin límite."""
    rng = np.random.RandomState(semilla)
    Ts, Es, radios = [], [], []
    for k in range(n_bancos):
        b = Banco(10_000 + k)
        with torch.no_grad():
            b.f_raw.copy_(torch.randn(N_OSC) * 3); b.q_raw.copy_(torch.randn(N_OSC) * 3)
            b.G.copy_(torch.randn(N_OSC, N_OSC) * float(rng.uniform(0.01, 1.0)))
            radios.append(b.proyectar())
            Ts.append(b.transicion().numpy()); Es.append(b.E.numpy())
    Ts = np.stack(Ts).astype(np.float64); Es = np.stack(Es).astype(np.float64)
    x = np.zeros((n_bancos, 2 * N_OSC)); mx = np.zeros(n_bancos)
    for t in range(pasos):
        u = np.einsum('bm,bmo->bo', rng.randn(n_bancos, NMEL), Es)
        x = np.einsum('bij,bj->bi', Ts, x); x[:, :N_OSC] += u
        mx = np.maximum(mx, np.abs(x).max(1))
    peor_radio, peor_estado = float(max(radios)), float(mx.max())
    ok = peor_radio <= RHO_MAX + 1e-6 and np.isfinite(peor_estado) and peor_estado < 1e4
    return ok, peor_radio, peor_estado
