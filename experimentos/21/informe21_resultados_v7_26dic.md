# ÉTER-21 v0.15 — Informe de resultados

**Informe v7 del 26 de diciembre de 2026, copia pública.** Lo escribió Code. Las cifras de resultados están copiadas de `resultado21.json` sin redondear. Lo que falta dice **PENDIENTE**.

- **Aprobaciones:** el Teatrero aprobó este informe y el acta C v4 el 26 de diciembre de 2026, condicionados a las correcciones de abajo. El custodio (Edwin) autorizó publicar ese mismo día a las 15:59 de Bogotá.
- **Estado de publicación:** autorizada con costo provisional. **El costo final está PENDIENTE** y se publicará una adenda cuando Azure permita conciliarlo (§12).

**Cambios frente al borrador v7** (SHA-256 `c1e6f1d243a052f8962f7fbb93bb39d9e73c90da9ba1d682d6753921f746d457`, que se conserva sin cambios). Ninguno toca los resultados ni las conclusiones:
1. **Costo:** se corrigió qué representa cada cifra (§7.5, §8 y §12). El borrador presentaba los USD 28,60 como una lectura de Azure; son una estimación.
2. **Ruta del equipo del custodio:** se sustituyó en la cita del §7.4, según la declaración editorial.
3. **Estado y huellas:** se actualizaron la portada, el §7.4, el §11 y el §12.

**Declaración editorial:**

> Por protección de la privacidad del custodio, la ruta local del equipo se ha sustituido por `<PC del custodio>`. Esta modificación es una redacción de información identificativa; no altera el contenido factual del registro, las fechas, los archivos, las huellas SHA-256 ni las conclusiones. El registro original se conserva sin modificaciones en la documentación de custodia.

## 1. Resultado: INCONCLUSO

> Resultado inconcluso: el intervalo entre máquinas incluye a la vez ningún efecto (0) y el efecto mínimo exigido (+1), así que estos datos no permiten decidir si predecir en el espacio latente mejora la detección frente a predecir el cuadro mel. R2 y R3 pasan a exploratorias.

No se demostró que predecir en el espacio latente mejore la detección. Tampoco se demostró que no la mejore. No es un éxito ni un fracaso
demostrado: con estos datos la pregunta queda abierta.

- **INCONCLUSO no es un fallo definitivo** del objetivo latente **ni una prueba de que B y C sean equivalentes.**
- **R2 y R3 son exploratorias:** no confirman nada.
- **Los conjuntos C, B y A no cambian el veredicto de D.** Tampoco lo cambia HoveringDrone.

**Validez:** el Teatrero no declara inválido el experimento conforme al §11 por los hechos de custodia examinados. Tampoco declara cumplimiento procedimental íntegro (§7.4).

**Hay dos desviaciones procedimentales documentadas:**
1. El conteo que exige el §10.3 no se hizo antes de evaluar, sino después. Dio 0 de 2 (§7.1).
2. El 26 de diciembre se procesaron los bytes de los archivos `ground_truth_attributes` de C, que el §6.1 de la v0.15 prohíbe siempre. No se mostraron ni se usaron (§7.4).

## 2. Qué se preguntó y cómo se probó
**Pregunta.** Un modelo aprende a escuchar solo con sonidos de MIMII. De cada máquina nueva recibe 30 grabaciones sanas, que forman su «huella».
¿Detecta mejor las fallas en máquinas nunca vistas si predice la representación latente del instante siguiente, en vez del cuadro mel (la imagen
del sonido)? Y si es así, ¿ayuda la memoria resonante?

| Modelo | Memoria | Qué predice | Para qué está |
|---|---|---|---|
| B | resonante fija | el cuadro mel | referencia (el modelo F de ÉTER-19) |
| C | resonante fija | la representación latente | la propuesta que se prueba |
| CN (C-N en la regla) | no resonante | la representación latente | separar «resonancia» de «tener memoria» |
| A | sin memoria | la representación latente | separar el aporte de la memoria |
| C0 (C₀ en la regla) | como C, sin entrenar | la representación latente | control exploratorio |

- **Corridas:** 4 modelos por 5 semillas (411 a 415), 20 entrenamientos, más 5 corridas de C0 sin entrenar.
- **Las 5 semillas son réplicas de entrenamiento,** no conjuntos independientes de máquinas: todas se examinan en las mismas 8 máquinas. Su intervalo mide la **estabilidad** del
  resultado al repetir el entrenamiento. No dice si el resultado vale para otras máquinas; eso lo mide el intervalo entre máquinas.
- **Examen que decide:** 8 máquinas de la evaluación de DCASE 2024, dominio fuente, con 50 grabaciones sanas y 50 anómalas cada una.
- **Medida:** AUC por 100. 50 equivale al azar; 100 es separación perfecta. La unidad de análisis es la máquina, no la grabación ni la semilla.
- **Para pasar,** C − B debía cumplir a la vez: media de al menos +1; IC entre máquinas por encima de 0; IC por semillas por encima de 0; y mejora en al
  menos 6 de 8 máquinas.
- **INCONCLUSO** quiere decir que no pasó y que el IC entre máquinas incluye a la vez el 0 y el +1 (§8.0).
- **Orden:** se congelaron regla y código, se corrió el examen, se publicó el SHA-256 de los puntajes y solo después se leyeron las etiquetas para evaluar.
- **Regla:** `regla-v0-15.md`, SHA-256 `89d0f8cb28fdabe43df4ca3e111cbe3457c0a736c60dd640ce17dc35c35de18c`.

Los intervalos de este informe son **intervalos de confianza del 95 %**, calculados como fija el §7 de la regla.

## 3. Examen principal: D (DCASE 2024)
Máquinas válidas: 8 de 8. Fuera de V: ninguna. Corridas nulas: ninguna. **R1 es confirmatoria. R2 y R3 son exploratorias**, porque la regla solo permite
confirmarlas si R1 pasa.

### R1: ¿el objetivo latente mejora la detección?
Comparación C-B. Clasificación: **INCONCLUSO**. Pasa: no. **CONFIRMATORIA.**

| Intervalo | Media | Desviación estándar | n | IC 95 %, inferior | IC 95 %, superior |
|---|---|---|---|---|---|
| Entre máquinas (decide) | -0.27100000000000024 | 4.417265734753635 | 8 | -3.9639265706520774 | 3.4219265706520767 |
| Por semillas (estabilidad) | -0.27100000000000024 | 2.866268043990303 | 5 | -3.8299418394246825 | 3.2879418394246818 |

- Máquinas a favor: 2 de 8; necesarias: 6.
- Requisitos cumplidos: media no; IC entre máquinas no; IC por semillas no; conteo no.

### R2: ¿la memoria resonante aporta frente a no tener memoria?
Comparación C-A. Clasificación: **INCONCLUSO**. Pasa: no. **EXPLORATORIA: no decide.**

| Intervalo | Media | Desviación estándar | n | IC 95 %, inferior | IC 95 %, superior |
|---|---|---|---|---|---|
| Entre máquinas | 0.2609999999999999 | 4.0870302176519315 | 8 | -3.1558427692898467 | 3.677842769289847 |
| Por semillas (estabilidad) | 0.26099999999999995 | 1.7344682182156 | 5 | -1.8926267425869405 | 2.4146267425869405 |

- Máquinas a favor: 5 de 8; necesarias: 6.
- Requisitos cumplidos: media no; IC entre máquinas no; IC por semillas no; conteo no.

### R3: ¿es la resonancia y no solo la memoria?
Comparación C-CN. Clasificación: **INCONCLUSO**. Pasa: no. **EXPLORATORIA: no decide.**

| Intervalo | Media | Desviación estándar | n | IC 95 %, inferior | IC 95 %, superior |
|---|---|---|---|---|---|
| Entre máquinas | 0.5089999999999993 | 4.113375951002499 | 8 | -2.9298683535666 | 3.947868353566599 |
| Por semillas (estabilidad) | 0.5089999999999995 | 1.478624360681237 | 5 | -1.3269546355249502 | 2.344954635524949 |

- Máquinas a favor: 5 de 8; necesarias: 6.
- Requisitos cumplidos: media no; IC entre máquinas no; IC por semillas no; conteo no.

### Diferencia por máquina (promedio de las 5 semillas)
| Máquina | R1 (C-B) | R2 (C-A) | R3 (C-CN) |
|---|---|---|---|
| 3DPrinter | 0.664 | 4.192 | -2.728 |
| AirCompressor | -0.00799999999999983 | 0.33599999999999997 | 0.4 |
| BrushlessMotor | -4.063999999999998 | -5.096000000000001 | -1.560000000000001 |
| HairDryer | -2.888000000000001 | 5.111999999999997 | 4.816 |
| RoboticArm | 9.728 | 0.7760000000000005 | 2.3359999999999985 |
| Scanner | -0.07999999999999971 | -5.615999999999997 | 1.4880000000000009 |
| ToothBrush | -1.7600000000000022 | -1.328 | -6.640000000000002 |
| ToyCircuit | -3.7600000000000007 | 3.711999999999999 | 5.959999999999999 |

