# ÉTER-18: memoria resonante rápida.
# Regla: claude/laboratorio-eter-18-regla.md (escrita, auditada por el teatrero con el Anexo A, y subida ANTES de este código).
# El Transformer C sale de eter16.py SIN CAMBIOS.
#
# Lo nuevo frente al 17:
#   - 32 osciladores de segundo orden SIN acople (cada uno es un filtro lineal; raíces q·e^{±if}, radio q < 0,98).
#   - Se calculan DE UN SOLO GOLPE: convolución causal con su respuesta al impulso h[k] = q^k sin((k+1)f)/sin f, por FFT
#     con relleno de ceros (largo ≥ 2T), en doble precisión. Es el mismo resultado que el paso a paso (se prueba).
#   - Puerta g (64 valores) que ARRANCA EN 0: ficha = m + g ⊙ LayerNorm(proy(s)) + pos.
import math
import numpy as np
import torch, torch.nn as nn

import eter16 as E

torch.set_num_threads(1)
NMEL, CTX = E.NMEL, E.CTX
N_OSC = 32
Q_MIN, Q_MAX = 0.5, 0.98            # Anexo B.1: q = 0,5 + 0,48·sigmoide(q_raw)
F_MIN, F_SPAN = 0.02, 0.43          # Anexo B.2: f = (0,02 + 0,43·sigmoide(f_raw))·π  (radianes por cuadro mel)
FF_C = 128                          # capa interna de C (igual al 16)
FF_R = 112                          # capa interna del Transformer de R18 (achicada para que quepa la memoria resonante)
FF_ANCHO = 146                      # capa interna de C ancho: queda dentro de ±10 % de R18 (Anexo D.4; fijo antes de validar)
EPOCAS, LOTE, LR = 20, 256, 1e-3
PARAM_C = 38144                     # tamaño de C del 16 (se comprueba al correr)
RANGO = (0.9 * PARAM_C, 1.1 * PARAM_C)
TOL_FFT = 1e-4                      # regla, prueba 1
TOL_CAUSAL = 1e-6                   # Anexo B.5
CORTE_CAUSAL = 80                   # Anexo B.5: se cambian los cuadros 80 en adelante


# ---------------- banco de osciladores SIN acople ----------------
class Banco18(nn.Module):
    """s_j[t] = a_j s_j[t-1] + b_j s_j[t-2] + (E·m[t])_j, con a = 2q·cos f, b = −q². Sin matriz G."""

    def __init__(self, semilla):
        super().__init__()
        g = torch.Generator().manual_seed(5000 + semilla)             # misma inicialización que el 17 (Anexo D.2)
        self.f_raw = nn.Parameter(torch.randn(N_OSC, generator=g))
        self.q_raw = nn.Parameter(torch.randn(N_OSC, generator=g))
        self.E = nn.Parameter(torch.randn(NMEL, N_OSC, generator=g) / math.sqrt(NMEL))

    def fq(self):
        f = (F_MIN + F_SPAN * torch.sigmoid(self.f_raw)) * math.pi
        q = Q_MIN + (Q_MAX - Q_MIN) * torch.sigmoid(self.q_raw)
        return f, q

    def respuesta(self, T):
        """Respuesta al impulso (T, 32), doble precisión: h[k] = q^k · sin((k+1) f) / sin f."""
        f, q = self.fq()
        f, q = f.double(), q.double()
        k = torch.arange(T, dtype=torch.float64)[:, None]
        return q[None] ** k * torch.sin((k + 1) * f[None]) / torch.sin(f[None])

    def forward(self, M):
        """M: (clips, T, 64) -> estados (clips, T, 32). Convolución causal por FFT (lineal, no circular)."""
        T = M.shape[1]
        u = M.double() @ self.E.double()                              # entrada en doble precisión (como la referencia)
        n = 1 << int(math.ceil(math.log2(2 * T)))                     # relleno con ceros, largo ≥ 2T (Anexo B.4)
        U = torch.fft.rfft(u, n=n, dim=1)
        H = torch.fft.rfft(self.respuesta(T), n=n, dim=0)
        return torch.fft.irfft(U * H[None], n=n, dim=1)[:, :T].float()

    @torch.no_grad()
    def paso_a_paso(self, M):
        """Referencia: la recursión cuadro por cuadro, en doble precisión, desde estado cero."""
        f, q = self.fq()
        f, q = f.double(), q.double()                                 # mismos f y q que la FFT; a y b en doble precisión
        a, b = 2 * q * torch.cos(f), -q * q
        u = (M.double() @ self.E.double())
        s1 = torch.zeros(M.shape[0], N_OSC, dtype=torch.float64); s2 = torch.zeros_like(s1); out = []
        for t in range(M.shape[1]):
            s = a * s1 + b * s2 + u[:, t]
            s2, s1 = s1, s
            out.append(s)
        return torch.stack(out, 1)


