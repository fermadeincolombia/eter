# Corre el ÉTER-16 con unas semillas. Uso: python3 correr16.py etiqueta s1 s2 ...
# Guarda por semilla: AUC de cada especialista en cada máquina, señales, y las decisiones del coordinador
# en las dos vueltas. Las reglas se califican aparte (reglas16.py).
import sys, json, time, numpy as np
import eter16 as E

etiqueta, semillas = sys.argv[1], [int(s) for s in sys.argv[2:]]
D = '/home/claude/datos/'
t0 = time.time()
MIMII = E.cargar_mimii(D + 'mimii_fan.npz', D + 'mimii_valve.npz')
CWRU = E.cargar_cwru(D + 'cwru.npz')
print('datos listos %.0fs' % (time.time() - t0), {k: len(v['mels']) for k, v in MIMII.items()},
      {k: (len(v['aprender']), len(v['examen'])) for k, v in CWRU.items()}, flush=True)

VUELTAS = {'V1': (['fan_id_00', 'valve_id_00'], ['fan_id_02', 'valve_id_02']),
           'V2': (['fan_id_02', 'valve_id_02'], ['fan_id_00', 'valve_id_00'])}
salida = []
for s in semillas:
    fila = dict(semilla=s, maq={}, cwru={})
    # 1. cada máquina MIMII: especialistas, puntajes, AUC, señales
    import os; os.makedirs('cache16', exist_ok=True)
    for nombre, maq in MIMII.items():
        cache = 'cache16/s%d_%s.json' % (s, nombre)
        if os.path.exists(cache):
            fila['maq'][nombre] = json.load(open(cache)); print('cache', s, nombre, flush=True); continue
        subs = []
        for k in range(3):      # corrección 1: 3 sub-particiones por máquina; la 0 es la principal
            ss = s if k == 0 else 7000 + 10 * s + k
            ap, ex, y = E.particion_mimii(maq, ss)
            esp, costo = E.entrenar_especialistas(ap, ss)
            P = E.puntuar_todos(esp, ex, costo)
            t1 = time.perf_counter(); sen = E.senales(ap, ss); t_sen = time.perf_counter() - t1
            subs.append(dict(auc={n: E.auc(P[n], y) for n in E.ESPECIALISTAS}, P={n: P[n].tolist() for n in P},
                             y=y.tolist(), senales=sen.tolist(), costo=costo, senales_s=t_sen,
                             auc_promedio_rangos=E.auc(sum(E.rangos(P[n]) for n in P), y)))
        fila['maq'][nombre] = dict(subs[0], subs=subs[1:])
        json.dump(fila['maq'][nombre], open(cache, 'w'), default=float)
        print(etiqueta, s, nombre, {n: round(fila['maq'][nombre]['auc'][n], 1) for n in E.ESPECIALISTAS},
              'prom', round(fila['maq'][nombre]['auc_promedio_rangos'], 1),
              'costo ms', {n: round(costo[n]['clip_ms'], 2) for n in costo}, flush=True)
    # 2. las dos vueltas: coordinador y stacking aprendidos en desarrollo, aplicados en examen
    fila['vueltas'] = {}
    for v, (dev, exa) in VUELTAS.items():
        filas_dev = [f for m in dev for f in [fila['maq'][m]] + fila['maq'][m]['subs']]
        S = [f['senales'] for f in filas_dev]
        A = [[f['auc'][n] for n in E.ESPECIALISTAS] for f in filas_dev]
        mejor_fijo = E.ESPECIALISTAS[int(np.argmax(np.mean(A, 0)))]
        st = E.Stacking(); st.entrenar(A)
        res = dict(mejor_fijo=mejor_fijo, stacking_w=st.w.tolist(), examen={})
        cas = {'CA': E.Coordinador(), 'CA_sin_caracter': E.Coordinador(con_caracter=False), 'CA_sin_abst': E.Coordinador(abstencion=False)}
        for k, ca in cas.items():
            ca.entrenar([np.array(x) * (np.r_[np.zeros(5), np.ones(len(x) - 5)] if k == 'CA_sin_caracter' else 1) for x in S], A)
        for m in exa:
            f = fila['maq'][m]; P = {n: np.array(f['P'][n]) for n in E.ESPECIALISTAS}; y = np.array(f['y'])
            r = dict(oraculo=max(f['auc'].values()), mejor_fijo=f['auc'][mejor_fijo], stacking=E.auc(st.mezclar(P), y),
                     promedio=f['auc_promedio_rangos'], A=f['auc']['A'])
            for k, ca in cas.items():
                sen = np.array(f['senales']) * (np.r_[np.zeros(5), np.ones(len(f['senales']) - 5)] if k == 'CA_sin_caracter' else 1)
                t1 = time.perf_counter(); w, pred, abst = ca.decidir(sen); t_dec = time.perf_counter() - t1
                r[k] = E.auc(ca.mezclar(w, P), y)
                r[k + '_w'] = w.tolist(); r[k + '_pred'] = pred.tolist(); r[k + '_abst'] = bool(abst); r[k + '_ms'] = 1000 * t_dec
            res['examen'][m] = r
            print(etiqueta, s, v, m, {k: round(r[k], 1) for k in ('oraculo', 'mejor_fijo', 'stacking', 'promedio', 'A', 'CA', 'CA_sin_caracter', 'CA_sin_abst')},
                  'w', [round(x, 2) for x in r['CA_w']], 'abst', r['CA_abst'], flush=True)
        fila['vueltas'][v] = res
    # 3. control CWRU: el coordinador de la vuelta V1 aplicado a cada carga
    ca = cas['CA']
    for nombre, maq in CWRU.items():
        cache = 'cache16/s%d_%s.json' % (s, nombre)
        if os.path.exists(cache):
            P, y, sen = json.load(open(cache)); P = {n: np.array(P[n]) for n in P}; y = np.array(y); sen = np.array(sen)
        else:
            esp, costo = E.entrenar_especialistas(maq['aprender'], s)
            P = E.puntuar_todos(esp, maq['examen'], costo); y = maq['y']
            sen = E.senales(maq['aprender'], s)
            json.dump([{n: P[n].tolist() for n in P}, y.tolist(), sen.tolist()], open(cache, 'w'))
        if False:
            esp, costo = E.entrenar_especialistas(maq['aprender'], s)
        w, pred, abst = ca.decidir(sen)
        fila['cwru'][nombre] = dict(auc={n: E.auc(P[n], y) for n in E.ESPECIALISTAS}, CA=E.auc(ca.mezclar(w, P), y), abst=bool(abst), w=w.tolist())
        print(etiqueta, s, nombre, fila['cwru'][nombre]['auc'], 'CA', round(fila['cwru'][nombre]['CA'], 1), 'abst', abst, flush=True)
    salida.append(fila)
    json.dump(salida, open('salida16_%s.json' % etiqueta, 'w'), default=float)
    print('semilla', s, 'lista, %.0f s' % (time.time() - t0), flush=True)