### Diferencia por semilla (promedio de las 8 máquinas)
| Semilla | R1 (C-B) | R2 (C-A) | R3 (C-CN) |
|---|---|---|---|
| 411 | -0.13500000000000068 | -1.0100000000000007 | 1.5649999999999986 |
| 412 | 0.495000000000001 | 0.5300000000000002 | -0.544999999999999 |
| 413 | 3.134999999999999 | 3.039999999999999 | 1.9549999999999983 |
| 414 | -0.040000000000000924 | 0.09499999999999975 | 1.084999999999999 |
| 415 | -4.81 | -1.3499999999999988 | -1.5149999999999997 |

### R4: C no daña ninguna máquina
Pasa: **sí**. Exige que C no quede más de 5 puntos por debajo de B en ninguna máquina. Máquinas por debajo de ese límite: ninguna.

| Máquina | C − B |
|---|---|
| 3DPrinter | 0.6640000000000086 |
| AirCompressor | -0.007999999999995566 |
| BrushlessMotor | -4.064000000000007 |
| HairDryer | -2.8880000000000052 |
| RoboticArm | 9.727999999999994 |
| Scanner | -0.0800000000000125 |
| ToothBrush | -1.7600000000000051 |
| ToyCircuit | -3.7600000000000193 |

### R5: costo de uso
Pasa: **sí**. Exige que el tiempo máximo de C no supere 2 veces el de B. Cociente medido: 1.5476272282478276. Incluye las 9 máquinas porque no usa etiquetas.

**Desviación del texto del protocolo:** R5 se midió con **un proceso por modelo, secuencialmente** (primero C y luego B). El §8 dice «mismo proceso» y a la vez manda medir como ÉTER-19 A.8, que
usa un proceso por modelo. El Teatrero resolvió ese choque el 21 de diciembre, antes del examen: confirmó la opción A, un proceso por modelo (`auditoria21.md`, parte c, punto 2).

**HoveringDrone aparece aquí solo porque R5 es una medición de tiempo sin etiquetas.** Sigue fuera de R1 a R4 y del veredicto.

| Modelo | n | Máximo, ms | Mediana, ms | p90, ms | Memoria pico, MB |
|---|---|---|---|---|---|
| C | 180 | 13.85549800033914 | 10.04888699935691 | 12.902859201858517 | 585.82421875 |
| B | 180 | 8.952735999628203 | 6.088926500524394 | 8.300510101980763 | 582.1796875 |

| Máquina | C, máximo en ms | B, máximo en ms |
|---|---|---|
| 3DPrinter | 13.85549800033914 | 8.952735999628203 |
| AirCompressor | 12.436049997631926 | 7.640960000571795 |
| BrushlessMotor | 10.480460001417669 | 6.806187000620412 |
| HairDryer | 9.254487998987315 | 5.6965420008054934 |
| HoveringDrone | 10.39962499999092 | 6.2443530005111825 |
| RoboticArm | 10.123107000254095 | 6.106202999944799 |
| Scanner | 12.815762998798164 | 7.874583996454021 |
| ToothBrush | 8.092550000583287 | 5.014324000512715 |
| ToyCircuit | 10.572138999123126 | 6.298138996498892 |

### R6: colapso
Corridas colapsadas: C 0, CN 0, A 0, de 5 cada uno. Se declara colapso si la desviación media es menor que 0,01 al final del
entrenamiento. La curva completa por época está en `resultado21.json`.

| Corrida | Desviación media de z al final | Rango efectivo al final | Colapso |
|---|---|---|---|
| C_s411 | 0.2499308191636067 | 8.839975177810363 | no |
| C_s412 | 0.3771297472689597 | 11.478132668793135 | no |
| C_s413 | 0.3172674588011408 | 12.11385580650882 | no |
| C_s414 | 0.28983512367993997 | 10.851269540834734 | no |
| C_s415 | 0.4760207348799816 | 13.89630837066445 | no |
| CN_s411 | 0.2675406474765122 | 8.623569348319494 | no |
| CN_s412 | 0.39808107186001385 | 10.783564286949929 | no |
| CN_s413 | 0.3803316722493567 | 12.536370034554125 | no |
| CN_s414 | 0.32896462934313697 | 11.132212478528 | no |
| CN_s415 | 0.46487543158909606 | 13.22077574363284 | no |
| A_s411 | 0.39278499840881514 | 12.001674612055083 | no |
| A_s412 | 0.32886698764812294 | 10.313849043029492 | no |
| A_s413 | 0.27058162602567937 | 9.741139027202998 | no |
| A_s414 | 0.38736987704096015 | 11.912385184142243 | no |
| A_s415 | 0.3766451321865654 | 12.771473054572436 | no |

R4, R5 y R6 son salvaguardas: no rescatan ni cambian el veredicto de R1.

### AUC por máquina y modelo (promedio de las 5 semillas)
| Máquina | B | C | CN | A | C0 |
|---|---|---|---|---|---|
| 3DPrinter | 53.80799999999999 | 54.472 | 57.2 | 50.279999999999994 | 52.944 |
| AirCompressor | 50.632 | 50.624 | 50.224000000000004 | 50.288 | 44.736000000000004 |
| BrushlessMotor | 54.688 | 50.623999999999995 | 52.184000000000005 | 55.71999999999999 | 50.83200000000001 |
| HairDryer | 50.36000000000001 | 47.472 | 42.656 | 42.36 | 47.664 |
| RoboticArm | 45.952 | 55.67999999999999 | 53.343999999999994 | 54.903999999999996 | 49.15200000000001 |
| Scanner | 59.83200000000001 | 59.751999999999995 | 58.263999999999996 | 65.368 | 45.559999999999995 |
| ToothBrush | 42.416 | 40.65599999999999 | 47.29600000000001 | 41.983999999999995 | 55.65599999999999 |
| ToyCircuit | 61.88000000000001 | 58.11999999999999 | 52.160000000000004 | 54.407999999999994 | 48.104 |

El AUC de cada semilla está en `resultado21.json`. Allí están también, para las comparaciones del §4, las diferencias por máquina y por semilla y las
desviaciones estándar, que aquí no se repiten.

## 4. Lo que no decide
Nada de esta sección cambia el veredicto.

### 4.1 HoveringDrone — DESCRIPTIVO, NO DECIDE
Se excluyó antes del examen por la exposición de custodia del §6. No lleva intervalos ni conteos. Solo entra en R5 (§3), porque es una medición
sin etiquetas.

| Modelo | AUC |
|---|---|
| B | 71.86399999999999 |
| C | 74.52000000000001 |
| CN | 70.104 |
| A | 64.51199999999999 |
| C0 | 37.751999999999995 |

| Diferencia | Valor |
|---|---|
| C-B | 2.656 |
| C-A | 10.008 |
| C-CN | 4.415999999999999 |
| C-C0 | 36.768 |
| CN-B | -1.759999999999998 |
| A-B | -7.3519999999999985 |

### 4.2 C (DCASE 2023): seguimiento sobre un conjunto ya usado en ÉTER-19 — DESCRIPTIVO, NO DECIDE
C es solo un seguimiento descriptivo, **sin valor confirmatorio**. Sus etiquetas ya se habían leído en ÉTER-19.

| Máquina | B | C | CN | A | C0 |
|---|---|---|---|---|---|
| ToyDrone_s00 | 59.408 | 52.64 | 51.879999999999995 | 45.16799999999999 | 56.384 |
| ToyNscale_s00 | 57.312 | 60.464 | 59.495999999999995 | 59.176 | 56.32000000000001 |
| ToyTank_s00 | 45.256 | 41.088 | 46.239999999999995 | 46.4 | 48.624 |
| Vacuum_s00 | 37.0 | 56.455999999999996 | 55.376 | 58.751999999999995 | 51.720000000000006 |
| bandsaw_s00 | 60.05970149253731 | 49.917910447761194 | 46.57462686567165 | 42.20149253731343 | 57.514925373134325 |
| grinder_s00 | 61.19072343371408 | 42.83835237106265 | 44.00138456213222 | 40.809968847352025 | 57.45932848736587 |
| shaker_s00 | 63.018867924528294 | 68.4020023103581 | 65.68348093954563 | 63.80438968040046 | 55.65652676164806 |

