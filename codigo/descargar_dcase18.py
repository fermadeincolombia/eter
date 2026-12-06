# ÉTER-18 — descargador del CONJUNTO B: DCASE 2021 Task 2, Development (Zenodo 4562016), gearbox y ToyTrain.
# Regla: claude/laboratorio-eter-18-regla.md (Anexo A, parte E).
#
# Igual que el de MIMII: NO baja los zips enteros; lee de Zenodo SOLO los audios elegidos (pedazos HTTP "Range").
# Solo dominio FUENTE: 30 sanos de train/ (aprender) + 30 sanos y hasta 60 fallas de source_test/ (examen).
# target_test/ NO se usa para nada (Anexo E.1).
# Selección: nombres ordenados y tomados a intervalos iguales (Anexo E.2), el mismo método del descargador de MIMII.
#
# Uso en Azure (lab18):
#   source ~/venv18/bin/activate && cd ~/lab18 && nice -n 19 python3 descargar_dcase18.py --solo-revisar
#   (mira lo que hay y lo que tomaría, sin bajar audio)  y luego:
#   nohup nice -n 19 python3 descargar_dcase18.py > ~/descarga_dcase.log 2>&1 &
#
# Licencia de los datos: CC BY-NC-SA 4.0 (solo uso NO comercial; los audios no se vuelven a publicar).
import io, os, re, sys, json, shutil, zipfile, urllib.request, hashlib
import numpy as np
from scipy.io import wavfile

BASE = os.environ.get('DCASE_BASE', 'https://zenodo.org/records/4562016/files/')
TIPOS = ['gearbox', 'ToyTrain']
SECCIONES = ['00', '01', '02']
N_APRENDER, N_SANOS_EX, N_FALLAS_MAX = 30, 30, 60
LARGO = 160000                                 # 10 s a 16 kHz
SAL = os.path.expanduser(os.environ.get('DCASE_SALIDA', '~/lab18/datos'))
DISCO_MIN_GB, MEM_MIN_MB = 2.0, 400

# patrones de nombre (Anexo E): train/section_00_source_train_normal_0000_<atributos>.wav
#                                source_test/section_00_source_test_{normal|anomaly}_0000[_<atributos>].wav
PATRON = re.compile(r'(^|/)(?P<carpeta>train|source_test|target_test)/section_(?P<sec>\d\d)_(?P<dom>source|target)_'
                    r'(?P<parte>train|test)_(?P<clase>normal|anomaly)_\d+.*\.wav$')


def revisar_maquina():
    libre = shutil.disk_usage(SAL if os.path.isdir(SAL) else os.path.expanduser('~')).free / 1e9
    mem = None
    try:
        for l in open('/proc/meminfo'):
            if l.startswith('MemAvailable'):
                mem = int(l.split()[1]) / 1024
    except OSError:
        pass
    print('Disco libre: %.1f GB | Memoria disponible: %s MB' % (libre, 'desconocida' if mem is None else int(mem)), flush=True)
    if libre < DISCO_MIN_GB or (mem is not None and mem < MEM_MIN_MB):
        sys.exit('NO SE CORRE: poco disco o poca memoria. No se tocó nada.')


class ArchivoRemoto(io.RawIOBase):
    """Un zip remoto leído por pedazos. Sin HEAD: pide bytes=0-0 y exige 206 (como descargar_mimii18.py)."""

    def __init__(self, url):
        self.url, self.pos, self.bytes_leidos = url, 0, 0
        req = urllib.request.Request(url, headers={'Range': 'bytes=0-0'})
        with urllib.request.urlopen(req, timeout=60) as r:
            if r.status != 206:
                raise RuntimeError('El servidor no respondió 206 (lectura por pedazos); no se sigue.')
            cr = r.headers.get('Content-Range', '')          # "bytes 0-0/123456"
            self.largo = int(cr.split('/')[-1])
            r.read()

    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.pos

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else (self.pos + off if whence == 1 else self.largo + off)
        return self.pos

    def read(self, n=-1):
        if n is None or n < 0:
            n = self.largo - self.pos
        if n == 0 or self.pos >= self.largo:
            return b''
        fin = min(self.pos + n, self.largo) - 1
        req = urllib.request.Request(self.url, headers={'Range': 'bytes=%d-%d' % (self.pos, fin)})
        for intento in range(5):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    if r.status != 206:
                        raise RuntimeError('respuesta %d en vez de 206' % r.status)
                    datos = r.read()
                break
            except Exception as e:
                if intento == 4:
                    raise
                print('  reintento por:', e, flush=True)
        self.pos += len(datos); self.bytes_leidos += len(datos)
        return datos

    def readinto(self, b):
        d = self.read(len(b)); b[:len(d)] = d; return len(d)


