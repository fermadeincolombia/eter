# ÉTER-21 — EVALUAR (regla v0.15 §7, §7.1, §8.0, §8, §8.1; §10 paso 9). Corre en lab18, ~/lab21, DESPUÉS del examen.
# Es el ÚNICO archivo de ÉTER-21 que lee etiquetas, y solo cuando:
#   1) puntajes21.json existe y su SHA-256 es el que examen21 anotó al sellarlo en la bitácora;
#   2) ese SHA-256 ya está publicado en GitHub (se descarga la página y se busca el SHA-256 en ella);
#   3) el código coincide con congelado21.json (evaluar21.py incluido).
# Sin esas tres cosas no abre ningún archivo de etiquetas. Ningún otro archivo de ÉTER-21 lo importa (verificar21 lo revisa).
#
# Orden fijo del paso 9, con la hora de cada lectura en la bitácora. Cada etapa exige la anterior:
#   python -I -B evaluar21.py d --gt-d DIR --commit-d SHA   (a) D: V, n, R1–R6 y seguimiento de HoveringDrone
#   python -I -B evaluar21.py c --gt-c DIR                  (b) C: seguimiento descriptivo (evaluador de 2023 devuelto)
#   python -I -B evaluar21.py b                             (c) B: réplica descriptiva (etiquetas de sus .npz)
#   python -I -B evaluar21.py a                             (d) A: réplica descriptiva con los puntajes sellados
#   python -I -B evaluar21.py publicar                      (e) junta todo en resultado21.json
# DIR = la carpeta ground_truth_data del evaluador oficial. Nada de (b), (c) ni (d) cambia el veredicto de (a).
# ---------------- aislamiento de Python (bloque idéntico en examen21, evaluar21, verificar21 y congelar21) ----------------
# «sys» viene dentro del intérprete: ningún archivo puede suplantarlo. Se comprueba ANTES de cualquier otro import.
import sys
if not (sys.flags.isolated and sys.flags.safe_path and sys.flags.dont_write_bytecode):
    raise SystemExit('ALTO: se lanza con python -I -B (isolated %d, safe_path %d, dont_write_bytecode %d).' % (
        sys.flags.isolated, sys.flags.safe_path, sys.flags.dont_write_bytecode))
import os                                                    # noqa: E402  (con -I, sys.path solo trae Python y el entorno)
import re                                                    # noqa: E402
from importlib.machinery import EXTENSION_SUFFIXES, PathFinder, SourceFileLoader      # noqa: E402
from importlib.util import spec_from_file_location           # noqa: E402


class _SoloPy(SourceFileLoader):
    """Compila siempre el .py; nunca lee ni escribe __pycache__."""
    def get_code(self, nombre):
        return self.source_to_code(self.get_data(self.path), self.path)


