# ÉTER-18 — espectros mel y MANIFIESTOS de los conjuntos A (MIMII) y B (DCASE 2021).
# Regla: claude/laboratorio-eter-18-regla.md (Anexo A.1 y A.2).
# Los mel se calculan con eter16.mel, sin cambios (64 bandas, 16 kHz, igual que el 16 y el 17).
#
# Uso en Azure:  cd ~/lab18 && python3 mels18.py --datos ~/lab18/datos
# Sale:  mels18/<unidad>.npz  +  manifiesto18_A.json  +  manifiesto18_B.json  +  mels18_tiempo.json
import os, sys, glob, json, time, hashlib, argparse
import numpy as np

import eter16 as E

TIPOS_A = ['fan', 'pump', 'slider', 'valve']
IDS_A = ['id_00', 'id_02', 'id_04', 'id_06']
TIPOS_B = ['gearbox', 'ToyTrain']
SECCIONES_B = ['00', '01', '02']
UNIDADES_A = ['%s_%s' % (t, i) for t in TIPOS_A for i in IDS_A]
UNIDADES_B = ['%s_s%s' % (t, s) for t in TIPOS_B for s in SECCIONES_B]
SEMILLAS_MANIFIESTO = [0, 1, 301, 302, 303, 304, 305]
SAL = 'mels18'


