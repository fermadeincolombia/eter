# Memoria resonante integrada en un Transformer para la detección acústica de anomalías industriales: mejora observada en máquinas conocidas y superioridad no demostrada en máquinas nuevas

**Cuatro etapas experimentales preregistradas del Laboratorio ÉTER (ÉTER-16/16b a ÉTER-19)**

Edwin Fernando López Tuberquia — Laboratorio ÉTER / Repuestify S.A.S, Medellín, Colombia

*Versión 1.0 (español) — 15 dic 2026. Versión lingüística en español del mismo trabajo que la versión en inglés depositada junto a ella; texto idéntico a la v0.3 revisada, sin la nota editorial. Todos los números salen de los archivos publicados en github.com/fermadeincolombia/eter (carpeta `experimentos/`). Ninguna cifra cambió desde la v0.1 ni después de abrir los exámenes.*

---

## Resumen

Probamos si una memoria resonante pequeña ayuda a un Transformer a detectar fallas de máquinas por su sonido. La memoria tiene 32 osciladores lineales de segundo orden, sin acople, calculados de forma exacta por FFT.

**Método común (ÉTER-17 a 19):** la memoria se integró en el Transformer, el objetivo de aprendizaje fue predecir el siguiente cuadro del espectro mel y el error de predicción fue la señal de anomalía. Antes, ÉTER-16b había probado otro diseño: un coordinador que escogía entre detectores separados.

**Protocolo:**
- cada experimento siguió una regla escrita y revisada antes del código;
- hubo controles de tamaño (un Transformer con el mismo número de parámetros entrenables) y placebos;
- el código se congeló con huellas sha256 y las semillas reservadas se abrieron una sola vez;
- en ÉTER-19, los puntajes se sellaron con hash antes de leer las etiquetas.

**Resultados:**
- **Máquinas conocidas (MIMII, 16 unidades).** La memoria resonante superó al Transformer de igual tamaño con intervalos que excluyen el cero:
  - ÉTER-17: +2,8 puntos de AUC (IC 95 %: 1,7 a 4,0);
  - ÉTER-18: +3,0 (IC 95 %: 2,4 a 3,5), con +5,2 en las máquinas difíciles y a 1,17 veces el costo.
- **Máquinas nunca vistas.** La superioridad no se demostró:
  - DCASE 2021 (ÉTER-18): +1,1 (IC: −0,1 a 2,2);
  - DCASE 2023, examen decisivo de ÉTER-19: +0,21 (IC entre máquinas: −1,11 a +1,54).
  - En DCASE 2023, todos los modelos quedaron entre 53,6 y 54,9 de AUC, cerca del azar.
- **Osciladores fijos o entrenados.** Dentro de un margen de equivalencia de ±1 punto fijado antes del examen, entrenar los osciladores no aportó una mejora relevante frente a dejarlos fijos (IC 90 %: −0,01 a +0,62).
- **Signo de las diferencias.** Entre ÉTER-17 y ÉTER-19 hubo seis comparaciones descriptivas de medias entre el modelo resonante y el Transformer comparable. Las seis diferencias estimadas fueron no negativas. Este patrón no constituye evidencia acumulada de superioridad: los exámenes no son independientes y varios intervalos incluyen el cero.

Publicamos completo el resultado negativo de ÉTER-19.

---

## 1. Introducción

Una máquina suena distinto antes de fallar. Un técnico con experiencia lo reconoce porque conoce cómo suena *esa* máquina cuando está sana. La detección no supervisada de anomalías por sonido intenta lo mismo: aprender solo de sonidos normales y marcar lo que se aparta. Es el problema de los retos DCASE Task 2 y de los conjuntos MIMII, MIMII DUE y ToyADMOS2 [1–5].

La idea de ÉTER viene del mantenimiento industrial. En lugar de neuronas que solo se prenden y se apagan, usar elementos que **resuenan**, como cuerdas. La señal excita un medio, el medio guarda la historia reciente en su vibración, y esa vibración ayuda a predecir lo que sigue. Matemáticamente, cada oscilador es un filtro lineal: su salida es la convolución de la entrada con su respuesta al impulso.

