# ÉTER-17 — el Transformer resonante. Corre en el computador de la nube (usa los mels16b/ del 16b).
# Regla: claude/laboratorio-eter-17-regla.md (escrita ANTES, con el Anexo A del teatrero).
#
# Uso:
#   python3 correr17.py estabilidad                       (Anexo A.1: 1.000 bancos × 10.000 pasos; si falla, no se sigue)
#   python3 correr17.py calcular --semillas 0 1           (lo pesado, en paralelo)
#   python3 correr17.py evaluar  --semillas 0 1           (vueltas, stacking y reglas)
#   python3 correr17.py huellas                           (sha256 del código, para congelarlo antes del examen)
import os, sys, json, time, glob, hashlib, argparse, platform
import numpy as np
from multiprocessing import Pool

import eter16 as E
import eter17 as R

TIPOS = ['fan', 'pump', 'slider', 'valve']
IDS = ['id_00', 'id_02', 'id_04', 'id_06']
MAQUINAS = ['%s_%s' % (t, i) for t in TIPOS for i in IDS]
VUELTAS = {'V%d' % (k + 1): ['%s_%s' % (t, IDS[k]) for t in TIPOS] for k in range(4)}
CACHE = 'cache17'
MELS = 'mels16b'
SEMILLAS_EXAMEN = {201, 202, 203, 204, 205}
CODIGO = ['eter16.py', 'eter17.py', 'correr17.py']
MARCA_ESTABLE = 'estabilidad17.json'


def huellas():
    return {f: hashlib.sha256(open(f, 'rb').read()).hexdigest() for f in CODIGO}


def huellas_datos(datos):
    out = {}
    for f in sorted(glob.glob(os.path.join(datos, 'mimii16_*.npz'))) + sorted(glob.glob('%s/*.npz' % MELS)):
        h = hashlib.sha256()
        with open(f, 'rb') as fh:
            for b in iter(lambda: fh.read(1 << 20), b''):
                h.update(b)
        out[os.path.basename(f) if f.startswith(datos) else f] = h.hexdigest()
    return out


def versiones():
    import torch, scipy, sklearn
    return dict(python=platform.python_version(), torch=torch.__version__, numpy=np.__version__,
                scipy=scipy.__version__, sklearn=sklearn.__version__)


# ---------------- Anexo A.1 ----------------
def estabilidad():
    t0 = time.time()
    tam, malos = R.tamanos()
    print('Tamaños (parámetros):', tam, '| rango permitido %.0f a %.0f' % R.RANGO, flush=True)
    if malos:
        sys.exit('ALTO: fuera del ±10 %%: %s. No se sigue.' % malos)
    ok, radio, estado = R.prueba_estabilidad()
    res = dict(ok=bool(ok), radio_max=radio, estado_max=estado, tamanos=tam, versiones=versiones(),
               segundos=time.time() - t0)
    json.dump(res, open(MARCA_ESTABLE, 'w'), indent=1)
    print('Estabilidad: 1.000 bancos × 10.000 pasos | radio espectral máximo %.4f (≤ %.2f) | estado máximo %.1f -> %s' % (
        radio, R.RHO_MAX, estado, 'PASA' if ok else 'FALLA'), flush=True)
    if not ok:
        sys.exit('ALTO: la prueba de estabilidad falló. No se entrena nada.')


# ---------------- trabajo pesado: una (semilla, máquina) ----------------
def trabajo(args):
    s, nombre = args
    destino = '%s/s%d_%s.json' % (CACHE, s, nombre)
    if os.path.exists(destino):
        return nombre, s, 'ya estaba', 0.0
    t0 = time.time()
    d = np.load('%s/%s.npz' % (MELS, nombre))
    maq = dict(mels=list(d['mels']), y=d['y'])
    ap, ex, y = E.particion_mimii(maq, s)
    res = dict(auc={}, P={}, costo={}, n_param={}, radio_max={}, y=y.tolist())
    for n in R.MODELOS:
        mdl = R.fabricar(n)
        t1 = time.perf_counter(); mdl.aprender(ap, s); t_ent = time.perf_counter() - t1
        t1 = time.perf_counter(); P = np.array([mdl.puntuar(m) for m in ex]); t_clip = (time.perf_counter() - t1) / len(ex)
        res['auc'][n] = E.auc(P, y); res['P'][n] = P.tolist()
        res['costo'][n] = dict(entreno=t_ent, clip_ms=1000 * t_clip)
        res['n_param'][n] = int(getattr(mdl, 'n_param', 0))
        if hasattr(mdl, 'radio_max'):
            res['radio_max'][n] = float(mdl.radio_max)
    tmp = destino + '.tmp'
    json.dump(res, open(tmp, 'w'), default=float)
    os.replace(tmp, destino)
    return nombre, s, {n: round(res['auc'][n], 1) for n in ('C', 'C_ancho', 'R', 'K')}, time.time() - t0


