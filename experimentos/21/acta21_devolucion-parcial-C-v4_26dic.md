# ÉTER-21 v0.15 — Acta: devolución parcial del evaluador de C, v4 (copia pública)

- **Fecha del hecho:** 26 de diciembre de 2026.
- **Fecha de esta acta:** 26 de diciembre de 2026, escrita después de la evaluación. No es una constancia hecha en el momento.
- **Reemplaza** a `acta21_devolucion-parcial-C-v3_26dic.md` (SHA-256 `eea80f822280db722379659b9b168366f8f12e35d90310379a834770c94b3960`), que se conserva sin cambios, igual que las anteriores.
- **Incorpora** las correcciones, la rectificación, el dictamen sobre la validez y la determinación sobre las huellas del 18 de diciembre, del Teatrero, transmitidos por Edwin.
- **La escribió:** Code. **Estado:** el Teatrero aprobó esta acta el 26 de diciembre de 2026, condicionada a las correcciones de esta copia, y el custodio (Edwin) autorizó publicar ese
  mismo día a las 15:59 de Bogotá.
- **Cambios de esta copia pública frente al original** (SHA-256 `d4d836fb04b1b712962bfdb6c04996f36cc0cab84b86b1b9bebb06cc26cb7039`, que se conserva sin cambios): esta portada, la ruta local del equipo en la cita del §6 y la frase que presenta esa cita. Nada más.

**Declaración editorial:**

> Por protección de la privacidad del custodio, la ruta local del equipo se ha sustituido por `<PC del custodio>`. Esta modificación es una redacción de información identificativa; no altera el contenido factual del registro, las fechas, los archivos, las huellas SHA-256 ni las conclusiones. El registro original se conserva sin modificaciones en la documentación de custodia.

## 1. Qué pasó
La regla v0.15, §10, paso 9 (b), dice «devolver a lab18 el evaluador de DCASE 2023 desde la custodia». Se devolvió **solo una parte**:

| Contenido en custodia | ¿Volvió a lab18? |
|---|---|
| `ground_truth_data` (7 archivos) | sí |
| `ground_truth_attributes` | **no** |
| `ground_truth_domain` y los demás archivos del repositorio | no |

La custodia tiene 62 archivos en total. Volvieron 7.

## 2. Quién lo autorizó
- **Lo recomendó Code** el 26 de diciembre, a las 19:01:50 UTC.
- **Lo autorizó Edwin, como custodio,** a las 19:12:08 UTC, antes de hacerlo. El texto dice: «recupera de la custodia de C únicamente ground_truth_data (nunca ground_truth_attributes)
  y compara con custodia21.md».
- **Solo se autorizó `ground_truth_data`.** Nunca se autorizó `ground_truth_attributes`, ni para devolverlo ni para procesarlo.
- **También lo autorizó el Teatrero,** según ese mismo mensaje de Edwin. Code no tiene un documento aparte del Teatrero sobre esa autorización.

## 3. Por qué
- El repositorio completo incluye `ground_truth_attributes`. El §6.1 de la regla prohíbe siempre «cualquier archivo de una carpeta `ground_truth_attributes` (del repositorio evaluador o de
  cualquier otro)». Sobre el alcance de las reglas de ÉTER-19, véase en el §6 la «Determinación sobre las huellas de `ground_truth_attributes` del 18 de diciembre de 2026».
- Devolver el repositorio entero habría puesto en lab18 archivos prohibidos. La etapa `c` solo recibe la carpeta `ground_truth_data`.
- El texto literal del paso 9 (b) y la prohibición del §6.1 no encajan del todo. Se siguió la lectura más restrictiva. La regla no se modificó.

