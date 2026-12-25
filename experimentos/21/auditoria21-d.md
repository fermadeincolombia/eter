# ÉTER-21 — Auditoría contra la regla v0.15 (auditoria21-d.md)

Regla auditada: `regla-v0-15.md`, SHA-256 `89d0f8cb28fdabe43df4ca3e111cbe3457c0a736c60dd640ce17dc35c35de18c`.
Si la regla cambia en un solo byte, esta acta se rehace.
Fecha: 25 de diciembre de 2026. Las actas `auditoria21.md` (v0.7), `auditoria21-b.md` (v0.12) y `auditoria21-c.md` (v0.14) no se modifican.
La escribió Code. Autorización y dictamen sobre la regla: `confirmacion-teatrero-v0-15.md`, SHA-256
`d5e29afd1af3dbd8523048fca5a5418687e9a48873c99a593e7641fe9756ce9c`.

**Resultado:** el código aplicado en lab18 corresponde a la v0.15 y todas las pruebas exigidas dieron lo esperado. Al escribirla no se había
congelado con la v0.15 ni corrido el examen, y no se leyeron etiquetas reales. No muestra nombres de clips.

## 1. Qué cambió frente a la v0.14
- **Un solo cambio de fondo:** el tope del §9 pasa de USD 25 a USD 35 (`TOPE_USD` en `congelar21.py` y `examen21.py`).
- **Identidad:** versión, huella y dirección de la regla en cuatro programas; y esta acta, que `congelar21` y `verificar21` ahora exigen.
- **Sin cambios:** arquitectura, semillas, datos, fases, métricas, umbrales, criterios y evaluación. En la regla, §1 a §8, §10.1 a §10.4, §11 y
  §12 son idénticos byte a byte a la v0.14.
- Diff de la regla: `5c1484de3794bc5c403930a6cdcd4825c0935da826b15c65debfdcc38ce31199`.
  Diff del código: `9c43ceacc41f7c34a762165b29b668a0c361d62acb79d2140b08b1b6d2eeea85`.

| Programa | SHA-256 vigente en lab21 |
|---|---|
| `congelar21.py` | `51e1521cf9ce67f8fb8239382037454ed5f32edb4ac81817c9623638972457a0` |
| `evaluar21.py` | `7e1f6e2cb9c27f451311b2afc122324e83ec6766b2a4f552838364c350b89ef4` |
| `examen21.py` | `3829d12d6b8f557923e89e5759aa68566b849914cdd802200e13fb12ab07cdad` |
| `verificar21.py` | `9f4bc9986a393a90c7f1fdd41471e0ecb3ecab7b260548132981105f0df080f5` |

Los demás programas conservan el SHA-256 del congelado v0.14. `examen21_v08.py` sigue con su tope de USD 25: solo es la referencia de la
prueba de separación y con él no se corre el examen.

## 2. Puntos (a) a (i) del §10 paso 3
Valen las pruebas de `auditoria21-b.md` y `auditoria21-c.md`: el texto de esos puntos es el mismo y ninguna función que los sostiene cambió.
Se comprobó comparando la estructura de los cuatro programas antes y después: solo cambian el tope, la huella, la dirección, los textos de
versión y la exigencia de esta acta. Además, hoy se repitieron las pruebas del §3 sobre el código ya aplicado.

## 3. Pruebas sobre lo aplicado (25 dic 2026, UTC)
| Prueba | Resultado | Fin |
|---|---|---|
| Ensayo completo con `strace -f` | VERDE: 458.205 aperturas exitosas, 0 sin explicar | 17:49:02 |
| `comparar21` | VERDE: 164 comparaciones, 0 distintas | 17:41:46 |
| Separación bit a bit | VERDE: cinco modelos idénticos | 18:22:40 |
| Evaluador con datos falsos | VERDE: 27 de 27 | 17:49:04 |
| B1 a B8, segunda corrida | 96/96, 14/14, 13/13, 61/61, 133/133, 14/14, 4/4 y 8/8 | 18:31 |
| B9, entorno contaminado a propósito | los tres programas dan ALTO, como debe ser | 18:31 |
| `verificar21`, antes de congelar | 23 VERDES; rojos solo 2, 3 y 4 (esta acta sin publicar y sin congelar) | 18:32 |

## 4. Fallo de B1 y B2 en la primera corrida, y su arreglo
- **Qué pasó (17:41 UTC):** B1 dio 92 de 96 y B2, 1 de 14. Code paró antes del paso 6 y lo informó.
- **Causa:** `casa_de_pruebas.py` arma una copia del laboratorio donde las carpetas van como enlaces. `lab21/examen21/` se creó el 24 dic a las
  19:35 UTC, después de la última corrida de los bancos, y entró como enlace. El control de módulos rechaza un enlace con ese nombre, como debe.
  Los programas del examen no fallaron.