Esta familia se emparenta con los modelos de estado lineales usados en aprendizaje profundo: S4 [7], LRU [8] y, en especial, LinOSS [9], que se construye a partir de osciladores armónicos forzados. ÉTER no reproduce esos modelos y no dice haber inventado la familia. Tampoco usa sus parametrizaciones ni sus métodos de entrenamiento: emplea un banco pequeño de osciladores discretos de segundo orden, dentro de un Transformer de un bloque. Lo que hace es probar, con exámenes reservados, controles de tamaño, placebos y máquinas nuevas, si una memoria resonante física y pequeña ayuda a escuchar fallas.

## 2. Cómo trabaja el laboratorio

1. **La regla se escribe antes del código.** Fija la pregunta, los modelos, los controles, las semillas, los umbrales y las frases exactas de cada veredicto posible.
2. **Revisión crítica antes de ver resultados.** Una herramienta de inteligencia artificial (ChatGPT, de OpenAI) hace una revisión crítica de la metodología. Sus observaciones quedan en un anexo de cada regla. No hubo auditoría humana independiente (§11).
3. **Validación con pocas semillas**, que no son las del examen. Se permite una sola corrección de programación, registrada. Ningún umbral cambia.
4. **El código se congela con huellas sha256**, y solo entonces se abren, una vez, las semillas reservadas.
5. **El veredicto es el que dice la regla.** Lo que falla también se publica.

En ÉTER-19 se agregó un candado más. Los puntajes de todos los modelos se sellaron con sha256 (`cb616250…e169`, commit `bf29235`) antes de abrir el archivo de etiquetas. Una auditoría automática del código comprobó que una sola función podía leer las etiquetas y que solo la llamaba el paso final de evaluación.

## 3. Arquitectura (R18, usada desde ÉTER-18)

- **Entrada:** cuadros mel de 64 bandas a partir de audio de 16 kHz, con NFFT de 1.024, salto de 512 (31,25 cuadros por segundo) y logaritmo natural. Un Transformer de 1 bloque (d = 64, 4 cabezas) predice el cuadro siguiente a partir de 8 cuadros de contexto.
- **Memoria resonante:** 32 osciladores independientes, con s_j[t] = a_j s_j[t−1] + b_j s_j[t−2] + (E·m[t])_j, donde a_j = 2 q_j cos f_j y b_j = −q_j². Como q_j < 0,98, cada oscilador es estable por construcción.
- **Cálculo exacto por FFT:** la salida es la convolución causal con h_j[k] = q_j^k · sin((k+1) f_j) / sin f_j. En ÉTER-19 el núcleo mide K = 311 cuadros (10 s). Las pruebas lo confirman: el resultado es igual al paso a paso (error de 5,9·10⁻⁸) y causal (0,0).
- **Puerta:** ficha(t) = m[t] + g ⊙ LayerNorm(proy(s[t])) + pos. El vector g tiene 64 valores y arranca en 0, así que el modelo solo usa la memoria si le sirve.
- **Presupuesto:** para que el modelo resonante quepa en el mismo número de parámetros entrenables que el Transformer de control (±10 %), se achica la capa interna de su Transformer (112 frente a 128).
- **Entrenamiento:** 20 épocas, Adam con tasa 1e-3, lotes de 256 ventanas, solo CPU.
- **Puntaje (ÉTER-19, "huella"):** con el modelo congelado se calcula, por máquina, la media μ y la desviación σ del error por banda en 30 clips sanos. El puntaje es S = media de (e − μ)/σ, y un valor más alto significa más anómalo.
- **Orientación verificada en el código congelado** (`eter19.puntaje`, `eter19.auc`, `examen19.etiquetas`). El AUC se calcula con la etiqueta 1 para las fallas (MIMII) o los anómalos (archivo oficial de DCASE). No hay inversión accidental de la métrica.

El Transformer ve 8 cuadros (0,25 s); la memoria resonante integra hasta 10 s de historia. Esto se retoma en el §8.2.

## 4. Datos y licencias