class Modulos(PathFinder):
    """De dónde puede salir cada módulo, sin importar el orden de sys.path. Un nombre de PROPIOS sale SOLO de su .py exacto: el
    entorno no puede ganarle y, si ese .py falta, no hay reemplazo. Todo lo demás sale SOLO de Python o del entorno.
    Alcance: contaminación accidental y manipulación local no autorizada; no a quien controle el sistema o el entorno."""
    ETER21 = True
    AQUI = os.path.dirname(os.path.abspath(__file__))
    LAB19, LAB18 = os.path.join(os.path.expanduser('~'), 'lab19'), os.path.join(os.path.expanduser('~'), 'lab18')
    PYTHON, ENTORNO = os.path.join(sys.base_prefix, 'lib') + os.sep, os.path.join(sys.prefix, 'lib') + os.sep
    OFICIALES = [p for p in sys.path if p.startswith((os.path.join(sys.base_prefix, 'lib') + os.sep, os.path.join(sys.prefix, 'lib') + os.sep))]
    PROPIOS = dict(**dict.fromkeys(('eter21', 'evaluar21', 'examen21', 'examen21_v08', 'jaula21_v2', 'manifiestos21', 'verificar21'), AQUI),
                   **dict.fromkeys(('correr19', 'descargar_mimii19', 'eter19', 'examen19', 'manifiestos19'), LAB19),
                   **dict.fromkeys(('eter16', 'eter18'), LAB18))
    # lab21/examen21/, la carpeta que crea «examen21.py montajes»: subcarpetas, archivos de datos y copias que puede tener; nada más
    CARPETAS = re.compile(r'preparado|vitrinas|salidas|ordenes|corridas|(vitrinas|salidas)/\w+', re.A)
    DATOS = re.compile(r'intentos\.json|ordenes21-sha256\.json|preparado/\w+\.npz|ordenes/\w+\.(json|log)|corridas/\w+\.json(\.tmp)?'
                       r'|vitrinas/\w+/\w+\.(npz|pt)|salidas/\w+/\w+\.(npz|json|pt)', re.A)
    COPIAS = re.compile(r'(?:preparado|vitrinas/\w+)/(eter16|eter18|eter19|correr19|eter21|fase21)\.py', re.A)

    @classmethod
    def find_spec(cls, nombre, path=None, target=None):
        if nombre.split('.')[0] in cls.PROPIOS:                  # antes que el entorno; nunca se busca en otra parte
            f = os.path.join(cls.PROPIOS[nombre.split('.')[0]], nombre + '.py')
            if nombre not in cls.PROPIOS or not os.path.isfile(f) or os.path.islink(f):
                raise ModuleNotFoundError('%s solo puede salir de su .py exacto: %s' % (nombre, f), name=nombre)
            return spec_from_file_location(nombre, f, loader=_SoloPy(nombre, f))
        return PathFinder.find_spec(nombre, cls.OFICIALES if path is None else path, target)

    @classmethod
    def carpeta_de_trabajo(cls, raiz):
        """Lo que no puede estar en lab21/examen21/. Sin enlaces ni código; la única excepción son las copias de los seis .py que
        entran a las jaulas, idénticas byte a byte a su original. Nada se importa de ahí: «examen21» sale solo de su .py exacto."""
        mal = [raiz] if os.path.islink(raiz) else []
        for d, carpetas, archivos in os.walk(raiz, onerror=lambda e: mal.append(e.filename)):
            for n in sorted(carpetas + archivos):
                p = os.path.join(d, n)
                r = os.path.relpath(p, raiz)
                copia = cls.COPIAS.fullmatch(r)
                if os.path.islink(p):
                    ok = False
                elif n in carpetas:
                    ok = cls.CARPETAS.fullmatch(r)
                elif copia and os.path.isfile(p):
                    ok = cls.leer(p) == cls.leer(os.path.join(cls.PROPIOS.get(copia[1], cls.AQUI), copia[1] + '.py'))
                else:
                    ok = os.path.isfile(p) and cls.DATOS.fullmatch(r)
                if not ok:
                    mal.append(p)
        return mal

    @staticmethod
    def leer(f):
        with open(f, 'rb') as h:
            return h.read()

    @classmethod
    def extranos(cls):
        """Lo que en lab21, lab19 o lab18 podría pasar por un módulo: copias compiladas, binarios y nombres de Python o del entorno.
        Y al revés: lo que en Python o en el entorno lleve un nombre de PROPIOS."""
        mal = [] if sys.pycache_prefix is None else ['pycache_prefix=%s' % sys.pycache_prefix]
        entorno = [(p, n) for p in cls.OFICIALES if os.path.isdir(p) for n in sorted(os.listdir(p))]
        mal += [os.path.join(p, n) for p, n in entorno if n.split('.')[0] in cls.PROPIOS]
        oficiales = (set(sys.stdlib_module_names) | {n.split('.')[0] for _, n in entorno}) - set(cls.PROPIOS)
        for d in (cls.AQUI, cls.LAB19, cls.LAB18):
            for n in sorted(os.listdir(d)):
                p, base = os.path.join(d, n), n.split('.')[0]
                carpeta = os.path.isdir(p)
                if p == os.path.join(cls.AQUI, 'examen21') and carpeta:
                    mal += cls.carpeta_de_trabajo(p)
                    continue
                if (n == '__pycache__' or n.endswith(('.pyc', *EXTENSION_SUFFIXES)) or (base in oficiales and (carpeta or n.endswith('.py')))
                        or (carpeta and (n in cls.PROPIOS or os.path.exists(os.path.join(p, '__init__.py'))))):
                    mal.append(p)
        return mal

    @classmethod
    def origenes(cls):
        """({módulo cargado: ruta}, [los que no salen de donde deben])."""
        rutas, mal = {}, []
        for n, m in sorted(sys.modules.items()):
            f = getattr(getattr(m, '__spec__', None), 'origin', None) or getattr(m, '__file__', None)
            f = f if isinstance(f, str) and (os.path.isabs(f) or f in ('built-in', 'frozen')) else 'en memoria'
            rutas[n] = f
            if n.split('.')[0] in cls.PROPIOS:                   # solo su .py exacto; ni el entorno, ni en memoria, ni un submódulo
                p = os.path.join(cls.PROPIOS[n.split('.')[0]], n + '.py')
                if n not in cls.PROPIOS or not f == getattr(m, '__file__', None) == p:
                    mal.append('%s <- %s' % (n, f))
                continue
            if n in ('__main__', '__mp_main__') or f in ('built-in', 'frozen', 'en memoria'):
                continue
            permitido = cls.PYTHON if n.split('.')[0] in sys.stdlib_module_names else (cls.PYTHON, cls.ENTORNO)
            if not f.startswith(permitido):
                mal.append('%s <- %s' % (n, f))
        return rutas, mal

    @classmethod
    def exigir(cls):
        mal = cls.extranos() + cls.origenes()[1]
        if mal:
            raise SystemExit('ALTO: hay archivos o módulos que pueden suplantar al código revisado: %s' % mal)


if not any(getattr(b, 'ETER21', False) for b in sys.meta_path):
    sys.meta_path[sys.meta_path.index(PathFinder)] = Modulos