def calcular(semillas, procesos):
    if not os.path.exists(MARCA_ESTABLE) or not json.load(open(MARCA_ESTABLE))['ok']:
        sys.exit('ALTO: primero corre "python3 correr17.py estabilidad" y debe PASAR.')
    if not all(os.path.exists('%s/%s.npz' % (MELS, m)) for m in MAQUINAS):
        sys.exit('FALTAN espectros en %s/ (vienen del 16b).' % MELS)
    os.makedirs(CACHE, exist_ok=True)
    trabajos = [(s, m) for s in semillas for m in MAQUINAS]
    t0 = time.time(); hechos = 0
    with Pool(procesos) as pool:
        for nombre, s, aucs, dur in pool.imap_unordered(trabajo, trabajos):
            hechos += 1
            print('[%d/%d] s%d %s %s (%.0f s) | van %.0f min' % (hechos, len(trabajos), s, nombre, aucs, dur,
                                                                   (time.time() - t0) / 60), flush=True)
    print('CALCULO LISTO en %.0f min' % ((time.time() - t0) / 60), flush=True)


# ---------------- evaluación ----------------
def ic95(x):
    x = np.asarray(x, float); n = len(x)
    if n < 2:
        return float(x.mean()), float('nan'), float('nan')
    t = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776, 6: 2.571}.get(n, 2.0)
    h = t * x.std(ddof=1) / np.sqrt(n)
    return float(x.mean()), float(x.mean() - h), float(x.mean() + h)


def evaluar_semilla(s):
    M = {m: json.load(open('%s/s%d_%s.json' % (CACHE, s, m))) for m in MAQUINAS}
    filas = {}
    for v, exa in VUELTAS.items():
        dev = [m for m in MAQUINAS if m not in exa]
        a = np.array([[M[m]['auc']['C'], M[m]['auc']['K']] for m in dev]).mean(0)   # stacking C+K, como el 16b
        e = np.exp((a - a.max()) / E.TEMP); w = e / e.sum()
        for m in exa:
            f = M[m]; y = np.array(f['y'])
            r = dict(f['auc'])
            r['stacking_CK'] = E.auc(w[0] * E.rangos(np.array(f['P']['C'])) + w[1] * E.rangos(np.array(f['P']['K'])), y)
            r['costo_R_C'] = f['costo']['R']['clip_ms'] / max(f['costo']['C']['clip_ms'], 1e-9)
            r['radio_max'] = max(f['radio_max'].values()) if f['radio_max'] else 0.0
            filas[m] = r
    return filas