| Conjunto | Uso | Unidades |
|---|---|---|
| MIMII [1], 6 dB (ventiladores, válvulas, bombas, deslizadores) | Entrenar y medir en máquinas conocidas | 16 |
| DCASE 2021 Task 2 [2]: gearbox (MIMII DUE [5]) y ToyTrain (ToyADMOS2 [4]), secciones 00–02 | Máquinas nunca vistas (ÉTER-18); réplica en ÉTER-19 | 6 |
| DCASE 2023 Task 2 [3], evaluación, sección 00, dominio fuente: Vacuum, ToyTank, ToyNscale, ToyDrone, bandsaw, grinder, shaker | **Examen externo decisivo de ÉTER-19** | 7 |

Licencias:

| Conjunto | Licencia | Fuente |
|---|---|---|
| MIMII | CC BY 4.0 | registro de Zenodo 3384388 y archivo de NYU (DCASE 2019) |
| MIMII DUE | CC BY-NC-SA 4.0 | registro de Zenodo 4740355 |
| ToyADMOS2 | licencia propia del autor (LICENSE.pdf) | registro de Zenodo 4580270 |
| DCASE 2023 Task 2 | CC BY 4.0 en los metadatos de Zenodo y CC BY-NC-SA en la página del reto | se aplica la más restrictiva |

- La discrepancia de DCASE 2023 no está resuelta jurídicamente. Se guardan la URL, la fecha de consulta y lo que dice cada fuente.
- Los audios no se redistribuyen. Se publican los manifiestos con el sha256 de cada archivo y los programas de descarga.
- La licencia MIT del repositorio cubre el código y los documentos del laboratorio, no los conjuntos de datos.
- El uso es solo de investigación.

## 5. Experimentos y resultados

### ÉTER-16 y 16b: escoger el detector desde afuera
Un coordinador debía escoger, para cada máquina, entre tres detectores: Gauss (A), Transformer (C) y un banco de 64 resonadores al azar con cabeza lineal (K).
- **ÉTER-16 no se ejecutó.** En la validación se vio que, con 4 máquinas, el coordinador no tenía con qué aprender. El examen no se abrió.
- **ÉTER-16b** (16 máquinas, semillas 101–105): el coordinador fue peor que usar siempre el Transformer (−1,6 AUC, IC −2,1 a −1,0). Veredicto: NINGUNO.
- **El banco de resonadores K:** en la configuración evaluada, usado como detector independiente, no superó al Transformer (77,9 frente a 82,5 de media) y cayó por debajo del azar en una válvula (AUC ≈ 21 en la validación).
- **Qué se hizo después:** este resultado motivó investigar la memoria resonante como componente integrado en una arquitectura de mayor capacidad. No demuestra que cualquier detector resonante independiente sea inútil.

### ÉTER-17: osciladores dentro del Transformer — veredicto NINGUNO
32 osciladores acoplados y aprendidos dentro de un Transformer del mismo tamaño. Examen con las semillas 201–205.

| Comparación | Diferencia de AUC | IC 95 % | Regla |
|---|---|---|---|
| R − Transformer | +2,8 | 1,7 a 4,0 | pasa |
| R − Transformer ancho (mismo tamaño) | +2,9 | 2,2 a 3,5 | pasa |
| R − placebo | +4,1 | 3,2 a 4,9 | pasa |
| R − congelado | +0,6 | −0,7 a 1,9 | falla |
| R − sin acople | −0,4 | −1,9 a 1,0 | falla |

- La ganancia se concentra en las máquinas difíciles: +5,0 (en las fáciles, 0,0).
- **El veredicto fue NINGUNO** por dos reglas escritas antes: una válvula (valve_id_02) cayó 5,9 puntos (el límite era 5) y el costo fue 2,34 veces el del Transformer (el límite era 2).
- **Nota de transparencia:** el examen se abrió antes de que terminara la revisión metodológica porque el crédito de cómputo vencía. No se cambió ninguna línea de código ni ningún umbral.

### ÉTER-18: sin acople, por FFT, con puerta
Examen con las semillas 301–305, conjuntos A (MIMII) y B (DCASE 2021) a la vez.

