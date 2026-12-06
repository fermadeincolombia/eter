# ÉTER-18 — memoria resonante rápida. Corre en Azure (lab18). Usa mels18/ (de mels18.py).
# Regla: claude/laboratorio-eter-18-regla.md (escrita ANTES, con el Anexo A del teatrero).
#
# Orden (si un paso dice ALTO, no se sigue):
#   python3 correr18.py pruebas                               (tamaños, FFT exacta, causalidad, estabilidad)
#   python3 correr18.py calcular --conjunto A --semillas 0 1  (validación: SOLO A; B no se mira — Anexo E.4)
#   python3 correr18.py evaluar  --semillas 0 1
#   python3 correr18.py pruebas_finales --semillas 0 1        (FFT con los osciladores aprendidos — Anexo B.4)
#   python3 correr18.py congelar                              (huellas sha256 de todo — Anexo H)
#   python3 correr18.py calcular --conjunto AB --semillas 301 302 303 304 305   (EL EXAMEN, A y B a la vez)
#   python3 correr18.py evaluar  --semillas 301 302 303 304 305
import os, sys, json, time, glob, hashlib, argparse, platform, resource
import numpy as np
from multiprocessing import Pool

import eter16 as E
import eter18 as R
import mels18 as ML

UNIDADES = {'A': ML.UNIDADES_A, 'B': ML.UNIDADES_B}
CACHE = 'cache18'
MELS = ML.SAL
SEMILLAS_VALIDACION = {0, 1}
SEMILLAS_EXAMEN = {301, 302, 303, 304, 305}
CODIGO = ['eter16.py', 'eter18.py', 'mels18.py', 'correr18.py', 'descargar_dcase18.py']
MARCA_PRUEBAS = 'pruebas18.json'
MARCA_CONGELADO = 'congelado18.json'
CALENTAR = 3                                            # Anexo G.2: 3 clips sin medir
CUADROS_POR_SEG = E.FS / E.HOP                           # 31,25 cuadros mel por segundo