## 4. Cómo se hizo
| Hora UTC | Hecho |
|---|---|
| 18:00:40 | se publica el SHA-256 de `puntajes21.json` (commit `5c5d678`) |
| 19:12:08 | llega la autorización |
| 19:13:39 | termina la etapa `d`, la única que decide |
| 19:13:46 | Code lanza la copia de `ground_truth_data` |
| 19:13:51 | consta la comprobación: 7 archivos esperados, 7 recibidos, todos con la huella anotada en `custodia21.md` |
| 19:14:06 | terminan las etapas `c`, `b` y `a` |

La comprobación confirmó que `ground_truth_data` era la única carpeta del evaluador en lab18. No se mostró el contenido de los archivos.

## 5. Efecto
- **En el veredicto: ninguno.** La etapa `d` ya había terminado, y C es solo un seguimiento descriptivo, sin valor confirmatorio.
- **En C:** la etapa `c` terminó con código 0.
- Al cerrar la sesión, las etiquetas de C quedaron en lab18, que está detenida.

## 6. Desviación del §6.1: bytes de `ground_truth_attributes`
**El §6.1 de la regla v0.15 prohíbe siempre «cualquier archivo de una carpeta `ground_truth_attributes` (del repositorio evaluador o de cualquier otro)».** El 26 de diciembre, al calcular las huellas de
los 62 archivos, Code procesó también los bytes de esos archivos. **Es una desviación del §6.1.**
- Su contenido no se mostró, no se interpretó y no se usó.
- Nadie autorizó procesar los atributos. La única autorización, de las 19:12:08 UTC y posterior al cálculo, fue para recuperar `ground_truth_data`: «nunca ground_truth_attributes».
- La orden vigente en ese momento decía: «No abras etiquetas ni puntajes» y «Si para comparar hay que leer etiquetas, detente y pregunta». Code calculó las huellas sin detenerse a preguntar.

**Cronología de las huellas**

| Fecha y hora UTC | Hecho |
|---|---|
| 18 dic, 18:13 (hora del título) | consta la comparación por SHA-256 de los 62 archivos entre lab18 y el PC, antes de generar los puntajes |
| 26 dic, 18:00:40 | se publica el SHA-256 de los puntajes (commit `5c5d678`) |
| 26 dic, 18:42 | Code comprueba que la carpeta de custodia existe y lee su commit. No calcula huellas |
| 26 dic, 18:55:28 a 18:55:44 | Code calcula otra vez las huellas de los 62 archivos en el PC |
| 26 dic, 19:13:46 a 19:13:51 | se devuelven a lab18 los 7 archivos de `ground_truth_data` y se comprueban sus huellas |

### Antecedente del 18 de diciembre
`custodia21.md` dice, textualmente salvo la ruta del equipo, sustituida según la declaración editorial de la portada:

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
20:14 UTC, al preparar el borrador v4 del informe. Después llegó la orden de no abrir la custodia, y desde entonces no se ha abierto: la cita está copiada del registro de la sesión.

### Rectificación del Teatrero sobre su punto 3
Texto del 26 de diciembre, copiado por Edwin:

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

### Dictamen sobre la validez y precisión normativa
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
- **Sobre el 18 de diciembre,** ese dictamen decía: «No se puede declarar infracción retroactiva sin acreditar la prohibición vigente entonces». La determinación posterior del Teatrero, al final de este §6, lo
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

### ACTA C v4 — Determinación sobre las huellas de `ground_truth_attributes` del 18 de diciembre de 2026

**Determinación normativa y cronológica**

La documentación histórica de ÉTER-21 establece que la versión v0.3 fue aprobada como congelable, congelada y publicada el 18 de diciembre de 2026, mediante el commit `0baa2ce6919039e802ba93aa7eef9b3a9356e992`.

La versión v0.5, identificada con SHA-256 `1f139fd4e901327fa0c250128bae7180572aaf57c8c7a0b8baf3f87a747e6161`, figura en el historial como «aprobada con una corrección pendiente» y expresamente como «Nunca se congeló». La versión v0.7 fue congelada posteriormente, el 21 de diciembre de 2026, mediante el commit `2bd3a89ca750198ed4267bf3ae7fdfba448cca82`.