| # | Regla | Resultado | ¿Pasa? |
|---|---|---|---|
| 1 | MIMII: R18 − Transformer ≥ +2, IC sin tocar 0 | +3,0 [2,4 ; 3,5] | sí |
| 2 | MIMII: R18 − Transformer ancho ≥ +1,5 | +3,2 [2,4 ; 4,0] | sí |
| 3 | MIMII: R18 − placebo ≥ +2 | +4,0 [3,3 ; 4,7] | sí |
| 4 | Ninguna máquina más de 5 puntos abajo | peor −4,3 (valve_id_02) | sí |
| 5 | Costo ≤ 2× | 1,17× | sí |
| 6 | **Máquinas nunca vistas:** R18 − Transformer ≥ +1, IC sin tocar 0 | +1,1 [−0,1 ; 2,2] | **no** |
| 7 | Aprender los osciladores ≥ +1 | +0,2 [−0,2 ; 0,5] | **no** |

- En MIMII, la ganancia está en las máquinas difíciles (+5,2). Las válvulas id_00, 04 y 06 suben entre 12 y 28 puntos.
- La puerta protege un poco: sin ella, valve_id_02 habría caído −5,6.

### ÉTER-19: huella de cada máquina y examen externo — resultado NEGATIVO
- **Pregunta:** con un oído aprendido solo en MIMII y una huella de 30 sonidos sanos de cada máquina nueva, ¿una memoria resonante **fija** (F) escucha mejor que un Transformer con los mismos parámetros entrenables (C ancho)?
- **Controles:** una memoria del mismo tamaño que **no oscila** (N), y la misma memoria calculada sobre **otro** clip (D-P).
- **Diseño:** 100 entrenamientos (semillas 401–410, dos sorteos de osciladores).
- **Estadística:** la unidad de análisis es la máquina, con IC entre máquinas e IC por semillas.
- **Orden de prueba:** las hipótesis se prueban en orden fijo, H1 → H2 → H3.

| Regla (DCASE 2023, 7 máquinas) | Media | IC 95 % entre máquinas | IC 95 % por semillas | A favor | Resultado |
|---|---|---|---|---|---|
| R1: F − C ancho | +0,21 | −1,11 a +1,54 | −0,47 a +0,89 | 4/7 | **FALLA** |
| R2: F − N (exploratoria) | −0,62 | −2,91 a +1,66 | −1,44 a +0,20 | 3/7 | falla |
| R3: F − D-P (exploratoria) | +0,42 | −0,82 a +1,66 | −0,24 a +1,07 | 4/7 | falla |
| R8: L − F (IC 90 %, margen ±1) | +0,31 | −0,01 a +0,62 | — | 6/7 | **equivalentes** |

| AUC medio | F | L | N | D-P | C | C ancho |
|---|---|---|---|---|---|---|
| A: MIMII (réplica) | 85,5 | 85,3 | 82,7 | 81,4 | 81,2 | 81,2 |
| B: DCASE 2021 (réplica) | 56,9 | 56,5 | 56,0 | 56,7 | 56,4 | 56,8 |
| C: DCASE 2023 (decide) | 54,3 | 54,6 | 54,9 | 53,9 | 53,6 | 54,1 |

- **Costo (R5, pasa):** latencia mediana de 7,63 ms para F, 7,15 ms para C y 7,37 ms para C ancho; máxima de 13,5, 12,9 y 13,6 ms. Es la misma máquina, con 1 hilo. **F fue un poco más lento que C**, dentro del límite.
- **Robustez al sorteo (R6):** falla en los dos sorteos.

## 6. Síntesis descriptiva de los seis exámenes

| Examen | Conjunto | Resonante − Transformer comparable | IC 95 % | Interpretación estadística |
|---|---|---|---|---|
| ÉTER-17 | MIMII | +2,9 (vs. ancho) | 2,2 a 3,5 | diferencia positiva; IC excluye el cero |
| ÉTER-18 | MIMII | +3,2 (vs. ancho) | 2,4 a 4,0 | diferencia positiva; IC excluye el cero |
| ÉTER-18 | DCASE 2021 (nuevas) | +1,1 (vs. C) | −0,1 a 2,2 | superioridad no demostrada |
| ÉTER-19 | MIMII (réplica) | +4,3 (vs. ancho) | −0,4 a 9,0 entre máquinas; 3,0 a 5,6 por semillas | depende de la unidad de análisis; con la máquina como unidad, el IC incluye el cero |
| ÉTER-19 | DCASE 2021 (réplica) | +0,08 (vs. ancho) | −3,1 a 3,3 | superioridad no demostrada |
| ÉTER-19 | DCASE 2023 (decide) | +0,21 (vs. ancho) | −1,11 a 1,54 | superioridad no demostrada |