def sha(f):
    h = hashlib.sha256()
    with open(f, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def huellas():
    return {f: sha(f) for f in CODIGO if os.path.exists(f)}


def huellas_datos():
    out = {f: sha(f) for f in sorted(glob.glob('%s/*.npz' % MELS))}
    for f in ('manifiesto18_A.json', 'manifiesto18_B.json'):
        if os.path.exists(f):
            out[f] = sha(f)
    return out


def versiones():
    import torch, scipy, sklearn
    return dict(python=platform.python_version(), torch=torch.__version__, numpy=np.__version__,
                scipy=scipy.__version__, sklearn=sklearn.__version__, maquina=platform.node(), cpus=os.cpu_count())


def configuracion():
    return dict(N_OSC=R.N_OSC, Q=(R.Q_MIN, R.Q_MAX), F=(R.F_MIN, R.F_SPAN), FF_C=R.FF_C, FF_R=R.FF_R,
                FF_ANCHO=R.FF_ANCHO, EPOCAS=R.EPOCAS, LOTE=R.LOTE, LR=R.LR, CTX=R.CTX, NMEL=R.NMEL,
                MODELOS=R.MODELOS, CALENTAR=CALENTAR)


# ---------------- pruebas obligatorias ----------------
def pruebas():
    t0 = time.time(); res = dict(versiones=versiones(), huellas_codigo=huellas())
    tam, malos = R.tamanos()
    res['tamanos'] = tam
    print('Tamaños (total / entrenables):', {k: (v['total'], v['entrenables']) for k, v in tam.items()},
          '| rango permitido %.0f a %.0f' % R.RANGO, flush=True)
    for k, v in tam.items():
        print('   %-15s piezas: %s' % (k, v['piezas']))
    if malos:
        json.dump(dict(res, ok=False), open(MARCA_PRUEBAS, 'w'), indent=1, default=float)
        sys.exit('ALTO: tamaños fuera de la regla: %s. No se sigue.' % malos)
    ok1, err, nb = R.prueba_fft()
    print('1. FFT = paso a paso: %d bancos × 3 largos, error relativo máximo %.2e (< %.0e) -> %s' % (
        nb, err, R.TOL_FFT, 'PASA' if ok1 else 'FALLA'), flush=True)
    okc, db, dm, dc = R.prueba_causalidad()
    print('   Causalidad: cambio en cuadros ≥ %d | banco %.1e, modelo %.1e (< %.0e); control que sí detecta %.2f -> %s' % (
        R.CORTE_CAUSAL, db, dm, R.TOL_CAUSAL, dc, 'PASA' if okc else 'FALLA'), flush=True)
    ok2, radio, estado = R.prueba_estabilidad()
    print('2. Estabilidad: 1.000 bancos × 10.000 pasos | radio máximo %.4f (≤ %.2f) | estado máximo %.1f -> %s' % (
        radio, R.Q_MAX, estado, 'PASA' if ok2 else 'FALLA'), flush=True)
    res.update(ok=bool(ok1 and okc and ok2), fft=dict(ok=ok1, error=err, bancos=nb),
               causalidad=dict(ok=okc, banco=db, modelo=dm, control=dc),
               estabilidad=dict(ok=ok2, radio_max=radio, estado_max=estado), segundos=time.time() - t0)
    json.dump(res, open(MARCA_PRUEBAS, 'w'), indent=1, default=float)
    print('4. Versiones:', res['versiones'])
    if not res['ok']:
        sys.exit('ALTO: una prueba obligatoria falló. No se entrena nada.')
    print('PRUEBAS: TODO PASA (%.0f s)' % (time.time() - t0))


# ---------------- particiones ----------------
def particion(unidad, d, s):
    if unidad in ML.UNIDADES_A:
        return E.particion_mimii(dict(mels=list(d['mels']), y=d['y']), s)       # igual que el 16b y el 17
    g, y, M = d['grupo'], d['y'], list(d['mels'])                             # B: fijo (Anexo E.1)
    ap = [M[i] for i in np.where(g == 'aprender')[0]]
    ex_i = np.where(g == 'examen')[0]
    return ap, [M[i] for i in ex_i], y[ex_i].astype(int)


# ---------------- trabajo pesado: una (semilla, unidad) ----------------
def trabajo(args):
    s, unidad = args
    destino = '%s/s%d_%s.json' % (CACHE, s, unidad)
    if os.path.exists(destino):
        return unidad, s, 'ya estaba', 0.0                                    # Anexo H: lo terminado nunca se repite
    t0 = time.time()
    d = np.load('%s/%s.npz' % (MELS, unidad), allow_pickle=False)
    ap, ex, y = particion(unidad, d, s)
    if (y == 1).sum() == 0 or (y == 0).sum() == 0 or len(ap) != 30:
        raise RuntimeError('ALTO: %s s%d no tiene la partición de la regla (aprender %d, sanos %d, fallas %d)' % (
            unidad, s, len(ap), (y == 0).sum(), (y == 1).sum()))
    res = dict(auc={}, P={}, tiempos_ms={}, costo={}, n_param={}, registro={}, valores={}, falla_tecnica={},
               y=y.tolist(), n_aprender=len(ap))
    for n in R.MODELOS:
        mdl = R.fabricar(n)
        t1 = time.perf_counter(); mdl.aprender(ap, s); t_ent = time.perf_counter() - t1
        for m in ex[:CALENTAR]:
            mdl.puntuar(m)                                                    # Anexo G.2: calentar sin medir
        P, tiempos = [], []
        for m in ex:
            t1 = time.perf_counter(); P.append(mdl.puntuar(m)); tiempos.append(1000 * (time.perf_counter() - t1))
        P = np.array(P)
        falla = bool(getattr(mdl, 'falla_tecnica', False)) or not np.all(np.isfinite(P))
        res['falla_tecnica'][n] = falla
        res['auc'][n] = float('nan') if falla else E.auc(P, y)
        res['P'][n] = P.tolist(); res['tiempos_ms'][n] = tiempos
        res['costo'][n] = dict(entreno_s=t_ent, clip_ms=float(np.mean(tiempos)), clip_ms_max=float(np.max(tiempos)),
                               clip_ms_desv=float(np.std(tiempos)))
        res['n_param'][n] = int(getattr(mdl, 'n_param', 0))
        if hasattr(mdl, 'registro'):
            res['registro'][n] = mdl.registro; res['valores'][n] = mdl.valores_finales()
    res['memoria_pico_mb'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    res['segundos'] = time.time() - t0
    os.makedirs(CACHE, exist_ok=True)
    tmp = destino + '.tmp'
    json.dump(res, open(tmp, 'w'), default=float)
    os.replace(tmp, destino)
    return unidad, s, {n: round(res['auc'][n], 1) for n in ('C', 'C_ancho', 'R18', 'R18_placebo')}, time.time() - t0


def revisar_congelado():
    """Anexo H: antes del examen, todo debe coincidir con lo congelado."""
    if not os.path.exists(MARCA_CONGELADO):
        sys.exit('ALTO: el examen exige congelar antes: "python3 correr18.py congelar".')
    c = json.load(open(MARCA_CONGELADO))
    ahora = dict(codigo=huellas(), datos=huellas_datos(), configuracion=configuracion())
    for k in ahora:
        if json.loads(json.dumps(ahora[k], default=float)) != c[k]:
            sys.exit('ALTO: "%s" cambió desde que se congeló. No se abre el examen.' % k)


def calcular(semillas, conjunto, procesos):
    if not os.path.exists(MARCA_PRUEBAS) or not json.load(open(MARCA_PRUEBAS))['ok']:
        sys.exit('ALTO: primero "python3 correr18.py pruebas" y debe PASAR.')
    ss = set(semillas)
    if ss & SEMILLAS_EXAMEN:
        if ss != SEMILLAS_EXAMEN or conjunto != 'AB':
            sys.exit('ALTO: el examen se corre completo: semillas 301 a 305, en A y B a la vez (--conjunto AB).')
        revisar_congelado()
    elif 'B' in conjunto:
        sys.exit('ALTO: B no se mira en la validación (Anexo E.4).')
    elif not ss <= SEMILLAS_VALIDACION:
        sys.exit('ALTO: la regla solo permite validar con las semillas 0 y 1.')
    unidades = [u for k in conjunto for u in UNIDADES[k]]
    faltan = [u for u in unidades if not os.path.exists('%s/%s.npz' % (MELS, u))]
    if faltan:
        sys.exit('FALTAN espectros en %s/: %s (correr mels18.py).' % (MELS, faltan))
    trabajos = [(s, u) for s in semillas for u in unidades]
    with open('bitacora18.txt', 'a') as b:
        b.write('%s INICIO calcular %s %s (%d trabajos)\n' % (time.strftime('%Y-%m-%d %H:%M:%S'), conjunto, semillas, len(trabajos)))
    t0 = time.time(); hechos = 0
    with Pool(procesos) as pool:
        for unidad, s, aucs, dur in pool.imap_unordered(trabajo, trabajos):
            hechos += 1
            print('[%d/%d] s%d %s %s (%.0f s) | van %.0f min' % (hechos, len(trabajos), s, unidad, aucs, dur,
                                                                   (time.time() - t0) / 60), flush=True)
    with open('bitacora18.txt', 'a') as b:
        b.write('%s FIN calcular %s %s (%.0f min)\n' % (time.strftime('%Y-%m-%d %H:%M:%S'), conjunto, semillas, (time.time() - t0) / 60))
    print('CALCULO LISTO en %.0f min' % ((time.time() - t0) / 60), flush=True)


# ---------------- pruebas finales y congelación ----------------
def pruebas_finales(semillas):
    """Anexo B.4: FFT vs paso a paso con los osciladores aprendidos al final de la validación."""
    bancos = []
    for f in sorted(glob.glob('%s/s*_*.json' % CACHE)):
        if int(os.path.basename(f).split('_')[0][1:]) not in semillas:
            continue
        r = json.load(open(f))
        for n in R.RESONANTES:
            if n in r['valores']:
                bancos.append(R.banco_desde(r['valores'][n]))
    if not bancos:
        sys.exit('No hay bancos aprendidos en %s/ para esas semillas.' % CACHE)
    ok, err, nb = R.prueba_fft(n_bancos=0, bancos_extra=bancos)
    print('FFT = paso a paso con %d bancos (aprendidos + bordes): error máximo %.2e (< %.0e) -> %s' % (
        nb, err, R.TOL_FFT, 'PASA' if ok else 'FALLA'))
    json.dump(dict(ok=ok, error=err, bancos=nb, semillas=semillas), open('pruebas_finales18.json', 'w'), indent=1)
    if not ok:
        sys.exit('ALTO: la FFT no coincide con los osciladores aprendidos. No se congela.')


def congelar(comando):
    if not os.path.exists('pruebas_finales18.json') or not json.load(open('pruebas_finales18.json'))['ok']:
        sys.exit('ALTO: primero "python3 correr18.py pruebas_finales --semillas 0 1" y debe PASAR.')
    if not all(os.path.exists('%s/%s.npz' % (MELS, u)) for k in 'AB' for u in UNIDADES[k]):
        sys.exit('ALTO: faltan espectros de A o B; el examen corre A y B a la vez.')
    c = dict(fecha=time.strftime('%Y-%m-%d %H:%M:%S'), codigo=huellas(), datos=huellas_datos(),
             configuracion=configuracion(), versiones=versiones(), comando=comando)
    json.dump(json.loads(json.dumps(c, default=float)), open(MARCA_CONGELADO, 'w'), indent=1)
    print('CONGELADO. Huella de congelado18.json: %s' % sha(MARCA_CONGELADO))
    print('Código:', {k: v[:16] for k, v in c['codigo'].items()})
    print('Comando del examen: %s' % comando)


# ---------------- evaluación ----------------
def ic95(x):
    x = np.asarray(x, float); n = len(x)
    if n < 2:
        return float(x.mean()), float('nan'), float('nan')
    t = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776, 6: 2.571}.get(n, 2.0)
    h = t * x.std(ddof=1) / np.sqrt(n)
    return float(x.mean()), float(x.mean() - h), float(x.mean() + h)


def cargar(semillas, conjunto):
    S = {}
    for s in semillas:
        S[s] = {}
        for u in UNIDADES[conjunto]:
            f = '%s/s%d_%s.json' % (CACHE, s, u)
            if os.path.exists(f):
                S[s][u] = json.load(open(f))
    completas = all(len(S[s]) == len(UNIDADES[conjunto]) for s in semillas)
    return S, completas


def evaluar(semillas, etiqueta):
    examen = bool(SEMILLAS_EXAMEN & set(semillas))
    salida = dict(semillas=semillas, versiones=versiones(), huellas_codigo=huellas(), pruebas=json.load(open(MARCA_PRUEBAS)))
    OK = {}
    for conjunto in ('A', 'B'):
        S, completas = cargar(semillas, conjunto)
        if not any(S[s] for s in semillas):
            continue
        if not completas:
            print('AVISO: conjunto %s incompleto; no se califica.' % conjunto); continue
        U = UNIDADES[conjunto]
        salida[conjunto] = {s: {u: dict(auc=S[s][u]['auc'], costo=S[s][u]['costo'], n_param=S[s][u]['n_param'],
                                        falla_tecnica=S[s][u]['falla_tecnica'], memoria_pico_mb=S[s][u]['memoria_pico_mb'],
                                        registro=S[s][u]['registro'], valores={n: {k: v for k, v in d.items() if k in ('f', 'q', 'g')}
                                                                              for n, d in S[s][u]['valores'].items()})
                                for u in U} for s in semillas}
        fallas = [(s, u, n) for s in semillas for u in U for n, v in S[s][u]['falla_tecnica'].items() if v]
        if fallas:
            print('FALLAS TÉCNICAS (NaN), quedan como falla, no se repiten:', fallas)
        print('\n==================== CONJUNTO %s ====================' % conjunto)
        prom = {u: {n: np.mean([S[s][u]['auc'][n] for s in semillas]) for n in R.MODELOS} for u in U}
        for u in U:
            print('%-16s ' % u + ' '.join('%s %5.1f' % (n, prom[u][n]) for n in R.MODELOS))

        def ps(n, us=U):
            return np.array([np.mean([S[s][u]['auc'][n] for u in us]) for s in semillas])

        print('\nSistemas (promedio de las %d unidades; una cifra por semilla):' % len(U))
        for n in R.MODELOS:
            print('  %-15s %s' % (n, ' '.join('%5.1f' % x for x in ps(n))))
        faciles = [u for u in U if all(prom[u][n] >= 95 for n in R.MODELOS)]
        dificiles = [u for u in U if u not in faciles]
        print('Fáciles (todos ≥ 95):', faciles)
        for nom, grupo in (('fáciles', faciles), ('difíciles', dificiles)):
            if grupo:
                print('  R18 − C en %s (%d): %.1f' % (nom, len(grupo), np.mean(ps('R18', grupo) - ps('C', grupo))))
        r = ps('R18')

        def regla(n, texto, otro, umbral, con_ic):
            mu, lo, hi = ic95(r - ps(otro))
            OK[n] = bool(mu >= umbral and (lo > 0 if con_ic else True))
            print('%d. %s: R18 − %s = %.1f [IC %.1f, %.1f] (≥ %s%s) -> %s' % (
                n, texto, otro, mu, lo, hi, umbral, ', IC sin tocar el 0' if con_ic else '', 'PASA' if OK[n] else 'FALLA'))

        print()
        if conjunto == 'A':
            regla(1, 'Le gana al Transformer', 'C', 2, True)
            regla(2, 'No es por tamaño', 'C_ancho', 1.5, True)
            regla(3, 'No es la forma del cálculo', 'R18_placebo', 2, False)
            peor = min((prom[u]['R18'] - prom[u]['C'], u) for u in U)
            OK[4] = bool(peor[0] >= -5)
            print('4. No daña ninguna máquina: peor R18 − C = %.1f en %s (≥ −5) -> %s' % (peor[0], peor[1], 'PASA' if OK[4] else 'FALLA'))
            razon = [(S[s][u]['costo']['R18']['clip_ms'] / max(S[s][u]['costo']['C']['clip_ms'], 1e-9), s, u) for s in semillas for u in U]
            razon_max = [(S[s][u]['costo']['R18']['clip_ms_max'] / max(S[s][u]['costo']['C']['clip_ms_max'], 1e-9)) for s in semillas for u in U]
            c = max(razon)
            OK[5] = bool(c[0] <= 2)
            print('5. Costo: tiempo por clip R18 / C, máximo en todas las máquinas y semillas = %.2f (s%d %s) (≤ 2) -> %s' % (
                c[0], c[1], c[2], 'PASA' if OK[5] else 'FALLA'))
            print('   (aparte: razón de los tiempos máximos por clip, máximo %.2f; mel aparte en mels18_tiempo.json)' % max(razon_max))
            regla(7, '¿Importa aprender los osciladores?', 'R18_congelado', 1, False)
            print('8. ¿La puerta protege? peor máquina (promedio de semillas, contra C):')
            for n in ('R18', 'R18_sin_puerta'):
                pe = min((prom[u][n] - prom[u]['C'], u) for u in U)
                print('   %-15s peor %.1f en %s | valve_id_02: %.1f' % (n, pe[0], pe[1], prom['valve_id_02'][n] - prom['valve_id_02']['C']))
        else:
            regla(6, 'Se sostiene en máquinas que nunca vio', 'C', 1, True)
        # qué "escuchan" los osciladores y qué hizo la puerta
        g = np.array([S[s][u]['valores']['R18']['g'] for s in semillas for u in U])
        f = np.array([S[s][u]['valores']['R18']['f'] for s in semillas for u in U])
        hz = f / (2 * np.pi) * CUADROS_POR_SEG
        print('\nPuerta g de R18 (todas las semillas y unidades): media %.3f, |g| media %.3f, casi cero (<0,01) %.1f %%' % (
            g.mean(), np.abs(g).mean(), 100 * (np.abs(g) < 0.01).mean()))
        print('Frecuencias de los osciladores de R18 (ritmo en la secuencia de cuadros): percentiles 10/50/90 = %.2f / %.2f / %.2f Hz' % tuple(
            np.percentile(hz, [10, 50, 90])))
        horas = sum(S[s][u]['segundos'] for s in semillas for u in U) / 3600
        print('Horas de proceso (suma de los procesos) en %s: %.1f h; memoria pico por proceso %.0f MB' % (
            conjunto, horas, max(S[s][u]['memoria_pico_mb'] for s in semillas for u in U)))

    v = 'NINGUNO'
    if all(OK.get(k) for k in (1, 2, 3, 4, 5)):
        v = 'Memoria resonante rápida que escucha mejor (en MIMII)'
        if OK.get(6):
            v += ', y se sostiene en máquinas nuevas'
            if OK.get(7):
                v += ', y aprender los osciladores importa'
    else:
        fallaron = [k for k in (1, 2, 3, 4, 5) if k in OK and not OK[k]]
        v += ' — fallaron las reglas %s' % fallaron
    if examen and 6 in OK and not OK[6]:
        v += ' (y la regla 6, máquinas nuevas, FALLÓ)'
    print('\nVEREDICTO (%s, semillas %s): %s' % (etiqueta, semillas, v))
    print('(Las reglas 3 y 7 no exigen IC: su evidencia es más débil que la de 1, 2 y 6.)')
    if not examen:
        print('(Esto es VALIDACIÓN, solo en A: no es el examen. El examen son las semillas 301 a 305, en A y B.)')
    salida.update(reglas=OK, veredicto=v)
    json.dump(salida, open('salida18_%s.json' % etiqueta, 'w'), default=float, indent=1)
    print('Guardado: salida18_%s.json | huellas del código: %s' % (etiqueta, {k: h[:16] for k, h in huellas().items()}))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('etapa', choices=['pruebas', 'calcular', 'evaluar', 'pruebas_finales', 'congelar', 'huellas'])
    ap.add_argument('--semillas', type=int, nargs='*', default=[0, 1])
    ap.add_argument('--conjunto', default='A', choices=['A', 'B', 'AB'])
    ap.add_argument('--procesos', type=int, default=os.cpu_count())
    ap.add_argument('--etiqueta', default=None)
    a = ap.parse_args()
    if a.etapa == 'huellas':
        print(json.dumps(dict(codigo=huellas(), datos=huellas_datos()), indent=1))
    elif a.etapa == 'pruebas':
        pruebas()
    elif a.etapa == 'calcular':
        calcular(a.semillas, a.conjunto, a.procesos)
    elif a.etapa == 'pruebas_finales':
        pruebas_finales(a.semillas)
    elif a.etapa == 'congelar':
        congelar('cd ~/lab18 && nohup python3 correr18.py calcular --conjunto AB --semillas 301 302 303 304 305 '
                 '> ~/examen18.log 2>&1 &')
    else:
        evaluar(a.semillas, a.etiqueta or ('examen' if SEMILLAS_EXAMEN & set(a.semillas) else 'validacion'))