En consecuencia, la versión v0.5 no sustituyó a la v0.3 como regla congelada vigente el 18 de diciembre. La frontera expresa entre los atributos de entrenamiento permitidos y `ground_truth_attributes` prohibido quedó incorporada en una versión posterior y congelada el 21 de diciembre.

La referencia de ÉTER-21 v0.3 a «ÉTER-19 §6» debe interpretarse dentro del alcance que la propia v0.3 asigna a esa disposición: la custodia de D, el examen principal DCASE 2024. Esa referencia no incorpora automáticamente a todo ÉTER-21 las restricciones específicas del experimento ÉTER-19 sobre C. Del mismo modo, la restricción operativa de ÉTER-19 A.10.9 no constituye por sí sola una regla general de ÉTER-21.

**Conclusión sobre el episodio del 18 de diciembre**

El cálculo de SHA-256 de los archivos del evaluador DCASE 2023 que incluían `ground_truth_attributes`, registrado en custodia21.md bajo la fecha del 18 de diciembre de 2026, no constituye una desviación de la regla congelada de ÉTER-21 vigente en esa fecha.

Por tanto, este episodio **no se registra como desviación ni como incumplimiento de ÉTER-21**. La hora exacta del cálculo no consta, pero esa ausencia no altera la determinación, dado que la v0.5 nunca fue congelada y la v0.7 no entró en vigor como versión congelada hasta el 21 de diciembre.

**Separación de episodios**

Esta conclusión se limita al cálculo de huellas registrado el 18 de diciembre. No modifica la determinación independiente sobre el episodio del 26 de diciembre de 2026: en esa ocasión se procesaron bytes de archivos `ground_truth_attributes` de C al calcular SHA-256 de los 62 archivos, pese a la prohibición expresa de ÉTER-21 v0.15 §6.1. Ese episodio sí constituye una desviación procedimental confirmada, aunque no se haya mostrado, interpretado ni utilizado el contenido de esos archivos.

La presente determinación no modifica los resultados, las cifras ni el veredicto científico de ÉTER-21. El resultado continúa siendo **INCONCLUSO**. No se ha establecido una causa que invalide el experimento conforme al criterio de invalidez de §11.

## 7. Conservación
`custodia21.md`, sus huellas y los antecedentes originales se conservan como están. No se reconstruyó ni se borró nada del historial. Para escribir esta acta no se abrió la custodia ni se
recalcularon sus huellas.

## 8. Qué no demuestra esta acta
- El límite de copiar solo una carpeta lo puso la orden de lanzamiento. No es una protección de `evaluar21.py`.
- La autorización del Teatrero consta por lo que transmitió Edwin.

## 9. Huellas SHA-256
Las de la custodia están copiadas de registros anteriores, sin recalcular.

| Archivo | SHA-256 |
|---|---|
| `regla-v0-15.md` | `89d0f8cb28fdabe43df4ca3e111cbe3457c0a736c60dd640ce17dc35c35de18c` |
| `dictamen-teatrero_validez_26dic.md` | `3d3c692f2734432f2ceb86e56c3ec627877c7550e7fba3898ab29cd146fdd1bb` |
| `dictamen-teatrero_huellas-18dic-C_26dic.md` | `b19cc596fb3b27fc4cd690fe7c75415695066ea2b04f2a59adf6f7a7958dbc3e` |
| `custodia21.md` | `0b66a12a80bbe19b75d5b5dc37e4d45e78b143d694a4aae479f6701ab6db17e0` |
| `4_etiquetas_C_sha256.json` (huellas de los 7 archivos) | `4a0c96e5edc05c00a3772f1bf1e1b42f43bc2466d33fd19b7ea5313a0007ec5e` |

Commit del evaluador de C en custodia: `3aa8a9fe09a9a55d9dccb74fd4f17ba9791fb5ea`.
