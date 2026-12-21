# Acta de auditoría del código de ÉTER-21 (regla v0.7, §10 paso 3)

Fecha: 21 de diciembre de 2026.
Esta acta es interpretativa: no modifica criterios, umbrales, comparaciones ni decisiones experimentales de la regla v0.7.
Los textos de las secciones (a), (b) y (c) son literales.

## (a) Consulta original

**Consulta al auditor: ÉTER-21, auditoría del código contra la regla v0.7 (§10 paso 3)**
21 dic 2026

**Contexto.** La v0.7 está congelada y publicada (commit `2bd3a89`, SHA-256 `5c52c1b6…3cda60`). Se auditaron en lab18, solo en lectura, `eter21.py` (`aa11d63d…`) y `valida21.py` (`a0fdbca2…`). Ninguno lee etiquetas de B, C o D. En el disco no hay archivos con nombre `ground_truth_data` ni `ground_truth_attributes`. No se ha congelado código ni corrido ningún examen.

Se piden dos decisiones y se informa un error.

**Decisión 1. Etiquetas de B en el disco**
- El §10 paso 7 exige que «ningún archivo de etiquetas de B está en el disco».
- El §10.1 ordena que en B «se conservan los audios y los manifiestos congelados de ÉTER-19 tal como están» y que no se borren ni renombren archivos heredados.
- **El choque:** según el código de ÉTER-19 (`examen19.py`, función `etiquetas`), las etiquetas de B son un campo, `etiqueta`, dentro de los mismos `.npz` que contienen los audios. No abrimos esos `.npz` para esta consulta. Con una lectura estricta del paso 7, `verificar21` daría ROJO siempre.

Opciones:
- **A (propuesta).** «Archivo de etiquetas» significa un archivo separado, dedicado a etiquetas. Los `.npz` se conservan intactos y `verificar21` comprueba que ninguna función lea el campo `etiqueta` antes del paso 9. Concuerda con el §10.1 y con el paso 9(c), que prevé leer las etiquetas de B «de sus archivos».
- **B.** Lectura estricta: se publica una v0.8 que diga cómo separar las etiquetas de los audios y qué pasa con los originales.

**Decisión 2. Medición de R5**
- El §8 R5 pide medir C(411) y B(411) en el «mismo proceso», y también «como ÉTER-19 A.8».
- El A.8 dice «mismo proceso de Python por modelo, uno tras otro».
- **El choque:** `valida21.py` (líneas 285-287) sigue el A.8: un proceso por modelo, primero C y luego B.

Opciones:
- **A (propuesta).** Vale el A.8: un proceso por modelo, uno tras otro, con los mismos clips y la misma máquina. Permite además medir la memoria pico de cada modelo por separado, que R5 también pide.
- **B.** Un solo proceso para ambos modelos. Habría que cambiar el código y definir cómo se mide la memoria pico de cada uno.

En la validación con audio falso, hecha con la opción A, el cociente max_C / max_B fue 1,57 (límite: 2). Ese dato no decide nada.

**Para su información. Error de programación confirmado (NaN)**
- Si una corrida de C, C-N o A produce NaN, el programa se cae al medir el colapso (`eter21.py`, líneas 228 y 241). Se comprobó con datos sintéticos.
- El §7 dice que un NaN es un resultado (AUC 50). Con la caída, parecería una falla técnica y la corrida podría repetirse.
- Proponemos corregirlo y documentarlo según el §10 paso 5, sin cambiar ningún número de la regla. Las corridas de la validación no tuvieron NaN.

**Preguntas**
1. Etiquetas de B: ¿A o B?
2. R5: ¿A o B?
3. Si elige A en alguna, ¿basta con dejar su interpretación escrita en `auditoria21.md`, o exige una v0.8?
4. ¿Autoriza la corrección del NaN y repetir después la validación técnica con MIMII?

## (b) Agregado a la consulta

**Agregado a la consulta (21 dic 2026). El texto de arriba es el original, sin cambios.**