*Nota sobre la tabla:* el comparador no es idéntico en todas las filas. Cinco filas comparan con el Transformer ancho (C ancho) y la de ÉTER-18 en DCASE 2021 compara con el Transformer original (C), como fijó la regla de ese experimento. Las seis magnitudes no miden exactamente el mismo contraste y no deben compararse directamente entre sí.

En las seis comparaciones, las diferencias medias estimadas fueron no negativas. Este patrón no constituye evidencia acumulada de superioridad, por tres razones:
- **No son exámenes independientes.** MIMII se repite y el diseño de cada experimento nació del anterior. La tabla es una síntesis histórica, no una prueba.
- **Un IC que incluye el cero no demuestra equivalencia.** La única equivalencia demostrada en este trabajo, con margen fijado antes, es la de R8 (osciladores fijos frente a entrenados).
- **Por máquina hubo pérdidas.** valve_id_02 cayó −5,9 en ÉTER-17 y −4,3 en ÉTER-18; ToyTrain_s00, −5,5 en ÉTER-19 (réplica B). Y el banco de resonadores K de ÉTER-16b, usado como detector independiente, quedó por debajo del Transformer.

## 7. Discusión

**Lo que quedó demostrado:** en MIMII, con examen reservado y controles de tamaño y placebo, una memoria resonante pequeña dentro de un Transformer mejora la detección (+3,0 AUC en ÉTER-18), sobre todo en las máquinas difíciles, sin dañar ninguna máquina más de 5 puntos y a 1,17 veces el costo.

**Osciladores fijos y aprendidos:** en ÉTER-19 resultaron equivalentes dentro del margen preregistrado de ±1 punto de AUC. Bajo las condiciones evaluadas, aprender sus parámetros no produjo una mejora relevante frente a fijarlos. Sin embargo, los experimentos no permiten atribuir de forma concluyente la ventaja observada en MIMII al carácter oscilatorio de la memoria, frente a otras propiedades de la representación temporal. En DCASE 2023, la memoria sin oscilación (N) quedó cerca de F (F − N = −0,62, sin diferencia clara). Además, una memoria sin acople y una memoria que no oscila son controles distintos.

**Lo que no quedó demostrado:**
- que la ventaja se sostenga en máquinas nuevas;
- que la oscilación sea el mecanismo causal de la mejora;
- que importe calcular la memoria sobre el propio sonido juzgado.

**Dificultad compartida en DCASE 2023:** todos los modelos quedaron cerca del azar, con medias entre 53,6 y 54,9, lo que apunta a una dificultad de generalización común a las arquitecturas evaluadas en ese conjunto.
- En Vacuum (≈ 37) y ToyTank (≈ 45), todos los modelos obtuvieron AUC por debajo de 50.
- Con la convención de puntuación usada (verificada en el código, §3), esto es compatible con una inversión del ordenamiento: en términos de ordenamiento, los sonidos anómalos tendieron a recibir errores de predicción menores que los normales.
- El fenómeno sugiere una limitación del criterio de puntuación basado en el error de predicción. Pero estos resultados no permiten atribuir la inversión al objetivo mel ni descartar explicaciones relacionadas con los datos (tipo de anomalía, condiciones de grabación) o con el protocolo de evaluación.

**Limitaciones:**
- MIMII baraja los mismos clips entre semillas.
- No se pudo verificar la independencia por grabación original.
- La memoria pico medida (≈ 674 MB) es la del proceso completo, no la del modelo.
- La medición de costo es representativa (una semilla), no de las 100 corridas.
- La revisión metodológica fue asistida por IA, sin auditoría humana independiente.