def contar(mods, solo_entrenables=False):
    vistos, n = set(), 0
    for m in mods:
        for p in (m.parameters() if isinstance(m, nn.Module) else [m]):
            if id(p) not in vistos and (p.requires_grad or not solo_entrenables):
                vistos.add(id(p)); n += p.numel()
    return n


def _ventanas_idx(n_clips, T):
    c, i = np.meshgrid(np.arange(n_clips), np.arange(T - CTX), indexing='ij')
    return c.ravel(), i.ravel()


# ---------------- modelos ----------------
class TransformerFF(E._Predictor):
    """C ancho: el C del 16 con la capa interna configurable. Mismo entrenamiento (igual que en el 17)."""

    def __init__(self, ff=FF_ANCHO, nombre='C_ancho'):
        self.ff, self.nombre = ff, nombre
        self.falla_tecnica = False

    def piezas(self):
        return dict(enc=self.enc, out=self.out, pos=self.pos)

    def _construir(self):
        d = 64
        self.pos = nn.Parameter(torch.zeros(1, CTX, d))
        self.enc = nn.TransformerEncoderLayer(d, 4, self.ff, dropout=0.0, batch_first=True)
        self.out = nn.Linear(d, NMEL)

    def aprender(self, X, semilla, epocas=EPOCAS):
        torch.manual_seed(semilla)
        xs, ys = self._xy(X)
        self.mu, self.sd = ys.mean(0), ys.std(0) + 1e-6
        xs = torch.tensor((xs - self.mu) / self.sd); ys = torch.tensor((ys - self.mu) / self.sd)
        self._construir()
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