Modulos.exigir()
# ---------------- fin del aislamiento ----------------
import argparse
import csv
import hashlib
import io
import json
import math
import time
import urllib.request

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
LAB19 = os.path.join(os.path.expanduser('~'), 'lab19')
REGLA_SHA = '89d0f8cb28fdabe43df4ca3e111cbe3457c0a736c60dd640ce17dc35c35de18c'
PUBLICADO = 'https://raw.githubusercontent.com/fermadeincolombia/eter/main/experimentos/21/puntajes21-sha256.md'
SEMILLAS = (411, 412, 413, 414, 415)
MODELOS = ('B', 'C', 'CN', 'A')
CONTROL = 'C0'
CONFIRMATORIAS = ('3DPrinter', 'AirCompressor', 'BrushlessMotor', 'HairDryer', 'RoboticArm', 'Scanner', 'ToothBrush', 'ToyCircuit')
SEGUIMIENTO = ('HoveringDrone',)
PARES = (('C', 'B'), ('C', 'A'), ('C', 'CN'))                 # H1, H2, H3 (gatekeeping en ese orden)
PARES_EXPLORATORIOS = (('C', 'C0'), ('CN', 'B'), ('A', 'B'))
UMBRAL_MEDIA = 1.0                                            # §8: media ≥ +1
UMBRAL_R4 = 5.0                                               # §8 R4
N_MINIMO = 5                                                  # §7.1 punto 7
COSTO_R5 = 2.0                                                # §8 R5
LATENTES = ('C', 'CN', 'A')

PUNTAJES = os.path.join(AQUI, 'puntajes21.json')
TABLA = os.path.join(AQUI, 'tabla21.json')                  # §10.2 punto 6: código → nombre, solo después del sello
CONGELADO = os.path.join(AQUI, 'congelado21.json')
BITACORA = os.path.join(AQUI, 'bitacora21.txt')
MAN_B = os.path.join(LAB19, 'manifiesto19_B.json')
MAN_C = os.path.join(LAB19, 'manifiesto19_C.json')
MAN_D = os.path.join(AQUI, 'manifiesto21_D.json')
SALIDA = {e: os.path.join(AQUI, 'evaluar21_%s.json' % e) for e in 'dcba'}
RESULTADO = os.path.join(AQUI, 'resultado21.json')
ANTERIOR = {'d': None, 'c': 'd', 'b': 'c', 'a': 'b'}


def bitacora(texto):
    with io.open(BITACORA, 'a', encoding='utf-8') as b:
        b.write('%s %s\n' % (time.strftime('%Y-%m-%d %H:%M:%S'), texto))


