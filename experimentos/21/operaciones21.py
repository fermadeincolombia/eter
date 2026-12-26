# ÉTER-21 v0.15: estimación estática posterior a la evaluación. Operaciones por clip y por pasada de inferencia.
# Solo aritmética sobre tamaños: no carga modelos, puntajes, audio ni etiquetas. Python sin librerías. Uso: python -I -B operaciones21.py
import json, math, random
NMEL, CTX, OSC, D, CAB, K, PRED, FFT_MEL, BINS = 64, 8, 32, 64, 4, 311, 32, 1024, 513
FF = {'B': 112, 'C': 112, 'CN': 112, 'C0': 112, 'A': 146}
RES = ('B', 'C', 'CN', 'C0')
def cuadros(muestras): return 1 + (muestras - 1024) // 512
def largo_fft(T): return 1 << int(math.ceil(math.log2(2 * max(T, K))))
def capa(ff, W):                                         # nn.TransformerEncoderLayer(64, 4, ff): las 8 posiciones de cada ventana
    mac = dict(qkv=W * CTX * D * 3 * D, atencion=2 * W * CAB * CTX * CTX * (D // CAB), salida_atencion=W * CTX * D * D, capa_interna=2 * W * CTX * D * ff)
    flop = dict(sesgos_transformer=W * CTX * (3 * D + D + ff + D), sumas_residuales=2 * W * CTX * D)
    return mac, flop
def tronco(m, T):
    W = T - CTX; mac, flop = capa(FF[m], W)
    if m in RES:
        mac = dict(entrada_osciladores=T * NMEL * OSC, proyeccion=T * OSC * D, **mac)
        flop = dict(sesgo_proyeccion=T * D, puerta=T * D, fichas=2 * W * CTX * D, **flop)
    else: flop = dict(fichas=W * CTX * D, **flop)
    return mac, flop
def inferencia(m, T):
    """normalizar + pasada(s) + error + puntaje, como errores() y puntaje(). El espectro mel va aparte."""
    W = T - CTX; p = {}
    mac, flop = tronco(m, T)
    if m == 'B': mac['cabeza_mel'] = W * D * NMEL; flop['sesgo_cabeza'] = W * NMEL
    else: mac['predictor'] = W * (D * PRED + PRED * D); flop['sesgo_predictor'] = W * (PRED + D)
    p['theta'] = (mac, flop)
    if m != 'B':
        mac, flop = tronco(m, T); flop['LN0'] = W * (6 * D + 2); p['xi'] = (mac, flop)
    p['comun'] = ({}, dict(normalizar=2 * T * NMEL, error_cuadratico=2 * W * D, puntaje=3 * W * D))
    return p
def mel(T): return dict(MAC=T * BINS * NMEL, FLOP=T * (1024 + BINS + NMEL))
def nc(m, T):                                            # lo que se cuenta en veces, no en operaciones
    pas = 1 if m == 'B' else 2; n = largo_fft(T)
    if m not in RES: return dict(largo_fft=0, transformadas=0, productos_complejos=0)
    return dict(largo_fft=n, transformadas=pas * 3 * OSC, productos_complejos=pas * (n // 2 + 1) * OSC)
def suma(x): return sum(x.values())
def parametros(m):
    enc = 4 * (D * D + D) + D * FF[m] + FF[m] + FF[m] * D + D + 2 * 2 * D
    t = enc + CTX * D + ((NMEL * OSC + OSC * D + D + 2 * D + D) if m in RES else 0)
    return dict(gradiente=t + (D * NMEL + NMEL if m == 'B' else D * PRED + PRED + PRED * D + D), ema=0 if m == 'B' else t, fijos=2 * OSC if m in RES else 0)
# ---- comprobación: el mismo recorrido con números de verdad y contadores en cada multiplicación acumulada y en cada operación suelta
class Cta: mac = flop = 0
def mm(A, B):                                            # A (n,k) por B (k,p)
    k = len(B); cols = list(zip(*B)); out = []
    for a in A:
        f = []
        for b in cols:
            s = 0.0
            for i in range(k): s += a[i] * b[i]; Cta.mac += 1
            f.append(s)
        out.append(f)
    return out
def az(n, p): return [[random.gauss(0, .1) for _ in range(p)] for _ in range(n)]
def op(A, B, f):
    out = [[f(x, y) for x, y in zip(a, b)] for a, b in zip(A, B)]; Cta.flop += sum(map(len, out)); return out
def mas(A, B): return op(A, B, lambda x, y: x + y)
def lineal(A, p): return mas(mm(A, az(len(A[0]), p)), az(1, p) * len(A))
def traza(m, T):
    random.seed(0); Cta.mac = Cta.flop = 0; W = T - CTX; X = op(op(az(T, NMEL), az(T, NMEL), lambda a, b: a - b), [[1.] * NMEL] * T, lambda a, b: a / b)
    def pasada():
        if m in RES:
            S = mm(X, az(NMEL, OSC)); Rz = op(lineal(S, D), az(T, D), lambda a, b: a * b)
        out = []
        for i in range(W):
            x = X[i:i + CTX]
            if m in RES: x = mas(x, Rz[i:i + CTX])
            x = mas(x, az(CTX, D)); q = lineal(x, 3 * D); h = D // CAB; juntas = [[] for _ in range(CTX)]
            for c in range(CAB):
                Q, Ks, V = ([f[o + c * h:o + (c + 1) * h] for f in q] for o in (0, D, 2 * D))
                P = mm(Q, [list(z) for z in zip(*Ks)])
                for j, f in enumerate(mm(P, V)): juntas[j] += f
            x = mas(x, lineal(juntas, D)); x = mas(x, lineal(lineal(x, FF[m]), D)); out.append(x[-1])
        return out
    h = pasada()
    if m == 'B': a, z = lineal(h, NMEL), az(W, NMEL)
    else:
        a = lineal(lineal(h, PRED), D); z = []
        for v in pasada():
            s = 0.0
            for i, x in enumerate(v): s = x if i == 0 else s + x; Cta.flop += i > 0
            me = s / D; Cta.flop += 1; d1 = [x - me for x in v]; Cta.flop += D; c2 = [x * x for x in d1]; Cta.flop += D
            s = 0.0
            for i, x in enumerate(c2): s = x if i == 0 else s + x; Cta.flop += i > 0
            r = math.sqrt(s / D + 1e-5); Cta.flop += 3; d2 = [x - me for x in v]; Cta.flop += D; z.append([x / r for x in d2]); Cta.flop += D
    e = op(a, z, lambda x, y: x - y); e = op(e, e, lambda x, y: x * y)
    e = op(op(e, az(W, D), lambda x, y: x - y), [[1.] * D] * W, lambda x, y: x / y); s = None
    for f in e:
        for x in f:
            if s is None: s = x
            else: s += x; Cta.flop += 1
    s / (W * D); Cta.flop += 1
    return Cta.mac, Cta.flop
if __name__ == '__main__':
    o = dict(parametros={m: parametros(m) for m in FF}, comprobacion={}, clips={})
    for m in ('B', 'C', 'A'):
        for T in (9, 12):
            p = inferencia(m, T); f = (sum(suma(v[0]) for v in p.values()), sum(suma(v[1]) for v in p.values())); t = traza(m, T)
            o['comprobacion']['%s T=%d' % (m, T)] = dict(formula=f, conteo=t, iguales=tuple(f) == tuple(t))
    for n in (96000, 160000, 288000):
        T = cuadros(n); d = dict(cuadros=T, ventanas=T - CTX, mel=mel(T), modelos={})
        for m in FF: d['modelos'][m] = dict(pasadas={k: dict(MAC=v[0], FLOP=v[1]) for k, v in inferencia(m, T).items()}, no_contabilizado=nc(m, T))
        o['clips'][str(n)] = d
    print(json.dumps(o, indent=1))
