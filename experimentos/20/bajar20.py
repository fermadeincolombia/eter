#!/usr/bin/env python3
# ÉTER-20 — SOLO DESCARGA E INVENTARIO de bases públicas de vibración (no entrena nada, no mira resultados).
# Permitido antes de la regla: es verificar fuentes (anexo de elegibilidad v0.1). El código de modelos va DESPUÉS
# de publicar la regla. Corre en lab18: ~/lab20.
#   python3 bajar20.py            ensayo: muestra disco libre y qué bajaría (no baja nada)
#   python3 bajar20.py --commit   baja IMS (NASA) y Paderborn (KAt) y escribe manifiesto20.json con sha256
import hashlib, html.parser, json, os, shutil, sys, time, urllib.request

AQUI = os.path.expanduser('~/lab20/datos')
FUENTES = {
    'ims': ['https://data.nasa.gov/docs/legacy/IMS.zip'],
    'paderborn': 'https://groups.uni-paderborn.de/kat/BearingDataCenter/',   # se listan los .rar del índice
}
UA = {'User-Agent': 'Mozilla/5.0 (ETER-20 investigacion; fermadeincolombia)'}


class Enlaces(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.v = []
    def handle_starttag(self, t, a):
        if t == 'a':
            h = dict(a).get('href', '')
            if h.lower().endswith(('.rar', '.zip', '.pdf', '.xlsx', '.xls')):
                self.v.append(h)


def leer(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read().decode('utf-8', 'replace')


def lista():
    plan = [('ims', u) for u in FUENTES['ims']]
    try:
        p = Enlaces(); p.feed(leer(FUENTES['paderborn']))
        for h in sorted(set(p.v)):
            plan.append(('paderborn', urllib.request.urljoin(FUENTES['paderborn'], h)))
    except Exception as e:
        print('AVISO: no pude leer el índice de Paderborn:', e)
    return plan


def sha(ruta):
    h = hashlib.sha256()
    with open(ruta, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def bajar(url, destino):
    if os.path.exists(destino) and os.path.getsize(destino) > 0:
        return 'ya estaba'
    tmp = destino + '.parcial'
    for intento in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(tmp, 'wb') as f:
                shutil.copyfileobj(r, f, 1 << 20)
            os.replace(tmp, destino); return 'ok'
        except Exception as e:
            print('   reintento %d: %s' % (intento + 1, e)); time.sleep(10)
    return 'FALLO'


def main():
    os.makedirs(AQUI, exist_ok=True)
    libre = shutil.disk_usage(AQUI).free / 1e9
    plan = lista()
    print('Disco libre en %s: %.1f GB' % (AQUI, libre))
    print('Archivos a bajar: %d (IMS %d, Paderborn %d)' % (len(plan), sum(b == 'ims' for b, _ in plan),
                                                          sum(b == 'paderborn' for b, _ in plan)))
    for b, u in plan[:6]:
        print('  ', b, u)
    if len(plan) > 6:
        print('   …')
    if libre < 40:
        sys.exit('ALTO: menos de 40 GB libres; no se baja nada.')
    if '--commit' not in sys.argv:
        print('ENSAYO: no se bajó nada. Para bajar: python3 bajar20.py --commit'); return
    man = {}
    for i, (b, u) in enumerate(plan, 1):
        d = os.path.join(AQUI, b); os.makedirs(d, exist_ok=True)
        destino = os.path.join(d, os.path.basename(u))
        estado = bajar(u, destino)
        print('[%d/%d] %s %s -> %s' % (i, len(plan), b, os.path.basename(u), estado), flush=True)
        if estado != 'FALLO':
            man[b + '/' + os.path.basename(u)] = dict(url=u, bytes=os.path.getsize(destino), sha256=sha(destino))
    json.dump(man, open(os.path.expanduser('~/lab20/manifiesto20.json'), 'w'), indent=1)
    print('LISTO: %d archivos en el manifiesto ~/lab20/manifiesto20.json' % len(man))


if __name__ == '__main__':
    main()