| Comparación | Media | IC 95 %, inferior | IC 95 %, superior | n | A favor |
|---|---|---|---|---|---|
| C-B | -1.6341468173711076 | -12.97120928775844 | 9.702915653016225 | 7 | 3 |
| C-A | 2.2134877234451484 | -2.2774531412576526 | 6.70442858814795 | 7 | 5 |
| C-CN | 0.3649675374046374 | -2.2566688276632196 | 2.986603902472494 | 7 | 5 |
| C-C0 | -1.6960736418523286 | -10.340696518361728 | 6.948549234657071 | 7 | 3 |
| CN-B | -1.9991143547757433 | -13.049194652443969 | 9.050965942892482 | 7 | 4 |
| A-B | -3.847634540816255 | -17.523620023980396 | 9.828350942347885 | 7 | 4 |

### 4.3 B (DCASE 2021): réplica — DESCRIPTIVO, NO DECIDE
| Máquina | B | C | CN | A | C0 |
|---|---|---|---|---|---|
| ToyTrain_s00 | 64.58888888888889 | 52.28888888888889 | 52.65555555555555 | 51.08888888888889 | 18.81111111111111 |
| ToyTrain_s01 | 52.78888888888889 | 52.96666666666666 | 51.97777777777778 | 52.677777777777784 | 60.1 |
| ToyTrain_s02 | 48.044444444444444 | 51.233333333333334 | 55.07777777777778 | 50.333333333333336 | 36.63333333333333 |
| gearbox_s00 | 42.63333333333333 | 55.97777777777778 | 56.466666666666676 | 57.31111111111111 | 55.455555555555556 |
| gearbox_s01 | 61.73333333333333 | 65.47777777777777 | 58.84444444444445 | 63.68888888888889 | 55.84444444444445 |
| gearbox_s02 | 70.94444444444444 | 60.866666666666674 | 58.41111111111111 | 53.25555555555555 | 46.25555555555555 |

| Comparación | Media | IC 95 %, inferior | IC 95 %, superior | n | A favor |
|---|---|---|---|---|---|
| C-B | -0.320370370370371 | -10.326192571770024 | 9.685451831029281 | 6 | 4 |
| C-A | 1.7425925925925914 | -1.4756210763224218 | 4.960806261507605 | 6 | 5 |
| C-CN | 0.8962962962962958 | -2.7794827190589113 | 4.572075311651503 | 6 | 3 |
| C-C0 | 10.951851851851854 | -3.6779441193145193 | 25.58164782301823 | 6 | 5 |
| CN-B | -1.216666666666667 | -12.127160939545607 | 9.693827606212274 | 6 | 2 |
| A-B | -2.062962962962962 | -14.42783220177821 | 10.301906275852287 | 6 | 3 |

### 4.4 A (MIMII): réplica — DESCRIPTIVO, NO DECIDE
Son las mismas máquinas con que se entrenó, no máquinas nuevas.

| Máquina | B | C | CN | A | C0 |
|---|---|---|---|---|---|
| fan_id_00 | 70.57777777777778 | 46.72222222222222 | 44.9 | 47.144444444444446 | 47.08888888888889 |
| fan_id_02 | 94.71111111111112 | 87.42222222222222 | 85.71111111111112 | 89.3111111111111 | 88.5 |
| fan_id_04 | 90.11111111111111 | 54.97777777777778 | 59.511111111111106 | 56.966666666666676 | 88.72222222222223 |
| fan_id_06 | 99.01111111111112 | 89.02222222222223 | 91.03333333333333 | 83.76666666666667 | 85.64444444444443 |
| pump_id_00 | 74.2 | 42.22222222222222 | 51.088888888888896 | 38.777777777777786 | 53.71111111111111 |
| pump_id_02 | 41.17777777777778 | 35.94444444444444 | 31.74444444444444 | 37.766666666666666 | 44.83333333333333 |
| pump_id_04 | 99.3 | 56.75555555555555 | 51.7 | 51.05555555555556 | 97.9 |
| pump_id_06 | 78.04444444444445 | 38.522222222222226 | 43.45555555555556 | 30.8 | 86.07777777777778 |
| slider_id_00 | 100.0 | 90.8 | 88.62222222222222 | 92.8 | 79.8111111111111 |
| slider_id_02 | 95.6888888888889 | 79.05555555555556 | 74.95555555555556 | 73.32222222222222 | 88.75555555555556 |
| slider_id_04 | 99.94444444444444 | 93.34444444444445 | 93.71111111111111 | 86.56666666666666 | 83.44444444444444 |
| slider_id_06 | 90.85555555555555 | 79.44444444444444 | 89.6 | 76.15555555555555 | 53.677777777777784 |
| valve_id_00 | 91.31111111111112 | 57.93333333333332 | 47.25555555555555 | 61.28888888888889 | 46.94444444444444 |
| valve_id_02 | 63.71111111111111 | 59.18888888888889 | 61.42222222222222 | 59.15555555555555 | 56.7 |
| valve_id_04 | 98.55555555555556 | 68.84444444444443 | 60.35555555555554 | 62.27777777777777 | 48.58888888888889 |
| valve_id_06 | 80.05555555555556 | 57.52222222222222 | 56.155555555555566 | 58.6 | 55.955555555555556 |

| Comparación | Media | IC 95 %, inferior | IC 95 %, superior | n | A favor |
|---|---|---|---|---|---|
| C-B | -20.595833333333335 | -27.680354086087533 | -13.511312580579137 | 16 | 0 |
| C-A | 1.9979166666666672 | -0.07925874470396277 | 4.075092078037297 | 16 | 9 |
| C-CN | 0.40625000000000033 | -2.645868172850608 | 3.458368172850609 | 16 | 9 |
| C-C0 | -4.289583333333334 | -15.415103990481711 | 6.835937323815043 | 16 | 8 |
| CN-B | -21.002083333333335 | -28.958883264596707 | -13.045283402069963 | 16 | 0 |
| A-B | -22.59375 | -30.39272563619364 | -14.794774363806363 | 16 | 0 |

Aquí C quedó por debajo de B en las 16 máquinas. Se informa porque la regla exige publicar todo, pero no responde la pregunta sobre máquinas nunca vistas.

### 4.5 Exploratorio en D — NO DECIDE
**Otras comparaciones**

| Comparación | Media | IC 95 %, inferior | IC 95 %, superior | n | A favor |
|---|---|---|---|---|---|
| C-C0 | 2.844 | -4.510572500453202 | 10.198572500453201 | 8 | 5 |
| CN-B | -0.7799999999999998 | -5.754346041548503 | 4.194346041548503 | 8 | 3 |
| A-B | -0.5320000000000003 | -5.449307464137621 | 4.385307464137621 | 8 | 3 |

**AUC con mezcla de dominios (fuente y destino)**

| Máquina | B | C | CN | A | C0 |
|---|---|---|---|---|---|
| 3DPrinter | 54.105999999999995 | 57.188 | 56.57000000000001 | 52.962 | 50.43000000000001 |
| AirCompressor | 52.410000000000004 | 50.135999999999996 | 47.652 | 49.766000000000005 | 47.02 |
| BrushlessMotor | 56.188 | 49.38 | 52.193999999999996 | 52.428 | 53.13000000000001 |
| HairDryer | 50.544 | 48.422000000000004 | 46.358000000000004 | 45.988 | 52.34400000000001 |
| RoboticArm | 50.83800000000001 | 51.775999999999996 | 50.012 | 50.172000000000004 | 50.264 |
| Scanner | 59.79799999999999 | 60.424 | 60.396 | 65.386 | 49.779999999999994 |
| ToothBrush | 44.678 | 51.95799999999999 | 56.038 | 53.29 | 53.322 |
| ToyCircuit | 57.791999999999994 | 55.24400000000001 | 50.728 | 53.572 | 51.604 |

**AUC con error L2 sin estandarizar con la huella**

| Máquina | B | C | CN | A | C0 |
|---|---|---|---|---|---|
| 3DPrinter | 50.248 | 53.879999999999995 | 54.160000000000004 | 48.896 | 56.23199999999999 |
| AirCompressor | 50.768 | 50.239999999999995 | 51.176 | 50.296 | 49.712 |
| BrushlessMotor | 55.352 | 49.168 | 51.11999999999999 | 53.967999999999996 | 47.736000000000004 |
| HairDryer | 50.2 | 46.559999999999995 | 41.976 | 41.495999999999995 | 55.784000000000006 |
| RoboticArm | 45.495999999999995 | 55.624 | 52.96 | 54.367999999999995 | 49.16 |
| Scanner | 50.4 | 60.056 | 58.239999999999995 | 66.12 | 53.552 |
| ToothBrush | 44.104 | 40.696 | 44.448 | 42.888 | 50.632 |
| ToyCircuit | 69.128 | 58.84000000000001 | 50.535999999999994 | 53.456 | 57.376 |