def sha(f):
    h = hashlib.sha256()
    with io.open(f, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def alto(msg):
    bitacora('evaluar21 ALTO: ' + msg)
    sys.exit('ALTO: ' + msg)


# ---------------- el sello: sin esto no se lee ninguna etiqueta ----------------
def exigir_sellado(publicado=PUBLICADO):
    """§10 pasos 8–9: puntajes sellados por examen21, su SHA-256 publicado y el código igual al congelado."""
    Modulos.exigir()
    if not os.path.exists(PUNTAJES):
        alto('no existe puntajes21.json: primero el examen (paso 8).')
    h = sha(PUNTAJES)
    sellos = [l.split()[-1] for l in io.open(BITACORA, encoding='utf-8') if 'PUNTAJES SELLADOS' in l] if os.path.exists(BITACORA) else []
    if sellos != [h]:
        alto('el SHA-256 de puntajes21.json no es el único que examen21 anotó al sellar (%s).' % sellos)
    try:
        with urllib.request.urlopen(publicado, timeout=30) as r:
            pagina = r.read().decode('utf-8', 'replace')
    except Exception as e:                                               # 404, sin red, sin respuesta o respuesta cortada
        alto('no se pudo leer %s (%s: %s): no se lee ninguna etiqueta (§10 paso 8).' % (publicado, type(e).__name__, e))
    if h not in pagina:
        alto('el SHA-256 %s no está publicado en %s: no se lee ninguna etiqueta (§10 paso 8).' % (h, publicado))
    cg = json.load(io.open(CONGELADO))
    if 'evaluar21.py' not in cg['codigo'] or {f: sha(os.path.join(AQUI, f)) for f in cg['codigo']} != cg['codigo']:
        alto('el código no coincide con congelado21.json (§11).')
    p = json.load(io.open(PUNTAJES))
    regla = p.get('regla_sha256')
    if regla != REGLA_SHA:
        alto('puntajes21.json %s; esta evaluación exige la regla %s.' % ('dice regla %s' % regla if regla else 'no identifica su regla', REGLA_SHA))
    if p.get('congelado21_sha256') != sha(CONGELADO):
        alto('puntajes21.json no se calculó con este congelado.')
    return h, deshacer_codigos(p, cg)


def deshacer_codigos(p, cg):
    """§10.2 punto 6, solo después del sello: con tabla21.json (la congelada) cada código vuelve a su nombre, y los
    puntajes de cada unidad vuelven al orden de su manifiesto. Así el resto de evaluar21 no cambia."""
    if not (sha(TABLA) == p.get('tabla21_sha256') == cg.get('tabla21_sha256')):
        alto('tabla21.json no es la congelada ni la de puntajes21.json.')
    tab = json.load(io.open(TABLA))['codigos']
    conjs = {k.split('|')[0] for k in p['nombres_examen']}
    man = {c: json.load(io.open(f))['unidades'] for c, f in (('B', MAN_B), ('C', MAN_C), ('D', MAN_D)) if c in conjs}
    for k, codigos in list(p['nombres_examen'].items()):
        partes = k.split('|')
        conj, u, g = partes[0], partes[1], ('destino' if len(partes) == 3 else 'examen')
        quiero = [a['ruta'] for a in man[conj][u]['destino_exploratorio' if g == 'destino' else 'examen']]
        nombres = [tab[c][3] for c in codigos]
        if any(tab[c][:3] != [conj, u, g] for c in codigos) or sorted(nombres) != sorted(quiero) or len(set(quiero)) != len(quiero):
            alto('%s: los códigos de puntajes21.json no corresponden a su manifiesto.' % k)
        pos = {n: j for j, n in enumerate(nombres)}
        perm = [pos[n] for n in quiero]                                  # índice del manifiesto -> posición puntuada
        for corr in p['corridas'].values():
            r = (corr.get('puntajes') or {}).get('%s|%s' % (conj, u))
            if r and g in r:
                for campo, v in r[g].items():
                    if isinstance(v, list):
                        if len(v) != len(perm):
                            alto('%s: %s no tiene un valor por clip.' % (k, campo))
                        r[g][campo] = [v[j] for j in perm]
        p['nombres_examen'][k] = quiero
    return p


def exigir_etapa(etapa):
    previa = ANTERIOR[etapa]
    if os.path.exists(SALIDA[etapa]):
        alto('la etapa %s ya se hizo; no se vuelve a calcular.' % etapa)
    if previa and not os.path.exists(SALIDA[previa]):
        alto('falta la etapa %s: el orden del paso 9 es d, c, b, a.' % previa)


# ---------------- estadística (§7) ----------------
def auc(S, y):
    """AUC × 100 (= 100 · roc_auc_score de eter16), por rangos con empates promediados (Mann–Whitney)."""
    S, y = np.asarray(S, float), np.asarray(y, int)
    orden = np.argsort(S, kind='mergesort')
    r = np.empty(len(S))
    i = 0
    Ss = S[orden]
    while i < len(S):
        j = i
        while j + 1 < len(S) and Ss[j + 1] == Ss[i]:
            j += 1
        r[orden[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    n1, n0 = int((y == 1).sum()), int((y == 0).sum())
    return 100 * (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def t_crit(p, gl):
    from scipy import stats
    return float(stats.t.ppf(p, gl))


def ic(vals, p=0.975):
    v = np.asarray(vals, float); n = len(v)
    m = float(v.mean()) if n else float('nan')
    de = float(v.std(ddof=1)) if n > 1 else float('nan')
    h = t_crit(p, n - 1) * de / math.sqrt(n) if n > 1 else float('nan')
    return dict(media=m, de=de, n=n, inf=m - h, sup=m + h)


def corrida_nula(d):
    """§7: falla técnica, corrida perdida, NaN o divergencia -> AUC 50 en TODAS sus unidades."""
    if d.get('falla_tecnica') or d.get('perdida'):
        return 'falla técnica o NaN en el entrenamiento'
    for k, v in (d.get('puntajes') or {}).items():
        if v is None:
            return 'sin puntajes en %s' % k
        for g in v.values():
            if g['no_finitos'] or not all(math.isfinite(x) for x in g['S']):
                return 'puntajes no finitos en %s' % k
    return None


def tabla(p, conj, y, unidades, grupo='examen', medida='S'):
    """T[modelo][unidad][s] = AUC. Corrida nula -> 50 en todas sus unidades."""
    T, nulas = {}, {}
    for M in MODELOS + (CONTROL,):
        T[M] = {}
        for s in SEMILLAS:
            d = p['corridas']['%s_s%d' % (M, s)]
            nula = corrida_nula(d)
            if nula:
                nulas['%s_s%d' % (M, s)] = nula
            for u in unidades:
                if nula:
                    a = 50.0
                else:
                    v = d['puntajes']['%s|%s' % (conj, u)]
                    S = v[grupo][medida] if grupo in v else None
                    if S is None:                       # p. ej., coseno de B: no existe
                        continue
                    a = auc(S, y[u])
                T[M].setdefault(u, {})[s] = a
    return T, nulas


def comparar(T, a, b, us):
    du = {u: float(np.mean([T[a][u][s] - T[b][u][s] for s in SEMILLAS])) for u in us}
    ps = [float(np.mean([T[a][u][s] - T[b][u][s] for u in us])) for s in SEMILLAS]
    return dict(entre_maquinas=ic(list(du.values())), por_semilla=ic(ps), a_favor=int(sum(v > 0 for v in du.values())),
                necesarias=int(math.ceil(5 * len(us) / 7)), delta_u=du, delta_por_semilla=dict(zip(map(str, SEMILLAS), ps)))


def cuatro(c):
    """§8: media ≥ +1; IC entre máquinas con límite inferior > 0; IC por semillas con límite inferior > 0; conteo."""
    req = dict(media=c['entre_maquinas']['media'] >= UMBRAL_MEDIA, ic_maquinas=c['entre_maquinas']['inf'] > 0,
               ic_semillas=c['por_semilla']['inf'] > 0, conteo=c['a_favor'] >= c['necesarias'])
    return all(req.values()), req


def medias(T, us):
    return {M: {u: float(np.mean(list(T[M][u].values()))) for u in us if u in T[M]} for M in T}


def descriptivo(T, us):
    """Réplicas y seguimiento: las mismas cuentas, rotuladas como descripción (no deciden)."""
    out = dict(auc_medio=medias(T, us))
    if len(us) >= 2:
        out['comparaciones'] = {'%s-%s' % ab: comparar(T, ab[0], ab[1], us) for ab in PARES + PARES_EXPLORATORIOS}
    return out


# ---------------- lectura de etiquetas (solo después de exigir_sellado) ----------------
def leer_gt(carpeta, maq):
    f = os.path.join(carpeta, 'ground_truth_%s_section_00_test.csv' % maq)
    filas = [r for r in csv.reader(io.open(f, encoding='utf-8')) if r]
    gt = {os.path.basename(r[0]): int(r[-1]) for r in filas}
    if len(gt) != len(filas) or set(gt.values()) - {0, 1}:
        alto('%s: nombres repetidos o valores distintos de 0 y 1.' % f)
    return gt, os.path.relpath(f, carpeta), sha(f)


def y_de(gt, nombres, donde):
    falta = [n for n in nombres if os.path.basename(n) not in gt]
    if falta:
        alto('%s: %d clips sin etiqueta (%s…).' % (donde, len(falta), falta[0]))
    return np.array([gt[os.path.basename(n)] for n in nombres])


# ---------------- (a) D: examen confirmatorio ----------------
def orden_npz(d, campo, quiero, que):
    """Tras el sello y ANTES de abrir cualquier etiqueta: el preparador tomó los clips de C y D en el orden del .npz y les
    puso el nombre del manifiesto; aquí se comprueba que el campo de nombres del .npz (que no entró a ninguna jaula) dice lo
    mismo, en el mismo orden. Si no coincide: ALTO. No se reordena ni se corrige nada, no se calcula ningún resultado y no
    se escribe ninguna salida de la etapa."""
    z = np.load(os.path.expanduser(d['npz']))
    if [str(x) for x in z[campo]] != quiero:
        alto('%s: el orden del .npz no es el del manifiesto.' % que)


def etapa_d(args, h, p):
    t0 = time.strftime('%Y-%m-%d %H:%M:%S')
    man = json.load(io.open(MAN_D))['unidades']
    y, y_mezcla, archivos = {}, {}, {}
    for u in CONFIRMATORIAS + SEGUIMIENTO:                 # ANTES de abrir cualquier etiqueta: si el orden no coincide, ALTO
        orden_npz(man[u], 'examen_nombres', p['nombres_examen']['D|' + u], 'D %s examen' % u)
        orden_npz(man[u], 'destino_nombres', p['nombres_examen']['D|%s|destino' % u], 'D %s destino' % u)
    bitacora('evaluar21 (a): lectura de ground_truth_data de D (%s, commit %s)' % (args.gt_d, args.commit_d))
    for u in CONFIRMATORIAS + SEGUIMIENTO:
        gt, rel, hs = leer_gt(args.gt_d, u)
        archivos[rel] = hs
        nx, nd = p['nombres_examen']['D|' + u], p['nombres_examen']['D|%s|destino' % u]
        if nx != [a['ruta'] for a in man[u]['examen']] or nd != [a['ruta'] for a in man[u]['destino_exploratorio']]:
            alto('D %s: los nombres de puntajes21.json no son los del manifiesto.' % u)
        y[u] = y_de(gt, nx, 'D ' + u)
        y_mezcla[u] = np.concatenate([y[u], y_de(gt, nd, 'D %s destino' % u)])
    V = [u for u in CONFIRMATORIAS if (y[u] == 0).any() and (y[u] == 1).any()]           # §7.1 punto 1
    n = len(V)
    fuera = [u for u in CONFIRMATORIAS if u not in V]
    calculables = V + [u for u in SEGUIMIENTO if (y[u] == 0).any() and (y[u] == 1).any()]
    T, nulas = tabla(p, 'D', y, calculables)
    out = dict(etapa='(a) D, examen confirmatorio', hora_lectura=t0, puntajes_sha256=h, regla_sha256=REGLA_SHA,
               evaluador=dict(commit=args.commit_d, archivos_sha256=archivos), V=V, n=n, fuera_de_V=fuera,
               fuera_de_V_texto={u: 'AUC no calculable' for u in fuera}, corridas_nulas=nulas,
               clips={u: dict(sanos=int((y[u] == 0).sum()), anomalos=int((y[u] == 1).sum())) for u in y},
               auc_medio=medias(T, calculables), auc_por_semilla=T)
    # R1–R3 con gatekeeping fijo H1 -> H2 -> H3 (§7)
    if n < N_MINIMO:
        out['veredicto'] = 'Examen en D inconcluso: solo %d unidades con AUC calculable' % n         # §7.1 punto 7
        out['R4'] = dict(solo_descripcion=True, **r4(T, V))
    else:
        R, out['veredicto'] = veredicto_d([comparar(T, a, b, V) for a, b in PARES], n, fuera)
        out.update(R)
        out['R4'] = r4(T, V)
    out['R5'] = r5(p['r5'])
    out['R6'] = r6(p)
    hd = SEGUIMIENTO[0]
    out['seguimiento_HoveringDrone'] = dict(
        nota='Seguimiento descriptivo (§6.3): sin intervalos confirmatorios ni conteos.', unidad=hd,
        auc_medio={M: out['auc_medio'][M].get(hd) for M in T},
        delta={'%s-%s' % ab: float(np.mean([T[ab[0]][hd][s] - T[ab[1]][hd][s] for s in SEMILLAS]))
               for ab in PARES + PARES_EXPLORATORIOS} if hd in calculables else 'AUC no calculable')
    # exploratorios (§3.1, §4, §6.1): no deciden
    exp = dict(nota='Exploratorio: no decide.')
    exp['auc_mezcla_de_dominios'] = mezcla(p, y_mezcla, V)
    for medida in ('l2_crudo', 'coseno'):
        Tx, _ = tabla(p, 'D', y, V, medida=medida)
        exp['auc_' + medida] = medias(Tx, V)
    if n >= 2:
        exp['comparaciones'] = {'%s-%s' % ab: comparar(T, ab[0], ab[1], V) for ab in PARES_EXPLORATORIOS}
    out['exploratorio'] = exp
    guardar('d', out)
    print('(a) D: V = %d de 8 %s | %s' % (n, fuera or '', out['veredicto']))
    for k in (1, 2, 3):
        if 'R%d' % k in out:
            R = out['R%d' % k]
            print('  R%d %s: media %+.2f, IC máquinas [%.2f, %.2f], IC semillas [%.2f, %.2f], a favor %d/%d -> %s%s' % (
                k, R['comparacion'], R['entre_maquinas']['media'], R['entre_maquinas']['inf'], R['entre_maquinas']['sup'],
                R['por_semilla']['inf'], R['por_semilla']['sup'], R['a_favor'], n, 'PASA' if R['pasa'] else 'no pasa',
                ' (exploratoria)' if R['exploratoria'] else ''))
    print('  R4 %s | R5 %s | R6 %s' % (out['R4']['pasa'], out['R5'].get('pasa'), out['R6']['colapsadas']))


def mezcla(p, y_mezcla, us):
    """AUC con examen (fuente) + destino juntos, mismo puntaje S y misma huella (§6.1, exploratorio)."""
    out = {}
    for M in MODELOS + (CONTROL,):
        out[M] = {}
        for u in us:
            vals = []
            for s in SEMILLAS:
                d = p['corridas']['%s_s%d' % (M, s)]
                if corrida_nula(d):
                    vals.append(50.0)
                    continue
                v = d['puntajes']['D|' + u]
                vals.append(auc(v['examen']['S'] + v['destino']['S'], y_mezcla[u]))
            out[M][u] = float(np.mean(vals))
    return out


def clasificar(c):
    """§8.0: PASA si cumple los cuatro requisitos; si no, INCONCLUSO cuando el IC 95 % entre máquinas (sin redondear)
    incluye a la vez el 0 y el +1 (límite inferior ≤ 0 y límite superior ≥ +1); si no, FALLA."""
    pasa, req = cuatro(c)
    m = c['entre_maquinas']
    if pasa:
        return 'PASA', req
    return ('INCONCLUSO' if m['inf'] <= 0 and m['sup'] >= UMBRAL_MEDIA else 'FALLA'), req


def veredicto_d(comps, n, fuera):
    """R1, R2 y R3 con gatekeeping fijo H1 -> H2 -> H3 (§7): solo PASA abre la siguiente; INCONCLUSO cuenta como
    «no pasó» (§8.0). Las exploratorias también se clasifican y publican, pero no deciden ni agregan texto."""
    R, textos, abierta = {}, [], True
    for k, ((a, b), c) in enumerate(zip(PARES, comps), 1):
        estado, req = clasificar(c)
        R['R%d' % k] = dict(comparacion='%s-%s' % (a, b), clasificacion=estado, pasa=estado == 'PASA', requisitos=req,
                            exploratoria=not abierta, **c)
        if abierta:
            textos.append(texto_r(k, estado, n, fuera))
            abierta = estado == 'PASA'
    return R, ' '.join(t for t in textos if t)


INCONCLUSO_BASE = ('Resultado inconcluso: el intervalo entre máquinas incluye a la vez ningún efecto (0) y el efecto mínimo '
                   'exigido (+1), así que estos datos no permiten decidir ')


def texto_r(k, estado, n, fuera):
    """§8.1, redacción fijada antes (v0.8: las frases de falla solo con FALLA; INCONCLUSO con su propia frase)."""
    if estado == 'INCONCLUSO':
        return INCONCLUSO_BASE + {
            1: 'si predecir en el espacio latente mejora la detección frente a predecir el cuadro mel. R2 y R3 pasan a exploratorias.',
            2: 'el aporte de la memoria resonante (C − A). R3 pasa a exploratoria.',
            3: 'el aporte de la resonancia y no solo de la memoria (C − C-N).'}[k]
    pasa = estado == 'PASA'
    if k == 1:
        if not pasa:
            return ('No se demostró que predecir en el espacio latente mejore la detección en máquinas nunca vistas frente a '
                    'predecir el cuadro mel. R2 y R3 pasan a exploratorias.')
        donde = 'En ocho máquinas nunca vistas' if n == 8 else 'En las %d máquinas con AUC calculable (fuera: %s)' % (n, ', '.join(fuera))
        return (donde + ' de la evaluación de DCASE 2024 (dominio fuente), predecir la representación latente del cuadro '
                'siguiente mejoró la detección frente a predecir el cuadro mel, con la misma memoria resonante y una cantidad '
                'comparable de parámetros optimizados por gradiente, conforme a los criterios predefinidos. Una novena máquina, '
                'HoveringDrone, se excluyó del análisis confirmatorio por una exposición de custodia previa al examen.')
    if k == 2:
        return None if pasa else ('…no se demostró que la memoria resonante aporte dentro del objetivo latente frente a una '
                                  'JEPA sin memoria.')
    return None if pasa else '…no se demostró que el aporte sea de la resonancia y no de tener memoria.'


def r4(T, V):
    """§8 R4: en ninguna unidad de V el promedio de C queda más de 5 puntos por debajo del de B."""
    dif = {u: float(np.mean(list(T['C'][u].values())) - np.mean(list(T['B'][u].values()))) for u in V}
    malas = [u for u, d in dif.items() if d < -UMBRAL_R4]
    return dict(pasa=not malas, C_menos_B=dif, unidades_mas_de_5_abajo=malas)


def r5(r):
    """§8 R5: max_C ≤ 2 × max_B (medido por examen21 en D, sin etiquetas)."""
    if not (r.get('C', {}).get('medible') and r.get('B', {}).get('medible')):
        return dict(pasa=None, motivo='R5 no medible', medicion=r)
    return dict(pasa=r['C']['max_ms'] <= COSTO_R5 * r['B']['max_ms'], cociente=r['C']['max_ms'] / r['B']['max_ms'],
                max_C_ms=r['C']['max_ms'], max_B_ms=r['B']['max_ms'], n_C=r['C']['n'], n_B=r['B']['n'], medicion=r)


def r6(p):
    """§8 R6: corridas colapsadas (media de las DE de z < 0,01 al final del entrenamiento, §2.4)."""
    col, curvas = {}, {}
    for M in LATENTES:
        k = []
        for s in SEMILLAS:
            d = p['corridas']['%s_s%d' % (M, s)]
            c = d.get('colapso') or []
            curvas['%s_s%d' % (M, s)] = c
            if c and c[-1].get('colapso'):
                k.append(s)
        col[M] = k
    texto = {M: 'con colapso en %d de 5 corridas' % len(k) for M, k in col.items() if len(k) > 1}
    return dict(colapsadas={M: len(k) for M, k in col.items()}, semillas=col, rotulo=texto, curvas=curvas)


# ---------------- (b) C, (c) B, (d) A: descripción ----------------
def etapa_c(args, h, p):
    t0 = time.strftime('%Y-%m-%d %H:%M:%S')
    y, archivos = {}, {}
    for u, d in json.load(io.open(MAN_C))['unidades'].items():   # ANTES de abrir cualquier etiqueta
        orden_npz(d, 'examen_nombres', p['nombres_examen']['C|' + u], 'C ' + u)
    bitacora('evaluar21 (b): lectura de ground_truth_data de C (%s)' % args.gt_c)
    for u, d in json.load(io.open(MAN_C))['unidades'].items():
        gt, rel, hs = leer_gt(args.gt_c, u.rsplit('_s', 1)[0])                  # como examen19.etiquetas()
        archivos[rel] = hs
        if p['nombres_examen']['C|' + u] != [a['ruta'] for a in d['examen']]:
            alto('C %s: los nombres de puntajes21.json no son los del manifiesto.' % u)
        y[u] = y_de(gt, p['nombres_examen']['C|' + u], 'C ' + u)
    V = sorted(u for u in y if (y[u] == 0).any() and (y[u] == 1).any())        # §7.1 punto 10 (V de ÉTER-19 §7.1)
    T, nulas = tabla(p, 'C', y, V)
    out = dict(etapa='(b) C, seguimiento sobre un conjunto ya usado en ÉTER-19 (descriptivo)', hora_lectura=t0,
               archivos_sha256=archivos, V=V, n=len(V), corridas_nulas=nulas, **descriptivo(T, V))
    guardar('c', out)
    print('(b) C: seguimiento descriptivo, %d unidades válidas' % len(V))


def etapa_b(args, h, p):
    t0 = time.strftime('%Y-%m-%d %H:%M:%S')
    bitacora('evaluar21 (c): lectura de las etiquetas de B (.npz de ÉTER-18/19)')
    man = json.load(io.open(MAN_B))['unidades']
    y = {}
    for u, d in man.items():
        if sha(os.path.expanduser(d['npz'])) != d['npz_sha256']:
            alto('B %s: el .npz no tiene el SHA-256 del manifiesto.' % u)
        z = np.load(os.path.expanduser(d['npz']))
        idx = np.where((z['unidad'] == u) & (z['grupo'] == 'examen'))[0]
        nombres = [str(x) for x in z['nombre'][idx]]
        if nombres != p['nombres_examen']['B|' + u]:
            alto('B %s: el orden de los clips no es el de puntajes21.json.' % u)
        y[u] = z['etiqueta'][idx].astype(int)                                      # como examen19.etiquetas()
    V = sorted(u for u in y if (y[u] == 0).any() and (y[u] == 1).any())
    T, nulas = tabla(p, 'B', y, V)
    out = dict(etapa='(c) B, réplica descriptiva', hora_lectura=t0, V=V, n=len(V), corridas_nulas=nulas, **descriptivo(T, V))
    guardar('b', out)
    print('(c) B: réplica descriptiva, %d unidades válidas' % len(V))


def etapa_a(args, h, p):
    t0 = time.strftime('%Y-%m-%d %H:%M:%S')
    bitacora('evaluar21 (d): réplica en A (partición de ÉTER-19 A.7-1: 30 sanos y 60 fallas por unidad)')
    us = sorted(k.split('|', 1)[1] for k in p['corridas']['B_s411']['puntajes'] if k.startswith('A|'))
    y = {u: np.array([0] * 30 + [1] * 60) for u in us}                            # correr19.particion: y
    T, nulas = tabla(p, 'A', y, us)
    out = dict(etapa='(d) A, réplica descriptiva', hora_lectura=t0, unidades=us, n=len(us), corridas_nulas=nulas,
               **descriptivo(T, us))
    guardar('a', out)
    print('(d) A: réplica descriptiva, %d unidades' % len(us))


def publicar():
    faltan = [e for e in 'dcba' if not os.path.exists(SALIDA[e])]
    if faltan:
        alto('faltan las etapas %s.' % faltan)
    notas = io.open(BITACORA, encoding='utf-8').read()
    mal = [e for e in 'dcba' if 'evaluar21 etapa %s escrita: %s' % (e, sha(SALIDA[e])[:16]) not in notas]
    if mal:
        alto('etapas que cambiaron después de escribirse: %s.' % mal)
    todo = dict(regla_sha256=REGLA_SHA, puntajes_sha256=sha(PUNTAJES), congelado21_sha256=sha(CONGELADO),
                evaluar21_sha256=sha(os.path.abspath(__file__)),
                **{'D_confirmatorio' if e == 'd' else {'c': 'C_seguimiento', 'b': 'B_replica', 'a': 'A_replica'}[e]:
                   json.load(io.open(SALIDA[e])) for e in 'dcba'})
    with io.open(RESULTADO, 'w', encoding='utf-8') as f:
        json.dump(todo, f, indent=1, ensure_ascii=False, default=float)
    bitacora('evaluar21 (e): resultado21.json %s' % sha(RESULTADO))
    print('resultado21.json  sha256 %s' % sha(RESULTADO))


def guardar(e, out):
    with io.open(SALIDA[e] + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=1, ensure_ascii=False, default=float)
    os.replace(SALIDA[e] + '.tmp', SALIDA[e])
    bitacora('evaluar21 etapa %s escrita: %s' % (e, sha(SALIDA[e])[:16]))


def principal(argv=None, publicado=PUBLICADO):
    ap = argparse.ArgumentParser()
    ap.add_argument('etapa', choices=['d', 'c', 'b', 'a', 'publicar'])
    ap.add_argument('--gt-d')
    ap.add_argument('--commit-d')
    ap.add_argument('--gt-c')
    args = ap.parse_args(argv)
    h, p = exigir_sellado(publicado)                                  # antes de CUALQUIER lectura de etiquetas
    if args.etapa == 'publicar':
        return publicar()
    exigir_etapa(args.etapa)
    if args.etapa == 'd' and not (args.gt_d and args.commit_d):
        alto('la etapa d necesita --gt-d y --commit-d (§6.1: commit y sha256 de cada archivo).')
    if args.etapa == 'c' and not args.gt_c:
        alto('la etapa c necesita --gt-c (el evaluador de 2023 devuelto desde la custodia).')
    dict(d=etapa_d, c=etapa_c, b=etapa_b, a=etapa_a)[args.etapa](args, h, p)


if __name__ == '__main__':
    principal()
