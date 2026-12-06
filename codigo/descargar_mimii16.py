# ÉTER-16b — descargador LIVIANO de MIMII (16 máquinas a 6 dB).
# NO baja los zips de 10 GB: lee de Zenodo SOLO los audios elegidos (peticiones HTTP con "Range"),
# así el disco solo recibe el resultado (~150 MB por tipo de máquina, ~600 MB en total).
# Cuida el servidor: revisa disco y memoria ANTES de empezar, corre con prioridad baja y un tipo a la vez.
# Uso en la EC2:
#   source ~/lab_venv/bin/activate && nice -n 19 python3 descargar_mimii16.py
# Para probar sin bajar nada:  python3 descargar_mimii16.py --solo-revisar
import io, os, sys, shutil, zipfile, urllib.request, hashlib
import numpy as np
from scipy.io import wavfile

BASE = os.environ.get('MIMII_BASE', 'https://zenodo.org/records/3384388/files/')
TIPOS = ['fan', 'pump', 'slider', 'valve']
IDS = ['id_00', 'id_02', 'id_04', 'id_06']
N = 60                                         # 60 sanos + 60 con falla por máquina
SAL = os.path.expanduser(os.environ.get('MIMII_SALIDA', '~/lab_datos'))
DISCO_MIN_GB = 2.0                             # si queda menos libre, no arranca
MEM_MIN_MB = 400                               # si hay menos memoria disponible, no arranca


def revisar_maquina():
    libre = shutil.disk_usage(os.path.dirname(SAL) or '/').free / 1e9
    mem = None
    try:
        for l in open('/proc/meminfo'):
            if l.startswith('MemAvailable'):
                mem = int(l.split()[1]) / 1024
    except OSError:
        pass
    print('Disco libre: %.1f GB (mínimo %.1f) | Memoria disponible: %s MB (mínimo %d)'
          % (libre, DISCO_MIN_GB, 'desconocida' if mem is None else int(mem), MEM_MIN_MB), flush=True)
    if libre < DISCO_MIN_GB or (mem is not None and mem < MEM_MIN_MB):
        sys.exit('NO SE CORRE: poco disco o poca memoria. No se tocó nada.')


class ArchivoRemoto(io.RawIOBase):
    """Un zip remoto que se lee por pedazos (HTTP Range), sin bajarlo entero."""

    def __init__(self, url):
        self.url, self.pos = url, 0
        req = urllib.request.Request(url, method='HEAD')
        with urllib.request.urlopen(req, timeout=60) as r:
            self.largo = int(r.headers['Content-Length'])
            if r.headers.get('Accept-Ranges', '') != 'bytes':
                raise RuntimeError('El servidor no acepta lectura por pedazos; no se sigue.')
        self.bytes_leidos = 0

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
        for intento in range(4):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    datos = r.read()
                break
            except Exception as e:
                if intento == 3:
                    raise
                print('  reintento por:', e, flush=True)
        self.pos += len(datos); self.bytes_leidos += len(datos)
        return datos

    def readinto(self, b):
        d = self.read(len(b)); b[:len(d)] = d; return len(d)


def bajar_tipo(tipo, solo_revisar=False):
    destino = os.path.join(SAL, 'mimii16_%s.npz' % tipo)
    if os.path.exists(destino):
        print('ya existe', destino); return
    url = BASE + '6_dB_%s.zip' % tipo
    remoto = ArchivoRemoto(url)
    print(tipo, ': zip de %.1f GB en Zenodo, se leen solo los audios elegidos' % (remoto.largo / 1e9), flush=True)
    zf = zipfile.ZipFile(io.BufferedReader(remoto, buffer_size=1 << 16))
    todos = sorted(n for n in zf.namelist() if n.endswith('.wav'))
    audios, etiquetas, maquinas, nombres = [], [], [], []
    for mid in IDS:
        for clase, et in (('normal', 0), ('abnormal', 1)):
            sel = [n for n in todos if '/%s/%s/' % (mid, clase) in n]
            paso = max(len(sel) // N, 1)
            elegidos = sel[::paso][:N]
            print('  %s %s %s: hay %d, se toman %d' % (tipo, mid, clase, len(sel), len(elegidos)), flush=True)
            if solo_revisar:
                continue
            for n in elegidos:
                fs, a = wavfile.read(io.BytesIO(zf.read(n)))
                if a.ndim > 1:
                    a = a[:, 0]
                audios.append(a[:160000].astype(np.int16)); etiquetas.append(et); maquinas.append(mid); nombres.append(n)
    if solo_revisar:
        print('  (solo revisión) leídos %.1f MB' % (remoto.bytes_leidos / 1e6)); return
    os.makedirs(SAL, exist_ok=True)
    tmp = destino + '.tmp.npz'
    np.savez_compressed(tmp, audio=np.stack(audios), etiqueta=np.array(etiquetas), maquina=np.array(maquinas),
                        nombre=np.array(nombres), fs=16000)
    os.replace(tmp, destino)
    h = hashlib.sha256(open(destino, 'rb').read()).hexdigest()
    print('listo %s (%.0f MB, leídos de Zenodo %.0f MB) huella %s' % (destino, os.path.getsize(destino) / 1e6,
                                                                       remoto.bytes_leidos / 1e6, h[:16]), flush=True)


if __name__ == '__main__':
    solo = '--solo-revisar' in sys.argv
    revisar_maquina()
    for t in TIPOS:
        bajar_tipo(t, solo)
        revisar_maquina()
    print('TODO LISTO:', sorted(f for f in os.listdir(SAL) if f.startswith('mimii16_')) if os.path.isdir(SAL) else [])