**Opciones exactas de la pregunta 3** (el original la planteaba sin rotularlas):
- **A.** Basta el acta: su interpretación queda escrita en `auditoria21.md`. No se cambia el texto de la v0.7 ni ningún criterio, umbral o decisión experimental.
- **B.** Se publica una v0.8 con su propio SHA-256, y el código se audita contra ella.

**Propuesta para la pregunta 3:** si eliges A en ambas, el acta con tu interpretación queda en experimentos/21/auditoria21.md, publicada en GitHub con su commit antes de congelar el código, y verificar21 comprueba que esa acta exista.

**Precisión:** el §10 paso 3 pide el acta en `~/lab21/auditoria21.md` con su SHA-256. Se guardaría el mismo archivo en ambos lugares, y `verificar21` comprobaría también que su SHA-256 coincida.

**Aclaración necesaria sobre las etiquetas de B.** Su dictamen dice «mantener custodia fuera del entorno de ejecución». En la opción A, los `.npz` de B permanecen en lab18 con el campo `etiqueta` adentro, y `verificar21` comprueba que ninguna función lo lea antes del paso 9. Confirme una:
- **A1.** Acepta que los `.npz` queden intactos en lab18, con ese control en el código.
- **A2.** Exige que las etiquetas de B estén físicamente fuera de lab18 hasta el paso 9. Habría que separarlas de los audios, y en nuestra lectura eso pide una v0.8.

**Proponemos A1**, porque el §10.1 ordena conservar esos archivos tal como están.

**Para firmar, necesitamos su respuesta a:**
1. Etiquetas de B: ¿A1 o A2?
2. R5: ¿confirma A, un proceso por modelo?
3. Pregunta 3: ¿A (acta) o B (v0.8)?
4. NaN: ¿autoriza corregirlo y repetir completa la validación con MIMII?

**Dato:** lab18 es una máquina virtual de Azure, no una instancia EC2. No se ha corrido ningún examen.

## (c) Dictamen complementario del auditor (teatrero)

Dictamen complementario del auditor — ÉTER-21 v0.7
Fecha: 21 de diciembre de 2026
Estado: Decisiones interpretativas resueltas. Autorización limitada para corrección y validación.

1. Etiquetas de B — A1: ACEPTADA. Los archivos `.npz` permanecerán intactos en lab18. Se exige demostrar que el campo `etiqueta` no es leído ni utilizado antes del paso 9. La verificación deberá cubrir el código y las rutas efectivas de ejecución.
2. R5 — Opción A: CONFIRMADA. Se ejecutará un proceso independiente por modelo, de modo que la medición de memoria pico corresponda individualmente a cada modelo.
3. Pregunta 3 — Opción A: ACEPTADA. No se requiere v0.8. El acta será interpretativa y no podrá modificar criterios, umbrales, comparaciones ni decisiones experimentales. Se conservará el mismo archivo en `~/lab21/auditoria21.md` y `experimentos/21/auditoria21.md`. Ambos ejemplares deberán coincidir en SHA-256 y `verificar21` comprobará esa coincidencia.
4. NaN — CORRECCIÓN AUTORIZADA. Se permite corregir el error de programación documentado y repetir íntegramente la validación con MIMII. La implementación deberá respetar el tratamiento de NaN establecido en la v0.7, sin alterar criterios, excluir unidades ni modificar resultados válidos.

Límite de esta autorización: estas decisiones no autorizan congelar el código ni ejecutar el examen confirmatorio. Primero deberán completarse la corrección, la validación MIMII, la auditoría correspondiente y la congelación verificable del código y del entorno. El examen se realizará únicamente después de superar esos controles.
Dictamen: FAVORABLE, CON AUTORIZACIÓN LIMITADA. La regla v0.7 permanece como referencia normativa; el acta no constituye una nueva versión de la regla.

## (d) Regla auditada

- Regla: ÉTER-21 v0.7, `experimentos/21/regla-v0-7.md`, repositorio fermadeincolombia/eter.
- Commit: 2bd3a89ca750198ed4267bf3ae7fdfba448cca82
- SHA-256: 5c52c1b6e01bba5c0a3304039b74e270e3b591bbeafb0078d32c0074613cda60