class Resonante18:
    """R18 y sus controles:
       'R18'            todo aprende, puerta g que arranca en 0
       'R18_placebo'    los estados vienen de OTRO clip sano de aprendizaje de la misma máquina (Anexo D.1)
       'R18_congelado'  f_raw y q_raw al azar (semilla 5000+s), fijos; todo lo demás aprende (Anexo D.2)
       'R18_sin_puerta' g = 1 fijo en entrenamiento y evaluación (Anexo D.3)"""

    def __init__(self, variante='R18'):
        self.nombre = variante
        self.falla_tecnica = False

    def _modelo(self, semilla):
        torch.manual_seed(semilla)
        self.banco = Banco18(semilla)
        self.proy = nn.Linear(N_OSC, 64)
        self.ln = nn.LayerNorm(64)
        sin_puerta = self.nombre == 'R18_sin_puerta'
        self.g = nn.Parameter(torch.ones(64) if sin_puerta else torch.zeros(64), requires_grad=not sin_puerta)
        self.pos = nn.Parameter(torch.zeros(1, CTX, 64))
        self.enc = nn.TransformerEncoderLayer(64, 4, FF_R, dropout=0.0, batch_first=True)
        self.out = nn.Linear(64, NMEL)
        if self.nombre == 'R18_congelado':
            self.banco.f_raw.requires_grad_(False); self.banco.q_raw.requires_grad_(False)
        todo = [self.banco, self.proy, self.ln, self.g, self.pos, self.enc, self.out]
        self.n_param = contar(todo)
        self.n_entrenables = contar(todo, solo_entrenables=True)
        ps, vistos = [], set()
        for m in todo:
            for p in (m.parameters() if isinstance(m, nn.Module) else [m]):
                if p.requires_grad and id(p) not in vistos:
                    vistos.add(id(p)); ps.append(p)
        return ps

    def piezas(self):
        return dict(banco=self.banco, proy=self.proy, ln=self.ln, g=self.g, pos=self.pos, enc=self.enc, out=self.out)

    def _resonante(self, S, cc, k):
        """g ⊙ LayerNorm(proy(s)) se calcula UNA vez por cuadro y luego se reparte en las ventanas
        (mismo resultado que calcularlo dentro de cada ventana, pero sin repetirlo 8 veces)."""
        usados = np.unique(cc[:, 0])
        Rz = torch.zeros(S.shape[0], S.shape[1], 64)
        Rz[usados] = self.g * self.ln(self.proy(S[usados]))
        return Rz[cc, k]

    def _fichas(self, M, S, c, i):
        """M (clips,T,64), S (clips,T,32); ventana de CTX cuadros que termina en i+CTX-1 -> fichas (n,CTX,64)."""
        k = i[:, None] + np.arange(CTX)[None, :]
        cc = c[:, None].repeat(CTX, 1)
        return M[cc, k] + self._resonante(S, cc, k) + self.pos

    def aprender(self, X, semilla, epocas=EPOCAS):
        T = min(len(m) for m in X)
        Xn = np.stack([m[:T] for m in X])
        self.mu = Xn[:, CTX:].reshape(-1, NMEL).mean(0); self.sd = Xn[:, CTX:].reshape(-1, NMEL).std(0) + 1e-6
        M = torch.tensor((Xn - self.mu) / self.sd)                  # solo sanos de aprendizaje (Anexo A.2)
        ps = self._modelo(semilla)
        rng = np.random.RandomState(9000 + semilla)
        # placebo: cada clip recibe los estados de OTRO clip sano (barajado sin puntos fijos), igual que el 17
        self.fuente = np.roll(np.arange(len(X)), 1 + rng.randint(len(X) - 1)) if self.nombre == 'R18_placebo' else np.arange(len(X))
        self.M_apr = M
        c, i = _ventanas_idx(len(X), T)
        n = len(c)
        opt = torch.optim.Adam(ps, LR)
        self.registro = []                                           # Anexo B.3 y C.1: registros por época
        for ep in range(epocas):
            perm = torch.randperm(n).numpy()
            est_max, gnorm_g, contrib, ficha, lotes = 0.0, 0.0, 0.0, 0.0, 0
            for j in range(0, n, LOTE):
                b = perm[j:j + LOTE]
                S = self.banco(M)[self.fuente]
                fichas = self._fichas(M, S, c[b], i[b])
                pred = self.out(self.enc(fichas)[:, -1])
                loss = ((pred - M[c[b], i[b] + CTX]) ** 2).mean()
                if not torch.isfinite(loss):
                    self.falla_tecnica = True                        # Anexo B.3: se marca, no se repite a escoger
                    break
                opt.zero_grad(); loss.backward()
                if self.g.grad is not None:
                    gnorm_g += float(self.g.grad.norm())
                opt.step()
                with torch.no_grad():
                    k = i[b][:, None] + np.arange(CTX)[None, :]; cc = c[b][:, None].repeat(CTX, 1)
                    contrib += float(self._resonante(S.detach(), cc, k).abs().mean())
                    ficha += float(M[cc, k].abs().mean())
                    est_max = max(est_max, float(S.detach().abs().max()))
                lotes += 1
            with torch.no_grad():
                f, q = self.banco.fq(); g = self.g.detach()
                self.registro.append(dict(
                    epoca=ep, q_min=float(q.min()), q_max=float(q.max()), f_min=float(f.min()), f_max=float(f.max()),
                    estado_max=est_max, nan=bool(self.falla_tecnica),
                    g_min=float(g.min()), g_max=float(g.max()), g_media=float(g.mean()), g_norma=float(g.norm()),
                    g_casi_cero=int((g.abs() < 0.01).sum()), g_grad_norma=gnorm_g / max(lotes, 1),
                    contribucion_resonante=contrib / max(lotes, 1), magnitud_ficha=ficha / max(lotes, 1)))
            if self.falla_tecnica:
                break
        self.rng_puntuar = np.random.RandomState(9500 + semilla)

    def valores_finales(self):
        with torch.no_grad():
            f, q = self.banco.fq()
            return dict(f=f.tolist(), q=q.tolist(), g=self.g.detach().tolist(),
                        f_raw=self.banco.f_raw.tolist(), q_raw=self.banco.q_raw.tolist(), E=self.banco.E.tolist())

    def puntuar(self, m):
        if self.falla_tecnica:
            return float('nan')
        x = torch.tensor(((m - self.mu) / self.sd)[None])
        with torch.no_grad():
            if self.nombre == 'R18_placebo':     # estados de un clip sano de aprendizaje, nunca del clip juzgado
                src = self.M_apr[self.rng_puntuar.randint(len(self.M_apr))][None]
                T = min(src.shape[1], x.shape[1]); x = x[:, :T]; S = self.banco(src[:, :T])
            else:
                S = self.banco(x)
            T = x.shape[1]
            c, i = _ventanas_idx(1, T)
            p = self.out(self.enc(self._fichas(x, S, c, i))[:, -1])
            return float(((p - x[0, i + CTX]) ** 2).mean())