def sha_archivo(f):
    h = hashlib.sha256()
    with open(f, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def buscar_A(datos, tipo):
    c = sorted(glob.glob(os.path.join(datos, 'mimii1[68]_%s.npz' % tipo)))
    if len(c) != 1:
        sys.exit('ALTO: para %s se esperaba UN archivo mimii16_/mimii18_%s.npz en %s y hay %s' % (tipo, tipo, datos, c))
    return c[0]


def grupos_A(y, s):
    """Los grupos de cada clip por semilla, con EXACTAMENTE la función de partición del 16/17 (E.particion_mimii)."""
    n = len(y)
    ap, ex, _ = E.particion_mimii(dict(mels=list(range(n)), y=y), s)
    g = np.array(['fuera'] * n, dtype=object)
    g[list(ap)] = 'aprender'; g[list(ex)] = 'examen'
    return g


def main(datos):
    os.makedirs(SAL, exist_ok=True)
    t_mel = []
    man = {}
    # ---------------- A: MIMII ----------------
    filas_A, huellas_npz = [], {}
    for tipo in TIPOS_A:
        f = buscar_A(datos, tipo)
        huellas_npz[os.path.basename(f)] = sha_archivo(f)
        d = np.load(f)
        audio = d['audio']
        for mid in IDS_A:
            unidad = '%s_%s' % (tipo, mid)
            sel = np.where(d['maquina'] == mid)[0]
            if len(sel) == 0:
                sys.exit('ALTO: no hay clips de %s en %s' % (unidad, f))
            y = d['etiqueta'][sel].astype(int)
            mels = []
            for a in audio[sel]:
                t0 = time.perf_counter(); mels.append(E.mel(a.astype(np.float32) / 32768.0)); t_mel.append(time.perf_counter() - t0)
            np.savez_compressed('%s/%s.npz' % (SAL, unidad), mels=np.stack(mels), y=y, nombre=d['nombre'][sel])
            G = {s: grupos_A(y, s) for s in SEMILLAS_MANIFIESTO}
            for j, i in enumerate(sel):
                filas_A.append(dict(ruta=str(d['nombre'][i]), sha256_audio=hashlib.sha256(audio[i].tobytes()).hexdigest(),
                                    unidad=unidad, dominio='MIMII 6 dB', etiqueta=int(y[j]),
                                    grupo_por_semilla={str(s): str(G[s][j]) for s in SEMILLAS_MANIFIESTO}))
            print('A %s: %d clips (%d sanos, %d fallas)' % (unidad, len(y), (y == 0).sum(), (y == 1).sum()), flush=True)
    man['A'] = dict(conjunto='A: MIMII (16 máquinas)', npz=huellas_npz, archivos=filas_A,
                    nota='Los grupos de aprender/examen cambian con la semilla (E.particion_mimii).')
    # ---------------- B: DCASE 2021 ----------------
    filas_B, huellas_npz = [], {}
    for tipo in TIPOS_B:
        f = os.path.join(datos, 'dcase18_%s.npz' % tipo)
        mf = os.path.join(datos, 'dcase18_%s_manifiesto.json' % tipo)
        if not (os.path.exists(f) and os.path.exists(mf)):
            print('AVISO: falta %s (correr descargar_dcase18.py). B queda sin espectros.' % f, flush=True)
            continue
        huellas_npz[os.path.basename(f)] = sha_archivo(f); huellas_npz[os.path.basename(mf)] = sha_archivo(mf)
        d = np.load(f); m = json.load(open(mf))
        por_nombre = {r['ruta']: r for r in m['archivos']}
        for sec in SECCIONES_B:
            unidad = '%s_s%s' % (tipo, sec)
            sel = np.where(d['unidad'] == unidad)[0]
            y = d['etiqueta'][sel].astype(int); grupo = d['grupo'][sel]
            mels = []
            for a in d['audio'][sel]:
                t0 = time.perf_counter(); mels.append(E.mel(a.astype(np.float32) / 32768.0)); t_mel.append(time.perf_counter() - t0)
            np.savez_compressed('%s/%s.npz' % (SAL, unidad), mels=np.stack(mels), y=y, grupo=grupo, nombre=d['nombre'][sel])
            for j, i in enumerate(sel):
                r = dict(por_nombre[str(d['nombre'][i])])
                r['sha256_audio'] = hashlib.sha256(d['audio'][i].tobytes()).hexdigest()
                r['grupo_por_semilla'] = 'fijo: %s (Anexo E.1)' % r['grupo']
                filas_B.append(r)
            print('B %s: aprender %d sanos | examen %d sanos + %d fallas' % (
                unidad, (grupo == 'aprender').sum(), ((grupo == 'examen') & (y == 0)).sum(), ((grupo == 'examen') & (y == 1)).sum()),
                flush=True)
    man['B'] = dict(conjunto='B: DCASE 2021 Task 2 dev, gearbox + ToyTrain, secciones 00-02, solo dominio fuente',
                    npz=huellas_npz, archivos=filas_B, licencia='CC BY-NC-SA 4.0',
                    nota='6 unidades máquina-sección de 2 tipos de máquina, no 6 máquinas físicas (Anexo E.3).')
    # Anexo A.2: ningún audio (ni copia) en aprender y examen a la vez
    for k, filas in (('A', filas_A), ('B', filas_B)):
        for s in (SEMILLAS_MANIFIESTO if k == 'A' else [None]):
            apr, ex = set(), set()
            for r in filas:
                g = r['grupo_por_semilla'][str(s)] if k == 'A' else r['grupo']
                (apr if g == 'aprender' else ex if g == 'examen' else set()).add((r['unidad'], r['sha256_audio']))
            if apr & ex:
                sys.exit('ALTO: conjunto %s, semilla %s: %d audios repetidos entre aprender y examen' % (k, s, len(apr & ex)))
        json.dump(man[k], open('manifiesto18_%s.json' % k, 'w'), indent=1)
        print('manifiesto18_%s.json: %d archivos, huella %s' % (k, len(filas), sha_archivo('manifiesto18_%s.json' % k)[:16]))
    json.dump(dict(mel_ms_media=1000 * float(np.mean(t_mel)), mel_ms_max=1000 * float(np.max(t_mel)), n=len(t_mel)),
              open('mels18_tiempo.json', 'w'), indent=1)
    print('Tiempo del mel por clip (igual para todos los modelos, Anexo G.3): media %.1f ms' % (1000 * np.mean(t_mel)))
    print('LISTO: %d unidades en %s/' % (len(glob.glob(SAL + '/*.npz')), SAL))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--datos', default=os.path.expanduser('~/lab18/datos'))
    main(ap.parse_args().datos)