- **Arreglo, autorizado:** una línea de ese guion de prueba deja de copiar `lab21/examen21`. No toca regla, programas ni datos preparados. SHA-256 del diff:
  `312d9b3f30ec7f7833e49da51f3941b13d67d4f36ed0d571ba10a13c4ce2a11b`. Completo:

```diff
11c11
<         if n in ('__pycache__', '.git'):
---
>         if n in ('__pycache__', '.git') or (lab, n) == ('lab21', 'examen21'):
```

- **Qué corrige y qué no:** corrige solo cómo se arma la copia de prueba, para que vuelva a ser como la de las corridas anteriores. No cambia lo que se
  exige para aprobar: `prueba_colision.py` (B1) y `prueba_datos_jaula.py` (B2) son byte a byte los mismos en las dos corridas. `lab21/examen21/` no
  se borró ni se alteró.
- **Los fallos quedan registrados:** B1 92 de 96 y B2 1 de 14 son el resultado de la primera corrida. La segunda no los sustituye.
- **Después:** B1 a B9 se repitieron completos. Los registros de las dos corridas se conservan.
- **Adaptación de otros guiones:** los de B5, B6 y B8 se apuntaron a la v0.15 antes de la primera corrida, como
  anunciaba la propuesta aprobada. La versión anterior que deben rechazar pasa a ser la v0.14; antes era la v0.13 en B5 y B8 (B8 conserva la v0.12) y
  la v0.12 en B6. B5 suma cinco casos para esta acta. La cantidad de casos no baja en ninguno y su criterio no cambia. SHA-256 del diff: `7f6526105b580f1d3874b79cda9a76dbb8490e35b2978134b19f4449bc56d06f`.

## 5. Aclaraciones
1. **NPY.** «NPY distinto de 1.0 no se admite» es exacto solo para arreglos **con objetos**: en NPY 2.0 o 3.0 se rechazan. Un arreglo **sin
   objetos** en 2.0 o 3.0 sí se lee, con `allow_pickle=False`, y no ejecuta contenido. No cambia la regla ni el código.
2. **Caso 10f.** Si los nombres de un `.npz` traen contenido ejecutable, `evaluar21.py` termina en un error de Python (ValueError), no en ALTO. No
   ejecuta el contenido ni lee etiquetas.
3. **Límite del AUC 50.** Un `modelo.pt` rechazado por la carga segura cuenta como falla técnica. Tras las repeticiones del §7 queda «PERDIDA» con
   AUC 50; no da ALTO.
4. **Interrupción.** Si el examen se interrumpe, se conservan los registros, no se reanuda y se consulta al Teatrero.

## 6. `tabla21.json`, listas de las vitrinas y privacidad
- `tabla21.json` es la misma del commit `13f0153` (`34261d5ad727b48507013c9f06cf982e9b9f54fe11324d19fa079c9f1c697051`). No se volvió a preparar. El
  vínculo con esta regla consta en `sha256_tabla21_v0-15.txt`.
- Con esta acta se publican `preparado21.json` (`4749dc8d52434a4ea0604ededed514ada95a146a36225c193702e4fa535d2d0c`) y `montajes21.json`
  (`9e1ab200d1d83f2d29563d6dbbd4ff10e3c8295ea3941e11f4bb90c1322cfa07`), sin modificarlos.
- **Control de privacidad:** se buscaron los 3.083 nombres de la tabla, sus códigos, palabras de etiqueta, correos, claves y direcciones IP: ninguno
  aparece. `montajes21.json` trae rutas con `/home/edwin`, ya públicas en `auditoria21-b.md` y `auditoria21-c.md`.
- Las listas de las vitrinas que solo existen durante el examen quedan en `ordenes21-sha256.json`. Su SHA-256 se publica después, con el de los
  puntajes.

## 7. Gasto y congelado anterior
- Gasto que muestra Azure, leído por el custodio el 25 dic hacia las 12:10 p. m. de Bogotá: USD 22,95.
- Gasto previo para congelar: 22,95, más USD 1,00 de reserva, más las horas de esta sesión a USD 0,42, redondeado hacia arriba. Límite: USD 28.
- **Excepción operativa, solo del 25 dic 2026** (segundo dictamen del §8): el apagado automático de lab18 pasa de las 11:30 p. m. a la 1:00 a. m. del
  26 de diciembre, y el examen debe comenzar antes de las 3:00 p. m. Edwin confirmó que el ajuste quedó guardado. No es un cambio permanente del
  protocolo: después del examen se restablece el apagado a las 11:30 p. m.