MODELOS = ['C', 'C_ancho', 'R18', 'R18_placebo', 'R18_congelado', 'R18_sin_puerta']
RESONANTES = ['R18', 'R18_placebo', 'R18_congelado', 'R18_sin_puerta']


def fabricar(nombre):
    if nombre == 'C':
        return E.Transformer()                       # el C del 16, sin tocar una línea
    if nombre == 'C_ancho':
        return TransformerFF(FF_ANCHO, 'C_ancho')
    return Resonante18(nombre)


# ---------------- pruebas obligatorias (regla + Anexo A) ----------------
def tamanos():
    """Regla, prueba 3 y Anexo D.5: cuenta TODO (entrenables y no entrenables, por pieza)."""
    out = {}
    for n in ['C', 'C_ancho']:
        mdl = E.Transformer() if n == 'C' else fabricar(n)
        ff = FF_C if n == 'C' else mdl.ff
        enc = nn.TransformerEncoderLayer(64, 4, ff, dropout=0.0, batch_first=True)
        piezas = dict(enc=enc, out=nn.Linear(64, NMEL), pos=nn.Parameter(torch.zeros(1, CTX, 64)))
        out[n] = dict(total=contar(piezas.values()), entrenables=contar(piezas.values(), True),
                      piezas={k: contar([v]) for k, v in piezas.items()})
    for n in RESONANTES:
        mdl = fabricar(n); mdl._modelo(0)
        out[n] = dict(total=mdl.n_param, entrenables=mdl.n_entrenables,
                      piezas={k: dict(total=contar([v]), entrenables=contar([v], True)) for k, v in mdl.piezas().items()})
    malos = {n: v['total'] for n, v in out.items() if not (RANGO[0] <= v['total'] <= RANGO[1])}
    if out['C']['total'] != PARAM_C:
        malos['C_distinto_al_16'] = out['C']['total']
    r18 = out['R18']['total']
    if not (0.9 * r18 <= out['C_ancho']['total'] <= 1.1 * r18):       # Anexo D.4
        malos['C_ancho_vs_R18'] = out['C_ancho']['total']
    return out, malos


def _error_relativo(b, M):
    """Por oscilador: máx_t |FFT − paso a paso| / máx_t |paso a paso|; se devuelve el peor de todos."""
    with torch.no_grad():
        rapido = b(M).double(); ref = b.paso_a_paso(M)
    num = (rapido - ref).abs().amax(dim=(0, 1)); den = ref.abs().amax(dim=(0, 1)).clamp_min(1e-12)
    return float((num / den).max())


def prueba_fft(n_bancos=100, semilla=0, largos=(311, 150, 1244), bancos_extra=()):
    """Regla prueba 1 + Anexo B.4: 100 bancos al azar, clips al azar de 3 largos (uno 4 veces más largo),
    f y q en los bordes de su rango, y (si se dan) los bancos aprendidos al final de la validación."""
    rng = np.random.RandomState(semilla); peor = 0.0
    bancos = []
    for k in range(n_bancos):
        b = Banco18(20_000 + k)
        with torch.no_grad():
            b.f_raw.copy_(torch.tensor(rng.randn(N_OSC) * 3)); b.q_raw.copy_(torch.tensor(rng.randn(N_OSC) * 3))
        bancos.append(b)
    for fr in (-30.0, 30.0):                                     # bordes: f mínimo/máximo × q mínimo/máximo
        for qr in (-30.0, 30.0):
            b = Banco18(30_000)
            with torch.no_grad():
                b.f_raw.fill_(fr); b.q_raw.fill_(qr)
            bancos.append(b)
    bancos += list(bancos_extra)
    for b in bancos:
        for T in largos:
            M = torch.tensor(rng.randn(2, T, NMEL).astype(np.float32))
            peor = max(peor, _error_relativo(b, M))
    return peor < TOL_FFT, peor, len(bancos)