**AUC con distancia coseno** (no aplica a B)

| Máquina | C | CN | A | C0 |
|---|---|---|---|---|
| 3DPrinter | 53.85600000000001 | 54.160000000000004 | 48.848 | 55.352 |
| AirCompressor | 50.232 | 51.184000000000005 | 50.288 | 50.304 |
| BrushlessMotor | 49.152 | 51.367999999999995 | 53.992000000000004 | 44.751999999999995 |
| HairDryer | 46.584 | 42.056 | 41.504000000000005 | 54.936 |
| RoboticArm | 55.696000000000005 | 52.903999999999996 | 54.4 | 49.39999999999999 |
| Scanner | 60.064 | 58.224000000000004 | 66.144 | 54.65599999999999 |
| ToothBrush | 40.6 | 44.504 | 42.903999999999996 | 50.128 |
| ToyCircuit | 58.79200000000001 | 50.352 | 53.8 | 56.431999999999995 |

## 5. Promedios de B y C — CÁLCULO POSTERIOR, NO PREREGISTRADO
La regla no pide este promedio y no decide nada. Lo calculamos después de ver el resultado, con las 8 máquinas del examen principal:

| Modelo | AUC promedio | Redondeado |
|---|---|---|
| B | 52.44600 | 52.4 |
| C | 52.17500 | 52.2 |

Los dos quedan cerca de 50, el valor del azar. No se hizo una prueba estadística de esa cercanía.

Estos promedios descriptivos no constituyen una prueba de que los modelos sean incapaces de detectar anomalías ni permiten establecer equivalencia entre ellos.

## 6. Declaración de custodia (texto exacto del §6.3 de la regla)
> Antes de la implementación de los modelos y de la generación de puntuaciones, se produjo una exposición accidental y limitada de metadatos de DCASE 2024. La exposición incluyó dos correspondencias identificadas como anómalas de HoveringDrone y conteos agregados de etiquetas. No se encontró evidencia de que esta información se utilizara para modificar la arquitectura, los hiperparámetros o los criterios de evaluación. Por precaución, HoveringDrone fue excluido del análisis confirmatorio.

**Alcance de la exclusión:** HoveringDrone tampoco entra en R1 a R4. Sí entra en R5 (§3), solo porque es una medición de tiempo que no usa etiquetas, y como seguimiento descriptivo (§4.1).

## 7. Lo que se debe declarar

### 7.1 Conteo de los dos clips del §10.3: hecho después de evaluar
**Declaración del Teatrero, textual:**

> Comprobación posterior de los dos clips del incidente. La regla exigía contar los dos clips del incidente entre los puntajes sellados después de su generación y antes de la evaluación. No se encontró registro de que esta comprobación se realizara en el momento establecido. Posteriormente, con la evaluación ya concluida, se realizó un conteo de solo lectura sobre los puntajes sellados. El resultado fue 0 de 2. Esta comprobación posterior aporta evidencia de que ninguno de los dos clips formó parte de los puntajes examinados, pero no sustituye ni satisface retroactivamente el requisito temporal del §10.3. La omisión se conserva como desviación procedimental documentada.

**Detalle:**
- Se hizo en lab18 el 26 de diciembre de 2026, hacia las 19:49 UTC, con autorización del custodio y del Teatrero. Se cruzaron los códigos de
  `puntajes21.json` con `tabla21.json`. El programa solo mostró «0 de 2».
- No se entrenó, puntuó ni evaluó nada.
- Code no advirtió la falta de este conteo antes de evaluar.
- **En resumen:** el resultado fue 0 de 2, el conteo es posterior a la evaluación y **no cumple retroactivamente el §10.3.**

**Los 11 archivos verificados.** Cada uno tenía el mismo SHA-256 antes y después del conteo:

| Archivo | SHA-256 |
|---|---|
| `puntajes21.json` | `9236a695253fe66f386e8f3d56b53cac8a669be624af13fed04ee9a8c674a691` |
| `tabla21.json` | `34261d5ad727b48507013c9f06cf982e9b9f54fe11324d19fa079c9f1c697051` |
| `resultado21.json` | `b9d4e1529d939af7c5c9dfaf8f2e852db8f46e58c5f4ba7418ed6ff4cccfbef5` |
| `evaluar21_d.json` | `09992de463d9fdfce79e2b564ccc17e92139ad47a8754b40d92b20bd8dc7ac7d` |
| `evaluar21_c.json` | `533797b066868825675c63526c98592941814c6b9fd16e0c2f476da5a9cb664c` |
| `evaluar21_b.json` | `816c12a4a88ff80a3252f3ea738f9202daa8bdfe0bb79d5048c49ac0fc30ce36` |
| `evaluar21_a.json` | `93443a7afea570f987860bceabac88a4c5f0f3c9cd11603ea5b2dda8f976d3e2` |
| `congelado21.json` | `b2eaa588996f32df7435df169688d5b93e6ab0b16735b8ad4806aaeb575817e9` |
| `auditoria21-b.md` | `0e2e57d092df8b3ff3d1e0bcc892ebf96c202983c147d3b2f580252a42caf489` |
| `manifiesto19_B.json` | `8110811d60a1c4e0022ea6377fa92b10faa8fa86095dcbe456bde72db2b24a53` |
| `bitacora21.txt` | `a85d1d91a58a72b01914858fd867338bc7b8075630a497d283edd4282623d50d` |

Diez coincidían además con una huella de referencia anterior. `bitacora21.txt` no la tenía: de ella solo consta que no cambió durante la comprobación.

### 7.2 El incidente del §10.3
El 21 de diciembre de 2026, a las 22:08:20 UTC, al mirar la estructura del manifiesto de B se mostraron en pantalla los nombres de dos clips. Eran de
aprendizaje, sanos y de la huella de una unidad de B. No salió ningún nombre de clip de examen. El Teatrero lo clasificó como «INCIDENTE DOCUMENTADO, SIN
CONTAMINACIÓN CONFIRMATORIA DEMOSTRADA» y dejó su punto 3 en cumplimiento condicionado a un conteo antes de evaluar, que se hizo después (§7.1). Los nombres no se repiten aquí.

### 7.3 Desviaciones y aclaraciones registradas en las actas
| Qué | Cuándo y dónde consta |
|---|---|
| Error de programación con valores NaN, corregido con autorización; la validación con MIMII debía repetirse completa | antes de congelar; `auditoria21.md` |
| R5 se midió con un proceso por modelo, uno tras otro, y no con un solo proceso como dice el texto del §8 | interpretación confirmada por el Teatrero; `auditoria21.md` |
| Los archivos de B quedaron intactos en lab18, con su campo de etiqueta, bajo la condición de no leerlo antes de tiempo | opción A1 aceptada por el Teatrero; `auditoria21.md` |
| Los espectros se calcularon en una fase aislada propia; R5 cronometró los primeros 23 clips en orden de código neutro | declaraciones 1 y 2; `auditoria21-b.md` |
| Un ensayo de aislamiento dio rojo por dos copias compiladas de Python (`.pyc`); se movieron a un respaldo y el ensayo repetido dio verde | 23 dic; `auditoria21-c.md` §6.2 y §6.3 |
| Una repetición en vivo de la prueba de la jaula, del 22 dic, no terminó; se usó la salida oficial de ese día | `auditoria21-c.md` §2 |
| `evaluar21.py` puede terminar en error de Python, y no en ALTO, en casos concretos | anotado sin corregir; `auditoria21-c.md` §2 y `auditoria21-d.md` §5 |
| El aislamiento no protege contra alguien con acceso autorizado a la misma cuenta durante el proceso | `auditoria21-c.md` §9.1 |
| `auditoria21-b.md` se publicó con los dos nombres del incidente, por decisión del Teatrero y del custodio | `auditoria21-c.md` §9.3 |
| Los controles B1 (92 de 96) y B2 (1 de 14) fallaron en la primera corrida; se corrigió una línea de un guion de prueba y B1 a B9 se repitieron completos | 25 dic, antes de congelar; `auditoria21-d.md` §4 |
| El apagado automático pasó a la 1:00 a. m. solo por esa noche | excepción del 25 dic; `auditoria21-d.md` §7 |
| El SHA-256 de los puntajes se publicó primero con un nombre de archivo distinto del que lee el evaluador; se publicó de nuevo con el nombre correcto | 26 dic, antes de evaluar; `auditoria21-e.md` §1 |
| No quedó registro de cada archivo que abrió el programa principal fuera de las jaulas | `auditoria21-e.md` §2 |
| El evaluador no impide por sí mismo que se le indique otra carpeta de etiquetas; por eso se revisa la orden de lanzamiento | `auditoria21-e.md` §2 |