def a_intervalos(lista, n):
    """Nombres ordenados, tomados a intervalos iguales (mismo método que MIMII)."""
    lista = sorted(lista)
    paso = max(len(lista) // n, 1)
    return lista[::paso][:n]


def elegir(todos):
    """Devuelve {seccion: dict(aprender=[...], sanos_ex=[...], fallas=[...], disponibles={...})}."""
    por = {}
    for n in todos:
        m = PATRON.search(n)
        if not m:
            continue
        g = m.groupdict()
        if g['carpeta'] == 'target_test' or g['dom'] != 'source':
            continue                                    # Anexo E.1: target no se usa
        d = por.setdefault(g['sec'], dict(train=[], test_normal=[], test_anomaly=[]))
        if g['carpeta'] == 'train' and g['clase'] == 'normal':
            d['train'].append(n)
        elif g['carpeta'] == 'source_test':
            d['test_' + g['clase']].append(n)
    out = {}
    for sec in SECCIONES:
        d = por.get(sec, dict(train=[], test_normal=[], test_anomaly=[]))
        out[sec] = dict(aprender=a_intervalos(d['train'], N_APRENDER),
                        sanos_ex=a_intervalos(d['test_normal'], N_SANOS_EX),
                        fallas=a_intervalos(d['test_anomaly'], N_FALLAS_MAX),
                        disponibles={k: len(v) for k, v in d.items()})
    return out


def bajar_tipo(tipo, solo_revisar=False):
    destino = os.path.join(SAL, 'dcase18_%s.npz' % tipo)
    manifiesto = os.path.join(SAL, 'dcase18_%s_manifiesto.json' % tipo)
    if os.path.exists(destino) and os.path.exists(manifiesto):
        print('ya existe', destino); return
    url = BASE + 'dev_data_%s.zip' % tipo
    remoto = ArchivoRemoto(url)
    print(tipo, ': zip de %.2f GB en Zenodo, se leen solo los audios elegidos' % (remoto.largo / 1e9), flush=True)
    zf = zipfile.ZipFile(io.BufferedReader(remoto, buffer_size=1 << 16))
    todos = sorted(n for n in zf.namelist() if n.endswith('.wav'))
    print('  hay %d wav en el zip; ejemplos: %s' % (len(todos), todos[:2] + todos[-1:]), flush=True)
    sel = elegir(todos)
    problemas = []
    for sec, d in sel.items():
        print('  sección %s | disponibles %s | se toman aprender %d, sanos examen %d, fallas %d' % (
            sec, d['disponibles'], len(d['aprender']), len(d['sanos_ex']), len(d['fallas'])), flush=True)
        if len(d['aprender']) < N_APRENDER or len(d['sanos_ex']) < N_SANOS_EX or len(d['fallas']) == 0:
            problemas.append(sec)
    if problemas:
        sys.exit('ALTO: secciones %s no tienen lo que pide la regla. Revisar nombres; NO se cambia ningún número.' % problemas)
    if solo_revisar:
        print('  (solo revisión) leídos %.1f MB' % (remoto.bytes_leidos / 1e6)); return
    audios, etiquetas, unidades, grupos, nombres, filas = [], [], [], [], [], []
    for sec, d in sel.items():
        unidad = '%s_s%s' % (tipo, sec)
        for grupo, lista, et in (('aprender', d['aprender'], 0), ('examen', d['sanos_ex'], 0), ('examen', d['fallas'], 1)):
            for n in lista:
                crudo = zf.read(n)
                fs, a = wavfile.read(io.BytesIO(crudo))
                if fs != 16000:
                    sys.exit('ALTO: %s viene a %d Hz (se esperaba 16000).' % (n, fs))
                if a.ndim > 1:
                    a = a[:, 0]
                a = a[:LARGO].astype(np.int16)
                if len(a) < LARGO:
                    a = np.pad(a, (0, LARGO - len(a)))
                audios.append(a); etiquetas.append(et); unidades.append(unidad); grupos.append(grupo); nombres.append(n)
                filas.append(dict(ruta=n, sha256=hashlib.sha256(crudo).hexdigest(), unidad=unidad, tipo=tipo,
                                  seccion=sec, dominio='source', etiqueta=et, grupo=grupo))
        print('  %s listo: %d clips' % (unidad, sum(1 for u in unidades if u == unidad)), flush=True)
    # Anexo A.2: ningún archivo (ni copia) en los dos grupos
    h_apr = {f['sha256'] for f in filas if f['grupo'] == 'aprender'}
    h_ex = {f['sha256'] for f in filas if f['grupo'] == 'examen'}
    if h_apr & h_ex:
        sys.exit('ALTO: hay audios idénticos en aprender y examen: %d' % len(h_apr & h_ex))
    os.makedirs(SAL, exist_ok=True)
    tmp = destino + '.tmp.npz'
    np.savez_compressed(tmp, audio=np.stack(audios), etiqueta=np.array(etiquetas), unidad=np.array(unidades),
                        grupo=np.array(grupos), nombre=np.array(nombres), fs=16000)
    os.replace(tmp, destino)
    json.dump(dict(fuente=url, licencia='CC BY-NC-SA 4.0', selecciones={s: d['disponibles'] for s, d in sel.items()},
                   archivos=filas), open(manifiesto, 'w'), indent=1)
    h = hashlib.sha256(open(destino, 'rb').read()).hexdigest()
    print('listo %s (%.0f MB, leídos de Zenodo %.0f MB) huella %s' % (destino, os.path.getsize(destino) / 1e6,
                                                                       remoto.bytes_leidos / 1e6, h[:16]), flush=True)


if __name__ == '__main__':
    solo = '--solo-revisar' in sys.argv
    os.makedirs(SAL, exist_ok=True)
    revisar_maquina()
    for t in TIPOS:
        bajar_tipo(t, solo)
        revisar_maquina()
    print('TODO LISTO:', sorted(f for f in os.listdir(SAL) if f.startswith('dcase18_')))