def prueba_causalidad(semilla=0, T=311):
    """Anexo B.5: si se cambian los cuadros 80 en adelante, los estados (y las predicciones) de 0 a 79 no cambian."""
    rng = np.random.RandomState(semilla)
    M = torch.tensor(rng.randn(3, T, NMEL).astype(np.float32))
    M2 = M.clone(); M2[:, CORTE_CAUSAL:] = torch.tensor(rng.randn(3, T - CORTE_CAUSAL, NMEL).astype(np.float32) * 5)
    b = Banco18(semilla)
    with torch.no_grad():
        d_banco = float((b(M)[:, :CORTE_CAUSAL] - b(M2)[:, :CORTE_CAUSAL]).abs().max())
    # modelo completo, con la puerta abierta (g = 1) para que la memoria resonante sí pese
    r = Resonante18('R18'); r._modelo(semilla)
    with torch.no_grad():
        r.g.fill_(1.0)
        c, i = _ventanas_idx(3, T)
        sel = i + CTX - 1 < CORTE_CAUSAL                          # ventanas que solo ven cuadros 0..79
        p1 = r.out(r.enc(r._fichas(M, r.banco(M), c[sel], i[sel]))[:, -1])
        p2 = r.out(r.enc(r._fichas(M2, r.banco(M2), c[sel], i[sel]))[:, -1])
        d_modelo = float((p1 - p2).abs().max())
        # control: la prueba sí detecta cambios (ventanas que ven el cuadro 80 cambian)
        sel_f = i + CTX - 1 >= CORTE_CAUSAL
        q1 = r.out(r.enc(r._fichas(M, r.banco(M), c[sel_f], i[sel_f]))[:, -1])
        q2 = r.out(r.enc(r._fichas(M2, r.banco(M2), c[sel_f], i[sel_f]))[:, -1])
        d_control = float((q1 - q2).abs().max())
    ok = d_banco < TOL_CAUSAL and d_modelo < TOL_CAUSAL and d_control > 1e-3
    return ok, d_banco, d_modelo, d_control


def prueba_estabilidad(n_bancos=1000, pasos=10000, semilla=0):
    """Regla prueba 2: 1.000 bancos al azar (incluidos q en el borde) × 10.000 pasos con entrada al azar;
    ningún estado puede crecer sin límite, y el radio (= q) nunca pasa de 0,98."""
    rng = np.random.RandomState(semilla)
    A, B, Es, radios = [], [], [], []
    for k in range(n_bancos):
        b = Banco18(10_000 + k)
        with torch.no_grad():
            b.f_raw.copy_(torch.tensor(rng.randn(N_OSC) * 3))
            b.q_raw.copy_(torch.tensor(rng.randn(N_OSC) * 3 + (30.0 if k % 10 == 0 else 0.0)))   # 1 de cada 10: q ≈ 0,98
            f, q = b.fq()
            A.append((2 * q * torch.cos(f)).double().numpy()); B.append((-q * q).double().numpy())
            Es.append(b.E.double().numpy()); radios.append(float(q.max()))
    A, B, Es = np.stack(A), np.stack(B), np.stack(Es)
    s1 = np.zeros((n_bancos, N_OSC)); s2 = np.zeros_like(s1); mx = np.zeros(n_bancos)
    for t in range(pasos):
        u = np.einsum('bm,bmo->bo', rng.randn(n_bancos, NMEL), Es)
        s = A * s1 + B * s2 + u
        s2, s1 = s1, s
        mx = np.maximum(mx, np.abs(s).max(1))
    peor_radio, peor_estado = float(max(radios)), float(mx.max())
    ok = peor_radio <= Q_MAX + 1e-6 and np.isfinite(peor_estado) and peor_estado < 1e4
    return ok, peor_radio, peor_estado


def banco_desde(valores):
    """Rehace un banco con los f_raw, q_raw y E guardados (para la prueba FFT con parámetros aprendidos)."""
    b = Banco18(0)
    with torch.no_grad():
        b.f_raw.copy_(torch.tensor(valores['f_raw'])); b.q_raw.copy_(torch.tensor(valores['q_raw']))
        b.E.copy_(torch.tensor(valores['E']))
    return b