### 7.4 Hechos que no estaban en las actas publicadas antes de este informe
- **Devolución parcial de C:** la regla (§10, paso 9 b) dice devolver «el evaluador» de DCASE 2023. Se devolvió **únicamente `ground_truth_data`**, que fue lo único autorizado.
  `ground_truth_attributes` nunca se autorizó. Detalle: `acta21_devolucion-parcial-C-v4_26dic.md`.
- **Comentario viejo:** el encabezado de `eter21.py` todavía cita `regla-v0-3.md`, la versión con que se escribió. Es un comentario: no afecta lo que calcula.
- **`publicar` no comprueba si ya existe `resultado21.json`.** Si se corre otra vez, lo reemplaza. Que se ejecutara una sola vez dependió de un control externo: Code
  comprobó a mano que el archivo no existía y creó el candado `publicar21.lock`, por orden del custodio y del Teatrero. El programa no conoce ese candado.

#### Desviación del §6.1: huellas de los 62 archivos en custodia de C
**El §6.1 de la regla v0.15 prohíbe siempre «cualquier archivo de una carpeta `ground_truth_attributes` (del repositorio evaluador o de cualquier otro)».** El 26 de diciembre, al calcular las huellas de
los 62 archivos, Code procesó también los bytes de esos archivos. **Es una desviación del §6.1.**
- Su contenido no se mostró, no se interpretó y no se usó.
- Nadie autorizó procesar los atributos. La única autorización, de las 19:12:08 UTC y posterior al cálculo, fue para recuperar `ground_truth_data`: «nunca ground_truth_attributes».
- La orden vigente en ese momento decía: «No abras etiquetas ni puntajes» y «Si para comparar hay que leer etiquetas, detente y pregunta». Code calculó las huellas sin detenerse a preguntar.

**Cronología**

| Fecha y hora UTC | Hecho |
|---|---|
| 18 dic, 18:13 (hora del título) | consta la comparación por SHA-256 de los 62 archivos entre lab18 y el PC, antes de generar los puntajes |
| 26 dic, 18:00:40 | se publica el SHA-256 de los puntajes (commit `5c5d678`) |
| 26 dic, 18:42 | Code comprueba que la carpeta de custodia existe y lee su commit. No calcula huellas |
| 26 dic, 18:55:28 a 18:55:44 | Code calcula otra vez las huellas de los 62 archivos en el PC |
| 26 dic, 19:13:46 a 19:13:51 | se devuelven a lab18 los 7 archivos de `ground_truth_data` y se comprueban sus huellas |

Los borradores v1 a v3 decían «hacia las 18:42 UTC» para el cálculo de las huellas. Era un error de Code.

**Antecedente del 18 de diciembre.** `custodia21.md` dice, textualmente salvo la ruta del equipo, sustituida según la declaración editorial de la portada:

> **2026-12-18 18:13 UTC — evaluador de DCASE 2023 fuera de lab18**
>
> - Qué: `~/lab19/repos/dcase2023_task2_evaluator/` completo (62 archivos, 904 KB, commit git 3aa8a9fe09a9a55d9dccb74fd4f17ba9791fb5ea), con `ground_truth_data`, `ground_truth_attributes` y `ground_truth_domain` de C (DCASE 2023).
> - A dónde: PC de Edwin, `<PC del custodio>\eter-custodia\dcase2023_task2_evaluator\`. Los sha256 de los 62 archivos coinciden entre lab18 y el PC (lista abajo). Después se borró de lab18.
> - Por qué: regla ÉTER-21 v0.3 §10 paso 7: antes del sellado no puede existir en el disco `ground_truth_data` de D ni de C.
> - Vuelve a lab18 SOLO en el paso 9 del §10, después de publicar el sha256 de los puntajes (puntajes21.json).

| Dato | Qué consta en ese texto |
|---|---|
| Hora | 18:13 UTC en el título. La hora exacta del cálculo de las huellas: **no consta** |
| Archivos comparados | los 62, de una copia que incluía `ground_truth_data` y `ground_truth_attributes` |
| Cómo se compararon | por SHA-256, entre lab18 y el PC. Programa u orden usada: **no consta** |
| Quién lo hizo | **no consta** |
| Si se mostró o se interpretó el contenido | **no consta** |

«No consta» se refiere solo a ese apartado. `custodia21.md` tiene otro posterior, de las 18:26 UTC, que Code no leyó. Code leyó este texto el 26 de diciembre a las 18:55 UTC, y otra vez hacia las
20:14 UTC, al preparar el v4. Después llegó la orden de no abrir la custodia, y desde entonces no se ha abierto: la cita está copiada del registro de la sesión.

**Rectificación del Teatrero sobre su punto 3.** Texto del 26 de diciembre, copiado por Edwin:

> DICTAMEN RECTIFICADO  
> No mantengo íntegramente mi aprobación anterior.  
> Mi punto 3 fue demasiado amplio: di por buena la comprobación de los 62 archivos sin separar los archivos permitidos de los prohibidos.  
> Rectifico:
>
> - La integridad de los archivos permitidos puede comprobarse documentalmente.
> - La huella de ground_truth_attributes no puede calificarse como una comprobación conforme al §6.1.
> - No debe utilizarse mi aprobación anterior como autorización retroactiva.
> - No hay fundamento para afirmar que se utilizaron las etiquetas en la evaluación.

**Son dos cosas distintas:**
- **Ausencia de uso:** no hay fundamento para afirmar que las etiquetas se usaron en la evaluación antes de tiempo, ni que los atributos se usaran.
- **Cumplimiento de la prohibición de acceso:** no se cumplió del todo, porque se procesaron los bytes de `ground_truth_attributes`. Que no se usaran no corrige esa desviación.

**Dictamen del Teatrero sobre la validez, 26 de diciembre de 2026.** El texto completo está en `dictamen-teatrero_validez_26dic.md` (SHA-256 `3d3c692f2734432f2ceb86e56c3ec627877c7550e7fba3898ab29cd146fdd1bb`). Su conclusión, textual:

> **DICTAMEN DEL TEATRERO — ÉTER-21 v0.15**
>
> No declaro inválido el experimento conforme al §11 por los hechos de custodia examinados.
>
> Distingo la lectura material de bytes necesaria para copiar o calcular huellas de la apertura metodológica, extracción o utilización de etiquetas que protege la frontera del §10.1.
>
> Reconozco, sin embargo, que el cálculo de SHA-256 de los archivos `ground_truth_attributes` el 26 de diciembre incumplió la prohibición expresa del §6.1. Esa desviación no queda subsanada por la ausencia de interpretación o utilización de su contenido.
>
> No existe evidencia suficiente para afirmar que se utilizaron etiquetas anticipadamente o que se contaminó el examen confirmatorio D.
>
> El resultado permanece INCONCLUSO. La desviación debe publicarse y conservarse íntegramente en el historial.

- **No se declara inválido por el §11.** Tampoco se declara cumplimiento procedimental íntegro.
- **La desviación del §6.1 del 26 de diciembre se mantiene** y debe publicarse.
- **Sobre el 18 de diciembre,** ese dictamen decía: «No se puede declarar infracción retroactiva sin acreditar la prohibición vigente entonces». La determinación posterior del Teatrero, al final de este §7.4, lo
  resuelve: no es una desviación.

**Precisión normativa**
- **La frontera entre los atributos de entrenamiento permitidos y `ground_truth_attributes` prohibido se incorporó en la v0.5.** Así consta en el historial de cambios de la v0.15:

> v0.5: frontera entre los atributos de entrenamiento permitidos y `ground_truth_attributes` prohibido — «Dónde quedó»: §6.1, §10 paso 7

- **La v0.3 ya decía «nunca» para `ground_truth_attributes` de D.** Está en su §6.1, titulado «D: DCASE 2024 Tarea 2, examen principal» (`regla-v0-3.md`, SHA-256
  `1bd807521f53030ecce1e5c0c98f1650d683648c9058898167870c8b2c95b1a2`). Texto de la fila, con su encabezado:

> **Custodia de los metadatos de D (tres archivos, tres usos, como ÉTER-19 §6):**
>
> | Archivo | Cuándo se descarga y se lee | Para qué |
> |---|---|---|
> | `ground_truth_attributes` | nunca | no se usa |

- **Los archivos del 18 de diciembre eran de C,** no de D.

**Conservación:** `custodia21.md`, sus huellas y los antecedentes originales se conservan como están, sin reconstruir ni borrar el historial.

### INFORME v7 — Sustitución del tratamiento de los episodios de custodia del 18 y 26 de diciembre

**Determinación del episodio del 18 de diciembre**

La revisión del historial normativo establece que ÉTER-21 v0.3 fue congelada y publicada el 18 de diciembre de 2026. La versión v0.5, aunque figura como aprobada con una corrección pendiente, nunca fue congelada. La versión v0.7 no se congeló hasta el 21 de diciembre.

Por tanto, la v0.5 no sustituyó a la v0.3 como regla congelada vigente el 18 de diciembre. La referencia de la v0.3 a ÉTER-19 §6 se circunscribe al alcance que la propia v0.3 establece para D y no extiende automáticamente a C de ÉTER-21 la prohibición específica del experimento ÉTER-19. La restricción de ÉTER-19 A.10.9 tampoco se incorpora automáticamente como regla operativa general de ÉTER-21.

En consecuencia, el cálculo de huellas SHA-256 de los archivos del evaluador DCASE 2023 que incluían `ground_truth_attributes`, registrado el 18 de diciembre, **no se clasifica como desviación de ÉTER-21**. La hora exacta del cálculo no consta, pero no es determinante para esta conclusión, puesto que la v0.5 nunca fue congelada.

**Desviación confirmada del 26 de diciembre**

Se mantiene como desviación procedimental confirmada el procesamiento de bytes de archivos `ground_truth_attributes` de C durante el cálculo de SHA-256 de los 62 archivos del evaluador el 26 de diciembre de 2026. La operación contravino la prohibición expresa de ÉTER-21 v0.15 §6.1. La ausencia de visualización, interpretación o utilización del contenido limita el alcance material de lo ocurrido, pero no elimina el incumplimiento de la prohibición de procesar esos archivos.

**Efecto sobre el resultado científico y la validez**

La determinación relativa al 18 de diciembre no añade una desviación al registro. La desviación del 26 de diciembre permanece documentada por separado. Ninguna de estas determinaciones aporta evidencia suficiente de uso anticipado de etiquetas o contaminación de los puntajes confirmatorios de D.

Se mantienen sin modificación las cifras, los análisis y el veredicto científico de ÉTER-21: **INCONCLUSO**. No se declara inválido el experimento conforme a §11. Esta conclusión no equivale a afirmar que no hubo desviaciones procedimentales: la desviación del 26 de diciembre permanece expresamente reconocida.

**Estado de publicación**

Este informe no autoriza por sí mismo la publicación. La autorización de publicación continúa sujeta a las aprobaciones correspondientes y a los requisitos de cierre ya establecidos.

Cierre del dictamen, textual (`dictamen-teatrero_huellas-18dic-C_26dic.md`):

> **Dictamen sobre este punto:** resuelto. Apruebo estas determinaciones y su incorporación en el acta C v4 y el informe v7. No apruebo por ello los documentos completos en aspectos distintos de este cambio, ni autorizo la publicación. El resultado científico sigue siendo **INCONCLUSO**.

### 7.5 Cambios de presupuesto
- **Tope:** la v0.15 lo subió de USD 25 a USD 35. Fue su único cambio de fondo y se escribió antes de correr el examen. No cambió modelos, datos, semillas, umbrales ni
  criterios.
- **Corte preventivo:** era G > USD 28. **Se superó:** la cifra informada entonces fue de USD 28,60, que es una estimación provisional de ÉTER-21 y no una lectura de Azure (§12). El custodio lo subió a USD 33 y el Teatrero lo aceptó, según lo
  transmitió Edwin. **El cambio se hizo después del examen y antes de descargar etiquetas y de evaluar:** consta el 26 de diciembre a las 19:12:34 UTC. El tope de 35 no cambió.
- **Los límites de USD 33 y 35 fueron controles de procedimiento.** Dependieron de que el custodio leyera Azure y de que las personas y Code se detuvieran. Ningún programa conoce los
  cortes de 28 y 33, y ninguno lee ni limita el gasto real de Azure.
- **La comprobación de los programas es parcial y por estimación.** Usa el gasto previo escrito a mano más horas por precio, no el gasto real:

| Quién | Qué comprueba | Qué no comprueba |
|---|---|---|
| `congelar21.py` | una vez, al congelar: gasto previo más costo previsto contra USD 35 | el gasto real de Azure; si el gasto previo escrito a mano es correcto; los cortes de 28 y 33 |
| `examen21.py` | al empezar: gasto previo más costo previsto contra USD 35. Antes de cada corrida: gasto previo más tiempo transcurrido por precio | el gasto real; una corrida ya en marcha; los cortes de 28 y 33. No apaga la máquina |
| `evaluar21.py` | nada sobre gasto | el gasto real, el tope y los cortes |
| Custodio (Edwin) | lee el gasto en Azure, lo informa y decide si se sigue | no es continuo: depende de cuándo mira, y el panel de Azure tiene retraso |
| Teatrero | revisa y acepta los cambios de corte con la cifra que le informan | no consta que leyera Azure directamente |

### 7.6 Qué controló cada cosa, y qué quedó sin garantía
- **Automático:** lo comprueba el programa congelado.
- **Externo:** lo hace otra herramienta, pero alguien tuvo que ponerla.
- **Supervisión humana:** dependió de que las personas o Code lo hicieran.
- **Sin garantía:** nada lo impide técnicamente.

| Control | Tipo | Detalle |
|---|---|---|
| No repetir el examen si ya existe `puntajes21.json` | automático | `examen21.py` |
| Comparar el código del examen con el congelado | automático | `examen21.py`, al empezar |
| Aislar las fases del examen | automático | con los límites declarados en las actas |
| Exigir el SHA-256 publicado de los puntajes antes de evaluar | automático | `evaluar21.py` |
| Orden d, c, b, a, y no repetir una etapa que ya tiene salida | automático | `evaluar21.py`, mientras nadie borre las salidas |
| Que las cuatro salidas no cambiaran antes de unirlas | automático | `evaluar21.py publicar`, contra la bitácora |
| Tope de USD 35 al congelar y en el examen | automático, parcial | por estimación, no por gasto real (§7.5) |
| Límite de 10 horas del examen | externo | `timeout` en la orden de lanzamiento |
| Carpeta de etiquetas correcta | externo | guion de lanzamiento preparado y ejecutado por Code |
| Ejecutar `publicar` una sola vez | externo | candado `publicar21.lock`, creado por la orden de Code |
| Apagado automático de lab18 | externo | Azure, a las 11:30 p. m. de Bogotá; activado, verificado en el portal |
| Conteo de los dos clips del §10.3 | supervisión humana | **falló: no se hizo a tiempo** (§7.1) |
| No procesar los archivos `ground_truth_attributes` | supervisión humana | **falló:** Code calculó sus huellas el 26 de diciembre (§7.4) |
| Cortes de USD 28 y 33, y gasto real frente al tope de 35 | supervisión humana | lectura de Azure por el custodio |
| No reanudar un examen interrumpido | supervisión humana | el programa saltaría las corridas ya hechas y seguiría |
| No mostrar etiquetas, resultados ni nombres antes de tiempo | supervisión humana | instrucciones a Code |
| Detener lab18 al terminar cada sesión del 26 de diciembre | supervisión humana | desde el portal de Azure |
| Que `publicar` no reemplace `resultado21.json` si se corre sin el candado | **sin garantía** | el programa no lo comprueba |
| Que el evaluador rechace otra carpeta de etiquetas | **sin garantía** | no lo impide por sí mismo |
| Registro de cada archivo que abrió el programa principal fuera de las jaulas | **sin garantía** | no existe ese registro |
| Protección contra quien controle la máquina o la cuenta | **sin garantía** | límite declarado en el §10.2, punto 11 |

Los controles automáticos reducen errores accidentales. No sustituyen la supervisión humana.

## 8. Tiempo, memoria y costo (§9 de la regla)
| Dato | Valor |
|---|---|
| Máquina | Azure Standard_D8s_v6, East US 2, solo CPU, un hilo por proceso; USD 0,403 por hora |
| Examen completo | 25 dic, 18:38:06 UTC, a 26 dic, 00:46:25 UTC: 6 h 8 min 19 s. Las 25 corridas terminaron, código 0, sin repeticiones |
| Evaluación | 26 dic, 19:13:35 a 19:14:06 UTC; etapas d, c, b y a, una vez cada una, código 0 |
| Unión de resultados | 26 dic, 19:28:11 a 19:28:12 UTC, una vez, código 0 |
| Tiempo de entrenamiento y memoria pico, por corrida | en la tabla de abajo |
| Memoria pico al medir la inferencia | C 585.82421875 MB; B 582.1796875 MB |
| Tiempo de inferencia por clip | en R5, §3; solo se midieron C y B, como pide la regla |
| Costo | **estimación provisional de ÉTER-21: USD 28,60.** No es un costo certificado por Azure ni la cifra final (§12) |
| **Costo real final** | **PENDIENTE**; se publicará una adenda |

### 8.1 Tiempo y memoria por corrida
| Corrida | Entrenamiento, s | Huella y examen, s | Corrida completa, s | Memoria pico, MB |
|---|---|---|---|---|
| C_s411 | 11276.491221818 | 160.33651254600045 | 11484.236611127853 | 1268.0078125 |
| C_s412 | 11195.792698537 | 161.76865207200171 | 11404.64253783226 | 1286.796875 |
| C_s413 | 11402.692169661 | 159.39653952499793 | 11609.258645057678 | 1296.50390625 |
| C_s414 | 11456.799190122001 | 160.60392340399994 | 11665.093247890472 | 1294.84375 |
| C_s415 | 11482.609160154 | 157.61868834199777 | 11686.251612186432 | 1266.1640625 |
| CN_s411 | 11298.269159128 | 164.7565241839984 | 11510.54842209816 | 1273.6171875 |
| CN_s412 | 11372.533560601998 | 164.1731318050006 | 11584.188146591187 | 1273.40234375 |
| CN_s413 | 11844.224753205 | 166.36067096899933 | 12058.032304286957 | 1268.35546875 |
| CN_s414 | 10522.125935746997 | 108.84976119400017 | 10641.89672589302 | 1286.16796875 |
| CN_s415 | 10075.535765646997 | 108.71806946400102 | 10195.183223962784 | 1269.328125 |
| B_s411 | 8191.7258479269985 | 28.728293288000714 | 8231.83992266655 | 1304.85546875 |
| B_s412 | 7566.396210072999 | 28.076477793001686 | 7606.629567146301 | 1306.1640625 |
| B_s413 | 8056.6586378309985 | 28.316935853003088 | 8095.922532081604 | 1307.4296875 |
| B_s414 | 7591.395108654 | 44.45428037599777 | 7648.813261508942 | 1320.31640625 |
| B_s415 | 8182.111423151997 | 27.380291247001878 | 8220.176679849625 | 1302.37890625 |
| A_s411 | 246.93692817400006 | 152.13300694999998 | 412.44360065460205 | 782.30078125 |
| A_s412 | 247.388580715 | 139.72351503900063 | 400.6078782081604 | 779.8125 |
| A_s413 | 247.6434597280022 | 161.76955947900206 | 422.9475064277649 | 779.76171875 |
| A_s414 | 248.88972665900292 | 156.97208357099953 | 419.4017081260681 | 780.5234375 |
| A_s415 | 245.30742171600286 | 155.66823427000054 | 414.4305498600006 | 779.90625 |
| C0_s411 | 0.2453471469998476 | 164.836309893999 | 178.2160017490387 | 783.13671875 |
| C0_s412 | 0.2505023949997849 | 166.38906898599816 | 180.0739140510559 | 783.515625 |
| C0_s413 | 0.24604318199999398 | 164.70575235199794 | 178.5261685848236 | 783.3671875 |
| C0_s414 | 0.25734475100034615 | 164.6775426059976 | 178.06837677955627 | 784.421875 |
| C0_s415 | 0.25200265000239597 | 165.16271098100333 | 178.670156955719 | 784.94140625 |

- Corrieron hasta 8 corridas a la vez, con un hilo cada una. Los tiempos se midieron en esas condiciones.
- La memoria pico es la mayor entre entrenar y puntuar. No se guardó por separado en `puntajes21.json`.
- C0 no se entrena: su tiempo de entrenamiento, cercano a 0,25 s, es solo el de construir el modelo.

### 8.2 Operaciones contabilizadas por clip (§4.1)
**Estimación estática parcial de operaciones contabilizadas por clip, derivada del código congelado. No constituye una medición de ejecución ni una estimación completa del costo computacional.**

**No permite comparar el costo completo entre arquitecturas.** Se calculó en el PC después de la evaluación y no cambia ningún resultado.

- **MAC:** multiplicación acumulada en un producto de matrices. **FLOP:** operación suelta. Son cuentas separadas: no se suman ni se convierten.
- B hace una pasada por clip. C, CN, A y C0 hacen dos: θ y ξ.

**MAC por clip de 10 s (160.000 muestras)**

| Modelo | Pasada θ | Pasada ξ | Total por clip |
|---|---|---|---|
| B | 79.462.400 | no tiene | 79.462.400 |
| C | 79.462.400 | 78.221.312 | 157.683.712 |
| CN | 79.462.400 | 78.221.312 | 157.683.712 |
| A | 88.737.792 | 87.496.704 | 176.234.496 |
| C0 | 79.462.400 | 78.221.312 | 157.683.712 |

**FLOP por clip de 10 s, subtotal contado**

| Modelo | Pasada θ | Pasada ξ | Normalizar, error y puntaje | Total por clip |
|---|---|---|---|---|
| B | 1.726.912 | no tiene | 136.768 | 1.863.680 |
| C | 1.736.608 | 1.824.478 | 136.768 | 3.697.854 |
| CN | 1.736.608 | 1.824.478 | 136.768 | 3.697.854 |
| A | 1.624.080 | 1.711.950 | 136.768 | 3.472.798 |
| C0 | 1.736.608 | 1.824.478 | 136.768 | 3.697.854 |

**Rango según el largo del clip (MAC).** En D, los clips van de 96.000 a 160.000 muestras; en C, de 96.000 a 288.000.

| Modelo | 96.000 muestras | 160.000 muestras | 288.000 muestras |
|---|---|---|---|
| B | 46.694.400 | 79.462.400 | 144.998.400 |
| C | 92.659.712 | 157.683.712 | 287.731.712 |
| CN | 92.659.712 | 157.683.712 | 287.731.712 |
| A | 103.530.496 | 176.234.496 | 321.642.496 |
| C0 | 92.659.712 | 157.683.712 | 287.731.712 |
| Espectro mel, aparte | 6.106.752 | 10.210.752 | 18.418.752 |

- **Incluye:** entrada y proyección de la memoria, encoder (atención y capa interna), cabeza mel o predictor, sesgos, sumas residuales, puerta, LN₀, normalización de la entrada, error
  y puntaje. El espectro mel va aparte.
- **NO CONTABILIZADO:** transformadas de Fourier, productos complejos y kernel de la memoria; LayerNorm; softmax y escala de la atención; GELU; módulo y logaritmo del espectro mel. Dependen
  de rutinas internas de las librerías y no se estimaron. Por eso estas cifras **no son el costo completo**, y CN y C0 salen iguales a C.
- **A frente a C:** A no usa memoria ni sus transformadas. Sus MAC no se pueden comparar con los de C como costo completo.
- **Por máquina:** NO CONTABILIZADO. El largo exacto de cada una no está en el PC.

Fórmulas, supuestos, fuentes y comprobación: `operaciones21_estimacion_26dic.md` (huella en el §11).

### 8.3 Parámetros por categoría (§4.1)
| Modelo | Optimizados por gradiente | Actualizados por EMA | Fijos | Total |
|---|---|---|---|---|
| B | 40432 | 0 | 64 | 40496 |
| C | 40464 | 36272 | 64 | 76800 |
| CN | 40464 | 36272 | 64 | 76800 |
| A | 40498 | 36306 | 0 | 76804 |
| C0 | 40464 | 36272 | 64 | 76800 |

Son iguales en las 5 semillas de cada modelo. Frente a B, los optimizados por gradiente de C y CN quedan en +0,08 % y los de A en +0,16 %, dentro del ±10 %
exigido (`verificar21`, punto 7). C, CN, A y C0 tienen además el encoder objetivo, que se cuenta en EMA.

## 9. Lo que NO se puede afirmar
1. Que la memoria resonante mejore la predicción.
2. Que C supere a B.
3. Que C funcione mejor en máquinas no vistas.
4. Que R2 o R3 confirmen algo. Son exploratorias.
5. Que B y C sean equivalentes. No encontrar una diferencia no demuestra igualdad.
6. Que esta arquitectura no funcione en general.
7. Que la memoria no sirva.
8. Que el detector sea válido solo porque el protocolo terminó bien.

La regla (§8.1) prohíbe además llamar a ÉTER «una JEPA» o a C «ÉTER mejorado» si R1 no pasa.

## 10. Siguiente condición — PROPUESTA, no un hecho ni una decisión tomada
Antes de otro experimento de arquitectura, proponemos validar que el detector realmente detecta:
- con una regla nueva, congelada antes de ver resultados;
- con un criterio mínimo de detección fijado de antemano;
- sin comparar arquitecturas hasta que lo cumpla.

El motivo es que los AUC del examen principal quedaron cerca del azar (§5). Si el detector casi no detecta, comparar dos versiones suyas dice poco. El
criterio, los datos y el costo están por definir y necesitan aprobación del custodio y del Teatrero.

## 11. Huellas SHA-256
| Archivo | SHA-256 | Dónde está |
|---|---|---|
| `regla-v0-15.md` | `89d0f8cb28fdabe43df4ca3e111cbe3457c0a736c60dd640ce17dc35c35de18c` | ya publicada en el repositorio |
| `congelado21.json` | `b2eaa588996f32df7435df169688d5b93e6ab0b16735b8ad4806aaeb575817e9` | no incluido en esta publicación |
| `evaluar21.py` | `7e1f6e2cb9c27f451311b2afc122324e83ec6766b2a4f552838364c350b89ef4` | en esta publicación |
| `puntajes21.json` | `9236a695253fe66f386e8f3d56b53cac8a669be624af13fed04ee9a8c674a691` | no incluido en esta publicación; huella publicada antes de evaluar |
| `ordenes21-sha256.json` | `8e4ad276623489a8f9c1dbc0f2725533ff21649d4348f3cfacff59b678ec7e5b` | no incluido en esta publicación; huella publicada antes de evaluar |
| `evaluar21_d.json` | `09992de463d9fdfce79e2b564ccc17e92139ad47a8754b40d92b20bd8dc7ac7d` | en esta publicación |
| `evaluar21_c.json` | `533797b066868825675c63526c98592941814c6b9fd16e0c2f476da5a9cb664c` | en esta publicación |
| `evaluar21_b.json` | `816c12a4a88ff80a3252f3ea738f9202daa8bdfe0bb79d5048c49ac0fc30ce36` | en esta publicación |
| `evaluar21_a.json` | `93443a7afea570f987860bceabac88a4c5f0f3c9cd11603ea5b2dda8f976d3e2` | en esta publicación |
| `resultado21.json` | `b9d4e1529d939af7c5c9dfaf8f2e852db8f46e58c5f4ba7418ed6ff4cccfbef5` | en esta publicación |

Las cuatro salidas `evaluar21_*.json` se extrajeron de `resultado21.json`, que las une, y tienen la misma huella que los originales.

**Actas y constancias**

| Documento | SHA-256 |
|---|---|
| `auditoria21.md` | `9a8af4950f7344765480f2d27aa13e3fff226fc3f7a9d79befb1b87195a50c96` |
| `auditoria21-b.md` | `0e2e57d092df8b3ff3d1e0bcc892ebf96c202983c147d3b2f580252a42caf489` |
| `auditoria21-c.md` | `bcfaa630bebf6c48c3f78254954dfc8b04e02612cca86c02fcd50d2a447da47e` |
| `auditoria21-d.md` | `859a5a2da88673c8dad885b264978cc7a3f380e5d51ba1ad32060805090b2a72` |
| `auditoria21-e.md` | `a560edd4851dec2380d4dd9045d3278066e0a12de01e711e0f431d370f4e76d3` |
| `confirmacion-teatrero-v0-15.md` | `d5e29afd1af3dbd8523048fca5a5418687e9a48873c99a593e7641fe9756ce9c` |
| `constancia21_corte-gasto_26dic.md` (local, sin publicar) | `a9bdc37ac84fa38ab2170a23b8506c89ccd0d4ad94d9db64ae483fa8fa91c8d7` |
| `acta21_devolucion-parcial-C_26dic.md` (local, sin publicar; reemplazada por la v2) | `787f6cd03c1b3c4bf1940d225228fa4145e17edaecca4f44e7fa900331b387f2` |
| `acta21_devolucion-parcial-C-v2_26dic.md` (local, sin publicar; reemplazada por la v3) | `f04c98ac598fd600e60f65bead2355a37a59a7be02b52bd62df1892a46c4af31` |
| `acta21_devolucion-parcial-C-v3_26dic.md` (local, sin publicar; reemplazada por la v4) | `eea80f822280db722379659b9b168366f8f12e35d90310379a834770c94b3960` |
| `acta21_devolucion-parcial-C-v4_26dic.md`, copia pública | `7782c387d11536a616aba203c66dbc81d809467a614e29db0b27eb97868315a3` |
| `acta21_devolucion-parcial-C-v4_26dic.md`, original (local, sin publicar) | `d4d836fb04b1b712962bfdb6c04996f36cc0cab84b86b1b9bebb06cc26cb7039` |
| `dictamen-teatrero_validez_26dic.md`, copia pública idéntica al original | `3d3c692f2734432f2ceb86e56c3ec627877c7550e7fba3898ab29cd146fdd1bb` |
| `dictamen-teatrero_huellas-18dic-C_26dic.md`, copia pública idéntica al original | `b19cc596fb3b27fc4cd690fe7c75415695066ea2b04f2a59adf6f7a7958dbc3e` |

**Comprobación posterior del 26 de diciembre** (locales, sin publicar)

| Archivo | SHA-256 |
|---|---|
| `comprobar21.py` | `a2219cbac9dfda06c54283a9221db9e719af02e7b7ae1f0c2da68203814d3a61` |
| `1_sha256_antes.json` | `45214d0fdf64dfa8ab796135e7fb1de4d6194cb68e4014272c525b482de28fcc` |
| `2_conteo.json` | `b1a17ae1549cfa2a4821d31c9c1137bf0182cc7c9d5e2a7ce9836a2223d50477` |
| `3_metricas.json` | `9d4b75d2fec0d5912d24856ebeb7f149ea4531345746180fa8b1fbb6362ceef4` |
| `4_sha256_despues.json` | `45214d0fdf64dfa8ab796135e7fb1de4d6194cb68e4014272c525b482de28fcc` |

**Estimación parcial de operaciones del 26 de diciembre** (en esta publicación)

| Archivo | SHA-256 |
|---|---|
| `operaciones21_estimacion_26dic.md` | `4c8f812b709653e462e8c9677ac67025219c9d1e743a2d58da0c40329a446af9` |
| `operaciones21.py` | `ab4c198fc2d6f568fd983c427d662a27da43d78277222674e19df3799c661e90` |
| `operaciones21_26dic.json` | `26ecf6c707cda39509db2bc75d517ed1f0ca0b19f176ce94432b8c0c64548f84` |

## 12. Estado de publicación y lo que queda PENDIENTE
**Publicación autorizada con costo provisional** por el Teatrero, con condiciones, y por el custodio, el 26 de diciembre de 2026.

**1. Costo final de ÉTER-21: PENDIENTE.** Se publicará una adenda cuando Azure permita conciliar el periodo, los recursos y los gastos atribuibles. Hasta entonces este informe **no afirma que el gasto final
haya respetado el tope de USD 35.**

*Lectura agregada del grupo `lab-eter`, diciembre de 2026.* La hizo el custodio en Azure el 26 de diciembre por la tarde. Incluye gasto anterior a ÉTER-21, así que **no es el costo de ÉTER-21**:

| Recurso | USD |
|---|---|
| lab18 | 58,40 |
| Disco | 3,74 |
| IP | 2,48 |
| **Total que muestra Azure** | **64,61** |

Los tres componentes suman 64,62. La diferencia de USD 0,01 puede deberse al redondeo.

*Estimación provisional de ÉTER-21: USD 28,60.* **No es un costo certificado por Azure.** Sale de esta cuenta:

| Paso | USD |
|---|---|
| Lectura del 25 de diciembre (regla v0.15) | 22,95 |
| Más 64,61 − 58,96, cifras informadas por el custodio | 5,65 |
| **Estimación** | **28,60** |

El custodio informó además que la lectura del grupo no había cambiado desde antes de la evaluación: Azure todavía no la había actualizado.

| Qué falta conciliar | Valor |
|---|---|
| Periodo: fecha de inicio y de fin | PENDIENTE |
| Recursos y gastos atribuibles a ÉTER-21 | PENDIENTE |
| Costo de la ejecución (examen: 6 h 8 min 19 s; etapas de la evaluación: 31 s) | PENDIENTE |
| Inactividad: máquina encendida sin trabajar, disco e IP | PENDIENTE |
| Total final frente al tope de USD 35 | PENDIENTE |

**2. Apagado automático de lab18: CERRADO.** Verificado en el portal: activado, a las 11:30 p. m. de Bogotá, según lo informó el custodio el 26 de diciembre.

**3. Huellas: verificadas** las de los archivos marcados «en esta publicación» en el §11. Las de la custodia de etiquetas no se recalcularon: se citan de los registros que ya existían.

**4. Validez: CERRADA.** Dictamen del Teatrero del 26 de diciembre: no se declara inválido por el §11 (§7.4).