def evaluar(semillas, etiqueta):
    S = {s: evaluar_semilla(s) for s in semillas}
    json.dump(dict(semillas=S, versiones=versiones(), huellas_codigo=huellas(),
                   estabilidad=json.load(open(MARCA_ESTABLE))), open('salida17_%s.json' % etiqueta, 'w'),
              default=float, indent=1)
    claves = R.MODELOS + ['stacking_CK']
    print('\n=== POR MÁQUINA (promedio de semillas) ===')
    prom = {m: {k: np.mean([S[s][m][k] for s in semillas]) for k in claves} for m in MAQUINAS}
    for m in MAQUINAS:
        print('%-15s ' % m + ' '.join('%s %5.1f' % (k, prom[m][k]) for k in claves))
    faciles = [m for m in MAQUINAS if all(prom[m][k] >= 95 for k in R.MODELOS)]
    dificiles = [m for m in MAQUINAS if m not in faciles]
    print('Máquinas fáciles (todos ≥ 95, no informan):', faciles)

    def por_semilla(k, maqs=MAQUINAS):
        return np.array([np.mean([S[s][m][k] for m in maqs]) for s in semillas])

    print('\n=== SISTEMAS (promedio de las 16 máquinas; una cifra por semilla) ===')
    for k in claves:
        print('%-14s %s' % (k, ' '.join('%5.1f' % x for x in por_semilla(k))))
    for nom, grupo in (('fáciles', faciles), ('difíciles', dificiles)):
        if grupo:
            print('R − C en máquinas %s (%d): %.1f' % (nom, len(grupo), np.mean(por_semilla('R', grupo) - por_semilla('C', grupo))))

    r = por_semilla('R'); OK = {}

    def regla(n, texto, otro, umbral, con_ic):
        mu, lo, hi = ic95(r - por_semilla(otro))
        OK[n] = mu >= umbral and (lo > 0 if con_ic else True)
        print('%d. %s: R − %s = %.1f [%.1f, %.1f] (≥ %s%s) -> %s' % (
            n, texto, otro, mu, lo, hi, umbral, ', IC > 0' if con_ic else '', 'PASA' if OK[n] else 'FALLA'))

    print()
    regla(1, 'Le gana al Transformer', 'C', 2, True)
    regla(2, 'No es por tamaño', 'C_ancho', 1.5, True)
    regla(3, 'Los osciladores aprendidos importan', 'R_congelado', 1, False)
    regla(4, 'El acople importa', 'R_sin_acople', 1, False)
    regla(5, 'No es la forma del cálculo', 'R_placebo', 2, False)
    regla(6, 'Le gana a juntar por fuera', 'stacking_CK', 1, False)
    peor = min((prom[m]['R'] - prom[m]['C'], m) for m in MAQUINAS)
    OK[7] = peor[0] >= -5
    print('7. No se cae en ninguna: peor R − C = %.1f en %s (≥ −5) -> %s' % (peor[0], peor[1], 'PASA' if OK[7] else 'FALLA'))
    costo = max(S[s][m]['costo_R_C'] for s in semillas for m in MAQUINAS)
    OK[8] = costo <= 2
    print('8. Costo: tiempo de R / tiempo de C por clip, máximo = %.2f (≤ 2) -> %s' % (costo, 'PASA' if OK[8] else 'FALLA'))
    print('Radio espectral máximo visto en entrenamiento: %.4f (≤ %.2f)' % (
        max(S[s][m]['radio_max'] for s in semillas for m in MAQUINAS), R.RHO_MAX))

    v = 'NINGUNO (el Transformer resonante NO es mejor)'
    if OK[1] and OK[2] and OK[5] and OK[7] and OK[8]:
        v = 'Arquitectura nueva que escucha mejor'
        if OK[6]:
            v += ', y la mezcla de adentro vale más que juntar por fuera'
            if OK[3] and OK[4]:
                v += ', y la razón son los osciladores acoplados que aprenden'
    print('\nVEREDICTO (%s, semillas %s): %s' % (etiqueta, semillas, v))
    if not SEMILLAS_EXAMEN & set(semillas):
        print('(Esto es VALIDACIÓN: no es el examen. El examen son las semillas 201 a 205.)')
    print('Huellas del código:', {k: h[:16] for k, h in huellas().items()})


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('etapa', choices=['estabilidad', 'calcular', 'evaluar', 'huellas', 'huellas_datos'])
    ap.add_argument('--semillas', type=int, nargs='*', default=[0, 1])
    ap.add_argument('--datos', default=os.path.expanduser('~/lab_datos'))
    ap.add_argument('--procesos', type=int, default=os.cpu_count())
    ap.add_argument('--etiqueta', default=None)
    a = ap.parse_args()
    if a.etapa == 'huellas':
        print(json.dumps(huellas(), indent=1))
    elif a.etapa == 'huellas_datos':
        print(json.dumps(huellas_datos(a.datos), indent=1))
    elif a.etapa == 'estabilidad':
        estabilidad()
    elif a.etapa == 'calcular':
        calcular(a.semillas, a.procesos)
    else:
        evaluar(a.semillas, a.etiqueta or ('examen' if SEMILLAS_EXAMEN & set(a.semillas) else 'validacion'))