## 8. Trabajo futuro

1. **ÉTER-21: predecir la representación en vez de la señal.** Usa un objetivo de tipo JEPA [10, 11], conservando la memoria resonante. El examen decisivo será en las mismas 7 máquinas de DCASE 2023, con los mismos archivos y particiones. Se declarará que ese conjunto ya se usó en ÉTER-19 y se sellarán los nuevos puntajes antes de revelar las etiquetas. La unidad de análisis es la máquina.
2. **Eficiencia con contextos largos.** La memoria resonante de ÉTER-19 integra información de hasta 311 cuadros (unos 10 s), mientras que el Transformer de comparación usa 8 cuadros de contexto.
   - **La hipótesis:** una memoria temporal basada en convolución causal podría dar un horizonte de integración más amplio sin exigir el costo de atención de un Transformer con una secuencia equivalente. El costo de la atención estándar crece con el cuadrado de la longitud de la secuencia [6, 8].
   - **Lo que no está demostrado:** esa ventaja. No se ha comparado la memoria resonante con un Transformer que procese los mismos 311 cuadros en condiciones equivalentes, y en la medición publicada F no fue más rápido que C.
   - **Cómo se va a medir:** con un protocolo propio, igualdad de tarea, margen de rendimiento preregistrado, memoria del modelo, latencia p50 y p95, energía por inferencia y el mismo equipo.
3. **Diagnóstico del puntaje.** Invertir deliberadamente el puntaje en Vacuum y ToyTank, como análisis exploratorio con regla propia. No cambia el veredicto de ÉTER-19 ni cuenta como mejora oficial.
4. **ÉTER-20: vibración de rodamientos.** Hay reglas congeladas de elegibilidad de bancos y de etapas de degradación (XJTU-SY). No habrá código de modelos hasta completar la evidencia de elegibilidad.

## 9. Disponibilidad

- **Repositorio:** github.com/fermadeincolombia/eter, con reglas, anexos de revisión, código, manifiestos, registros de examen y salidas JSON completas. Para el artículo se creará una versión etiquetada del repositorio, que se archivará en Zenodo.
- **Huellas clave:**
  - regla de ÉTER-19: `e9bc79cf7c3e95643544dcd7056ad47d336146a6869acc81f2ce44214ce61b56`;
  - puntajes sellados: `cb616250ae37ab6eaeaf799d03db09b4b3736a4f49392248e36ed8b88523e169`;
  - congelado de ÉTER-19: `df922dc59706705092be8cf8a9a883ce1669e9344f1e7892d0017bf894ac24ee`;
  - congelado de ÉTER-18: `553e9037294f242bbfd10034792c65fd389844f42f2e03004cbab613c5ae0e8e`.
- **Commits:** 6d02214 (resultado de ÉTER-18), bf29235 (sello de ÉTER-19), e04ff16 y 5af55b7 (resultado de ÉTER-19).
- **Pendiente:** el código de ÉTER-16b corrió en una máquina que ya se borró; sus huellas sha256 están en el resultado.

## 10. Contribuciones

E. F. López Tuberquia concibió el proyecto y la hipótesis de la memoria resonante. También decidió las preguntas y los criterios de cada experimento, supervisó la ejecución y es responsable del contenido. El uso de herramientas de IA se declara en el §11.

## 11. Declaración sobre el uso de herramientas de inteligencia artificial

- **ChatGPT (OpenAI):** se usó para la revisión crítica de la metodología antes de cada examen, el análisis de la coherencia de las interpretaciones, la identificación de posibles inconsistencias y la revisión editorial de este manuscrito.
- **Claude (Anthropic):** se usó como asistente para redactar borradores de las reglas, escribir y probar el código de los experimentos y de las auditorías automáticas, extraer las cifras de las salidas publicadas y redactar los borradores de este manuscrito.
- **Responsabilidad del autor:** la concepción científica, las decisiones experimentales, la supervisión de los procedimientos, la validación de los resultados y la responsabilidad sobre el contenido final corresponden al autor.
- **Límites del uso de IA:** las sugerencias de las herramientas se consideraron críticamente. No se trataron como evidencia experimental ni como sustituto de una verificación independiente. Todas las cifras provienen de las salidas de código congelado publicadas en el repositorio; esto indica su procedencia y no significa que una herramienta de IA las haya verificado de forma independiente. El autor responde por su correspondencia con los registros.