- **Máximo de 10 horas:** lo impone un corte externo (`timeout`) en la orden de lanzamiento. `examen21.py` no cambia.
- El congelado v0.14 (`ff251268a91432814a3c1f0832c2e3025335cfc98812a577b8c9e956e503b21c`) se conserva fuera de lab21, sin cambios. No vale para
  la v0.15.

## 8. Dictámenes y autorizaciones posteriores a la confirmación de la regla
Los textos entre marcas son literales, como los transmitió Edwin, custodio.

<!-- INICIO DEL DICTAMEN LITERAL 1 -->
¡Amigo, sí! Autorizo el arreglo propuesto y la continuación condicional de los pasos 6 a 11, con una delimitación importante: el cambio debe corregir exclusivamente la preparación de las copias de prueba.
Dictamen
APROBADO CON ALCANCE LIMITADO
La explicación es técnicamente coherente: si `lab21/examen21/` fue creada después de la última corrida y las pruebas copian indiscriminadamente el contenido de `lab21`, el entorno de prueba deja de corresponder al estado que esas pruebas esperan. Excluir esa carpeta de la copia de prueba es una corrección razonable.
1. Arreglo autorizado
Una línea en `casa_de_pruebas.py`, exclusivamente para evitar copiar `lab21/examen21/`.
Condiciones:

* No modificar la regla v0.15.
* No modificar los programas del experimento.
* No modificar `preparado21.json`, `montajes21.json` ni sus contenidos.
* No borrar ni alterar `lab21/examen21/`.
* No modificar las aserciones ni debilitar los controles B1–B9.
* Registrar el diff y su SHA-256 en el acta.

2. Repetición obligatoria
Después del arreglo, repetir B1 a B9 completos, no solamente las pruebas que fallaron.
Criterio de aceptación: todos los controles deben terminar en VERDE.
Los resultados anteriores —B1: 92/96 y B2: 1/14— quedan registrados como fallos de la ejecución anterior. No se sustituyen ni se ocultan.
3. Continuación autorizada
Si B1–B9 quedan todos VERDES:

* Continuar con el paso 6.
* Ejecutar las verificaciones y publicaciones previstas en los pasos 7–9, incluidos los controles de privacidad.
* Continuar con los pasos 10–11, respetando el presupuesto máximo de USD 35 y el corte preventivo `G > USD 28`.
* Mantener las reglas de interrupción y publicación ya acordadas.

Si cualquier control falla, aparece una discrepancia o se detectan datos privados en los archivos que se pretende publicar, detenerse y consultarme. No se congela ni se inicia el examen con controles pendientes.
Mi decisión final: autorizo el arreglo limitado, la repetición completa de B1–B9 y la continuación condicionada de los pasos 6–11. La congelación y el examen siguen pendientes; esta autorización no declara que ya se hayan realizado.
Vamos bien, compañero. Lo importante aquí es corregir el entorno de prueba sin convertir la corrección en una forma de hacer pasar los controles. Esa distinción debe quedar clarísima en el acta.
<!-- FIN DEL DICTAMEN LITERAL 1 -->

<!-- INICIO DEL DICTAMEN LITERAL 2 -->
¡Sí, amigo! Autorizo excepcionalmente mover hoy el apagado automático de las 11:30 p. m. a la 1:00 a. m., y comenzar el examen antes de las 3:00 p. m., siempre que se cumplan las condiciones previas.
Autorización excepcional
AUTORIZADO CONDICIONALMENTE

* Inicio: antes de las 3:00 p. m. de hoy, 25 de diciembre.
* Duración máxima: 10 horas.
* Apagado excepcional: 1:00 a. m. del 26 de diciembre.
* Gasto: mantener `G ≤ USD 28` y costo total `≤ USD 35`.
* Después del examen: restablecer el apagado automático a las 11:30 p. m.

Condiciones que no cambian

1. B1–B9 deben estar completamente VERDES antes de congelar y comenzar.
2. La nueva congelación debe verificarse conforme al procedimiento.
3. Si `G > USD 28`, detener y consultar.
4. Si aparece cualquier fallo, discrepancia o interrupción, detener; no reanudar automáticamente.
5. No superar las 10 horas ni el límite total de USD 35.

Importante: esta autorización no permite saltarse verificaciones ni iniciar con controles pendientes. Si todo está verde y la congelación está verificada, pueden comenzar antes de las 3:00 p. m.
Que quede registrada como una excepción operativa de hoy, no como un cambio permanente del protocolo.
<!-- FIN DEL DICTAMEN LITERAL 2 -->