## 12. Referencias (verificadas el 15 dic 2026)

[1] H. Purohit, R. Tanabe, T. Ichige, T. Endo, Y. Nikaido, K. Suefusa, Y. Kawaguchi, "MIMII Dataset: Sound Dataset for Malfunctioning Industrial Machine Investigation and Inspection," en *Proc. Detection and Classification of Acoustic Scenes and Events Workshop (DCASE 2019)*, pp. 209–213, 2019. arXiv:1909.09347.

[2] Y. Kawaguchi, K. Imoto, Y. Koizumi, N. Harada, D. Niizumi, K. Dohi, R. Tanabe, H. Purohit, T. Endo, "Description and Discussion on DCASE 2021 Challenge Task 2: Unsupervised Anomalous Sound Detection for Machine Condition Monitoring under Domain Shifted Conditions," en *Proc. Detection and Classification of Acoustic Scenes and Events Workshop (DCASE 2021)*, 2021. arXiv:2106.04492.

[3] K. Dohi, K. Imoto, N. Harada, D. Niizumi, Y. Koizumi, T. Nishida, H. Purohit, R. Tanabe, T. Endo, Y. Kawaguchi, "Description and Discussion on DCASE 2023 Challenge Task 2: First-Shot Unsupervised Anomalous Sound Detection for Machine Condition Monitoring," en *Proc. Detection and Classification of Acoustic Scenes and Events Workshop (DCASE 2023)*, 2023. arXiv:2305.07828.

[4] N. Harada, D. Niizumi, D. Takeuchi, Y. Ohishi, M. Yasuda, S. Saito, "ToyADMOS2: Another Dataset of Miniature-Machine Operating Sounds for Anomalous Sound Detection under Domain Shift Conditions," en *Proc. Detection and Classification of Acoustic Scenes and Events Workshop (DCASE 2021)*, 2021. arXiv:2106.02369.

[5] R. Tanabe, H. Purohit, K. Dohi, T. Endo, Y. Nikaido, T. Nakamura, Y. Kawaguchi, "MIMII DUE: Sound Dataset for Malfunctioning Industrial Machine Investigation and Inspection with Domain Shifts due to Changes in Operational and Environmental Conditions," en *Proc. IEEE Workshop on Applications of Signal Processing to Audio and Acoustics (WASPAA)*, 2021. arXiv:2105.02702.

[6] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, Ł. Kaiser, I. Polosukhin, "Attention Is All You Need," en *Advances in Neural Information Processing Systems 30 (NeurIPS 2017)*, pp. 5998–6008, 2017. arXiv:1706.03762.

[7] A. Gu, K. Goel, C. Ré, "Efficiently Modeling Long Sequences with Structured State Spaces," en *Proc. International Conference on Learning Representations (ICLR 2022)*, 2022. arXiv:2111.00396.

[8] A. Orvieto, S. L. Smith, A. Gu, A. Fernando, C. Gulcehre, R. Pascanu, S. De, "Resurrecting Recurrent Neural Networks for Long Sequences," en *Proc. 40th International Conference on Machine Learning (ICML 2023)*, PMLR 202, pp. 26670–26698, 2023. arXiv:2303.06349.

[9] T. K. Rusch, D. Rus, "Oscillatory State-Space Models," en *Proc. International Conference on Learning Representations (ICLR 2025)*, 2025. arXiv:2410.03943.

[10] Y. LeCun, "A Path Towards Autonomous Machine Intelligence," documento de posición, versión 0.9.2, 27 jun 2022. OpenReview: BZ5a1r-kVsf.

[11] M. Assran, Q. Duval, I. Misra, P. Bojanowski, P. Vincent, M. Rabbat, Y. LeCun, N. Ballas, "Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture," en *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR 2023)*, pp. 15619–15629, 2023. arXiv:2301.08243.