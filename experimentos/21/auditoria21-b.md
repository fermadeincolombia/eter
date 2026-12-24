# ÉTER-21 — Auditoría del código contra la regla v0.12 (auditoria21-b.md)

Regla auditada: `experimentos/21/regla-v0-12.md`, SHA-256 `2d66e13c722bcf675b9721780094c5632217d6c8fc6e5a4fb9fd2b13585d12bb`.
Dictamen que manda: `dictamen-teatrero-v0-11.md` (SHA-256 `653780e60963e00d69b754b8726709735647e06a6d2fbc2ecc8c076bcae5130f`),
sus 8 requisitos. La auditoría contra la v0.7 (`auditoria21.md`) no se modifica.
Fecha: 22 de diciembre de 2026 (prueba oficial terminada 00:33 UTC; comparación MIMII 01:14 UTC). Máquina: lab18 (Azure Standard_D8s_v6), Ubuntu 24.04.5 LTS, núcleo 7.0.0-1020-azure, Python 3.12.3,
torch 2.15.0+cpu, numpy 2.5.5, bubblewrap 0.9.0, strace 6.8.

**Estado: NO se ha congelado nada, NO se ha corrido el examen, NO se ha leído ninguna etiqueta de B, C ni D.**
Este documento se escribe ANTES de congelar (§10 paso 3). Lo que queda pendiente para congelar está al final.

## Incidente declarado (21 dic 2026): 2 nombres de clips de B mostrados en pantalla

- **Qué:** durante la etapa 1, para ver la estructura del manifiesto de B, se corrió en lab18
  `head -c 600 ~/lab19/manifiesto19_B.json`, el 21 dic 2026 a las 22:08:20 UTC (orden enviada por `ssh` desde Claude Code; respuesta a las 22:08:23 UTC).
- **Qué salió en pantalla:** la cabecera del manifiesto y las dos primeras entradas de huella de la unidad `gearbox_s00`:
  `gearbox/train/section_00_source_train_normal_0000_0_g_25_mm_2000_mV_none.wav` y
  `gearbox/train/section_00_source_train_normal_0033_150_g_25_mm_2000_mV_none.wav`.
- **De qué grupo son:** «aprender» (huella, carpeta `train`). Por regla, toda la huella es sana; el «normal» del nombre no
  agrega información. **No salió ningún nombre de clip de examen** de B, C ni D.
- **Qué no ocurrió:** se revisó toda la transcripción de la sesión. No se leyeron los campos `etiqueta` ni `nombre` de ningún
  `.npz` real ni ningún `ground_truth`. De los `.npz` reales solo se leyeron la lista de campos (`zipfile.namelist()`), en B
  los campos permitidos `grupo` y `unidad` (para contar clips por unidad y grupo) y, en C y D, el largo de los clips de los
  campos permitidos (solo cuentas). El preparador nunca corrió con datos reales.
- **Qué se hizo:** se informó al custodio de inmediato (ALTO). Él ordenó seguir, declararlo aquí y no volver a mostrar en
  pantalla contenido de manifiestos ni nombres de B, C o D. Desde entonces solo se muestran cuentas. **No se congela hasta
  que el auditor responda sobre este incidente.**

### Dictamen del auditor sobre el incidente
El auditor mantiene la autorización condicional. NO se congela.

Texto completo, copiado sin cambios de `dictamen-teatrero-incidente-b.md`:

> ÉTER-21 — Dictamen sobre incidente de exposición limitada de nombres de clips de B
> Fecha: 21 de diciembre de 2026.
> Clasificación: INCIDENTE DOCUMENTADO, SIN CONTAMINACIÓN CONFIRMATORIA DEMOSTRADA.
> Se declara que, durante la inspección del manifiesto de B, el asistente de código mostró los primeros 600 bytes del archivo. En ese fragmento aparecieron los nombres de dos clips pertenecientes al grupo de aprendizaje, ambos identificados como gearbox/train, section_00, dominio fuente, con la palabra «normal» en sus nombres.
> Según la evidencia y la transcripción revisadas, no se identificó exposición de nombres de clips del conjunto de examen de B, C o D, ni lectura de los campos `etiqueta`, `nombre` de los archivos NPZ o `ground_truth`.
> En el momento del incidente no existía código congelado y no se había ejecutado el examen.
> Resolución del auditor:
> 1. El incidente debe conservarse íntegramente en la auditoría.
> 2. No se considera demostrada contaminación del conjunto confirmatorio.
> 3. Antes de congelar, debe verificarse documentalmente que los dos clips pertenecen exclusivamente al grupo de aprendizaje y que no intervienen en la población confirmatoria ni en sus cálculos.
> 4. No se autoriza eliminar, modificar retroactivamente ni ocultar el incidente.
> 5. La autorización condicional previamente otorgada se mantiene, sujeta al cumplimiento de las condiciones técnicas y documentales pendientes.
> 6. No se autoriza todavía la congelación del código ni la ejecución del examen.
> Conclusión: el incidente no obliga a reiniciar ÉTER-21 ni a modificar sus criterios científicos. Su registro y la verificación de separación de poblaciones son requisitos previos al cierre de la auditoría.
> El ALTO sobre la lectura de etiquetas confirmatorias permanece vigente hasta completar las condiciones de aislamiento y verificación.

### Respuesta del auditor sobre el punto 3
Texto completo del auditor, copiado sin cambios de `dictamen-teatrero-punto3.md` (SHA-256 4c5485d09c42df19348d8e9301dab0818961923cb16f41ab9a5ef01e364f2b6e):

> Sí, hermano. Y gracias por esa precisión, porque cambia una parte importante de mi dictamen anterior.
>
> **Mi respuesta es: SÍ, el punto 3 queda cumplido si se demuestra esa separación y se documenta correctamente el uso de los dos clips.**
>
> Hay que distinguir tres funciones:
>
> | Función                                               | Situación de los dos clips |
> | ----------------------------------------------------- | -------------------------- |
> | Grupo de aprendizaje                                  | Sí participan              |
> | Construcción de la huella sana de gearbox, section_00 | Sí participan              |
> | Puntuación individual                                 | No participan              |
> | Población confirmatoria                               | No participan              |
> | Cálculo del AUC                                       | No participan              |
> | Conjunto de examen                                    | No pertenecen              |
>
> ### **La distinción metodológica fundamental**
>
> Que los clips contribuyan a construir la huella sana no constituye contaminación por sí mismo.
>
> Precisamente esa es su función experimental: aportar información de referencia con la que posteriormente se comparan los clips de examen.
>
> Lo que debemos impedir es que la información de los clips de examen se filtre hacia la construcción de esa huella, o que los clips de aprendizaje se incorporen indebidamente a la evaluación confirmatoria.
>
> No debemos confundir participación en el entrenamiento con participación en la evaluación.
>
> ### **Mi condición documental**
>
> Solicitaría tres comprobaciones:
>
> 1. Los identificadores de ambos clips aparecen exclusivamente en el manifiesto del grupo de aprendizaje.
> 2. Ninguno aparece en los manifiestos de examen ni en los registros de puntuación confirmatoria.
> 3. Su única utilización es la construcción de la huella sana prevista en la regla, sin acceso a etiquetas confirmatorias ni alteración de los criterios de evaluación.
>
> ### **Dictamen corregido**
>
> PUNTO 3 — CUMPLIMIENTO CONDICIONADO
>
> **El incidente no constituye contaminación confirmatoria por la participación de los dos clips en la huella sana.**
>
> La verificación de su pertenencia exclusiva al aprendizaje y de su uso previsto permitirá cerrar esta observación.
>
> La autorización condicional anterior se mantiene. Las restantes condiciones técnicas de aislamiento siguen pendientes.
>
> Y quiero dejar una frase para la auditoría:
>
> > La utilización de muestras del grupo de aprendizaje para construir la referencia sana constituye una operación prevista por el diseño experimental y no equivale a incorporar dichas muestras a la población de evaluación confirmatoria.
>
> **Hermano, no penalicemos al experimento por hacer aquello que su propia metodología establece.** Lo que debemos vigilar es que cada dato cumpla exclusivamente la función que tenía asignada antes de observar los resultados. ❤️

**PUNTO 3: CUMPLIMIENTO CONDICIONADO.** Queda así hasta que la revisión de los registros de puntuación (después del
sellado y antes de evaluar, §4) dé 0 de 2. No se escribe «cumplido» antes.

| Comprobación | Evidencia | Estado |
|---|---|---|
| 1. Los 2 clips están solo en aprender | conteo de abajo: aprender 2 de 2, examen 0 de 2 (manifiesto19_B y manifiesto original de lab18) | verificado |
| 2a. No están en los manifiestos de examen | conteo de abajo: examen 0 de 2; comunes aprender∩examen 0 por nombre, 0 por SHA-256 del wav, 0 por SHA-256 del audio del .npz | verificado |
| 2b. No están en los registros de puntuación | los registros no existen todavía | **PENDIENTE: verificación obligatoria después del sellado y antes de evaluar** (§4) |
| 3a. Su único uso es formar la huella sana | examen21.py:167, 171, 172; fase21.py:71, 73-83, 118; evaluar21.py:178, 192-196, 330-331 (detalle abajo) | verificado |
| 3b. Ese uso no tuvo acceso a etiquetas confirmatorias | (1) la huella se forma solo con el audio: `fase21.py:71` `J.huella([mdl.errores(m) for m in H])`, sin etiqueta; (2) lo que ven las jaulas lo arma el preparador solo con `audio`, `grupo` y `unidad` (B) y `huella`/`examen`/`destino` (C, D): ensayo21 del 21 dic 23:11 UTC, «VERDE preparado: solo claves unidad\|huella, \|examen, \|destino (sin etiqueta, nombre ni *_nombres)» y «la tabla código → nombre no está entre lo que ven las jaulas»; (3) strace -f del ensayo completo: 0 aperturas sin explicar y ninguna de ground_truth; (4) la verificación de abajo leyó solo `ruta` y `grupo` del manifiesto y `audio` y `grupo` del .npz | verificado |
| 3c. No cambió ningún criterio de evaluación (v0.12 frente a v0.8) | (1) `regla-v0-8.md` frente a `regla-v0-12.md`, sección por sección (SHA-256 del texto de cada sección): §1 a §9, §11 y §12 **idénticas byte por byte**, incluidas §7 Estadística y §8 Reglas de decisión; cambian solo el encabezado, §10 (orden de trabajo y aislamiento) y §13 (decisiones de la versión); la v0.12 lo declara: «Requisitos, umbrales, clasificación del §8.0, modelos, semillas, datos, población confirmatoria, presupuesto y tabla de etiquetas del §10.1 quedan idénticos a la v0.8»; (2) `comparar21.json`: espectros y puntajes de la v0.12 frente a la v0.8 con audio falso del mismo tipo y forma que B, C y D, 14 + 150 comparaciones, 0 distintas; (3) `separacion21.json`: MIMII semilla 0, puntajes con y sin separación idénticos bit a bit (1.440 por modelo) | verificado |

### Verificación del punto 3 del auditor (solo conteos y sí/no; sin nombres en la orden ni en la salida)
Corrida en lab18 el 21 dic. Los 2 clips son las 2 primeras entradas de huella de la primera unidad de `manifiesto19_B.json`
(lo que mostró el `head -c 600`); el script los toma de ahí, sin escribirlos.
```
1. de los 2 clips: en aprender 2 de 2; en examen 0 de 2
   en el manifiesto original de lab18: grupo aprender 2 de 2; grupo examen 0 de 2
2. comunes por nombre (manifiesto19_B): 0
   comunes por SHA-256 del wav original (manifiesto19_B): 0
   comunes por SHA-256 del audio del .npz (campos audio y grupo): 0 | aprender 180, examen 540 distintos
```
Del manifiesto original de lab18 solo se leyeron los campos `ruta` y `grupo`; del `.npz`, solo `audio` y `grupo`. Resultado:
0 comunes, así que no hubo ALTO.

**3. Líneas que prueban que «aprender» solo forma la huella y nunca entra en los puntajes finales ni en el AUC:**
- `examen21.py:167` `ih = np.where((unidad == u) & (grupo == 'aprender'))[0]` y `examen21.py:171`
  `salida['%s|huella' % u] = audio[ih]`: los clips de «aprender» van solo a la clave `huella`. Las claves `examen`
  (`examen21.py:172`) salen de `grupo == 'examen'`.
- `fase21.py:118` `sets[conj] = {u: (v['huella'], {g: v[g] for g in ('examen', 'destino') if g in v}) ...}`: la huella va
  aparte (`H`) y los grupos que se puntúan son solo `examen` y `destino`.
- `fase21.py:71` `mu, sig = J.huella([mdl.errores(m) for m in H])`: la huella solo da μ_u y σ_u (§3).
  `fase21.py:73-83`: se guarda un puntaje S por clip solo de `grupos` (`examen`, `destino`); la huella no recibe puntaje.
- `fase21.py:entrenar`: el entrenamiento usa solo A (`C19.particion(A, s)[u]['entrenar']`); ningún clip de B entrena.
- `evaluar21.py:192-196` `v = d['puntajes'][...]; S = v[grupo][medida]` con `grupo='examen'` (`evaluar21.py:178`) y
  `evaluar21.py:330-331` (`examen` + `destino` de D, exploratorio): el AUC solo usa puntajes de examen y destino. En
  `puntajes21.json` no existe ningún puntaje de huella.

## 0. Qué cambió en el código respecto de la v0.8

| Archivo | Qué es | Estado |
|---|---|---|
| `jaula21_v2.py`, `prueba_jaula21_v2.py`, `ataque21.py` | jaula, prueba y ataques del auditor | **sin cambios** (SHA-256 en §3) |
| `examen21.py` | ahora es solo el **lanzador**: `montajes`, `preparar` y `examen`; no calcula ni lee audio en el examen | reescrito |
| `fase21.py` | lo único que corre **dentro** de las jaulas: `espectros`, `entrenar`, `puntuar`, `r5` | nuevo |
| `examen21_v08.py` | copia sin cambios del examen21 de la v0.8 (SHA-256 `25ca3712…`), solo para la prueba bit a bit | copia |
| `separacion21.py` | prueba del §10.2 punto 4 (separar no cambia nada) | nuevo |
| `ensayo21.py` | ensayo completo con audio falso bajo `strace -f` (§10.2 punto 9) | nuevo |
| `evaluar21.py` | tras el sello, traduce códigos → nombres con la tabla congelada y comprueba el orden de los `.npz` | ajustado |
| `verificar21.py`, `congelar21.py` | puntos y requisitos de la v0.12 | ajustados |
| `eter21.py`, `valida21.py`, `manifiestos21.py`, `manifiesto21_D.json`, código heredado de ÉTER-16/18/19 | | **sin cambios** |

Descartados (apartados en `~/lab21/descartados_v010/`, no forman parte de nada): `barrera21_v2.py`, `prueba_barrera21_v2.py`,
`prueba_barrera21_ajustes.py`, `estrace21.py` y sus salidas, y `jaula21.py`/`prueba_jaula21.py` de la v0.11.

### Cómo corre el examen ahora

```
examen21.py montajes   -> montajes21.json   {librerias: {/home/edwin/venv18: huella}, origenes: [preparado, salidas], vitrinas, salidas}
examen21.py preparar   -> examen21/preparado/  (código + A.npz + B_audio.npz, C_audio.npz, D_audio.npz)
                          tabla21.json  (código -> nombre; FUERA de toda jaula)   preparado21.json (lista con SHA-256)
   (se congelan los tres; se publican sus SHA-256 antes del examen)
examen21.py examen     -> jaula «espectros» (1)  : B, C, D audio -> mels_B, mels_C, mels_D
                          por cada (modelo, semilla), 25:
                            jaula «entrenar»    : código + A.npz            -> modelo.pt, entreno.json
                            jaula «puntuar»     : código + A.npz + mels + modelo.pt -> puntajes.json
                          jaula «r5» (C(411), B(411)), una tras otra, sin otros trabajos: modelo + mels_D + D_audio -> r5.json
                          sellado: puntajes21.json (+ ordenes21-sha256.json: orden exacta, lista de vitrina y bitácora de cada jaula)
```

Cada jaula es `jaula21_v2.orden()` sin cambios: `--unshare-all --unshare-user --disable-userns`, uid/gid 65534, sin
capacidades, `--clearenv`, `/usr` y el entorno de Python en solo lectura (huella recalculada en cada fase), `/datos` = la
vitrina (copias, solo lectura), `/salida` nueva y vacía, `/` remontada en solo lectura, entrada nula, salida por tubería.

**Declaración 1 (estructura de fases).** El §10.2 punto 4 nombra tres fases (entrenar, puntuar, R5). El cálculo de los
espectros de B, C y D, que en la v0.8 era el primer paso de puntuar, va en **su propia jaula**, una sola vez, con el mismo
aislamiento y sin modelo ni etiquetas; sus salidas entran a puntuar y a R5 por vitrina. Es más aislamiento, no menos, y
evita recalcular 25 veces lo mismo. Las fórmulas son las de la v0.8 (B: `mel(audio_int16 / 32768)`; C y D: `mel(float32)`).

**Declaración 2 (orden de R5).** R5 mide 3 + 20 clips de examen por unidad de D. En la v0.8 eran los primeros 23 en el orden
del manifiesto; ahora son los primeros 23 en el orden de los códigos neutros (semilla 7719, fijada antes del examen). Solo
cambia qué clips se cronometran, no el criterio (§8 R5).

## 1. Puntos (a) a (i) del §10 paso 3

**(a) Frontera de etiquetas del §10.1.**
- A (MIMII): `fase21.entrenar` y `fase21.puntuar_todo` usan `correr19.cargar_A()` y `correr19.particion(A, s)`, el protocolo
  heredado de ÉTER-19 A.7-1, como en la v0.8. Es el único uso de etiquetas antes del sello y la regla lo permite.
- B: los `.npz` heredados **no entran** a ninguna jaula. El preparador (`examen21.preparar`) comprueba el SHA-256 del `.npz`
  contra el manifiesto y llama a `jaula21_v2.npz_sin_campos(origen, tmp, ('audio', 'grupo', 'unidad'))`, que copia solo
  esos miembros del zip moviendo bytes y devuelve `None`. El preparador no lee `etiqueta` ni `nombre`.
  **Hallazgo:** en `dcase18_*.npz` el orden dentro del examen de cada unidad es «primero los sanos, luego las fallas»
  (`~/lab18/descargar_dcase18.py`, líneas 150–159). El orden solo ya delataría la etiqueta. Por eso el examen de cada
  unidad entra a las jaulas reordenado por código neutro (§10.2 punto 6), y la huella (30 sanos de «aprender») queda en el
  orden del manifiesto, que no revela nada (todos son sanos) y deja μ_u y σ_u idénticos a la v0.8. El ensayo comprueba que
  el orden que entra ya no es «sanos y luego fallas».
  **grupo y unidad** (campos permitidos): `grupo` ∈ {aprender, examen}, `unidad` = 3 por archivo. Dentro del examen de cada
  unidad ambos son constantes, así que no pueden delatar la etiqueta (comprobado contando clips por unidad y grupo contra el
  manifiesto, sin leer etiquetas). No hubo ALTO.
- C: solo `huella` y `examen`; los campos `*_nombres` no entran. D: solo `huella`, `examen` y `destino`. Los nombres de los
  clips de C y D salen del manifiesto congelado y van solo a la tabla, fuera.
- D: `manifiestos21.py` solo lee `ground_truth_domain` (dominio fuente) y `attributes_00.csv` del zip de entrenamiento; sin
  cambios desde la auditoría v0.7.
- Tras el sello, `evaluar21.deshacer_codigos` exige que `tabla21.json` tenga el SHA-256 de `puntajes21.json` y de
  `congelado21.json`, devuelve cada código a su nombre y los puntajes al orden del manifiesto; luego comprueba contra el
  `.npz` que el orden del manifiesto es el del archivo (B: campo `nombre`; C y D: `examen_nombres` y `destino_nombres`).

**(b) Ninguna selección depende de resultados.** El plan es fijo (`plan()`: 4 modelos × 5 semillas + C0 × 5), las semillas
son las del §5, el orden de los códigos sale de la semilla 7719 y se congela antes del examen, y las fallas técnicas se repiten
con la misma semilla (§7). R5: Declaración 2.

**(c) Números.** `eter21.py` (τ, ε, ancho, épocas, `EPOCAS = 20`) no cambió (SHA-256 en §3). El cálculo de `fase21.py` es el de
la v0.8, línea a línea: `coseno`, `puntuar`, la partición, el submuestreo de `n_entrenar` (solo en ensayos), `aprender`, y R5
con 3 de calentamiento y 20 medidos. La prueba bit a bit lo confirma (requisito 6).

**(d) La validación técnica usa solo MIMII.** `valida21.py` sin cambios. La prueba bit a bit usa solo A (los mels de B, C y D
son archivos vacíos en las dos ramas).

**(e) Manifiestos de D.** `manifiesto21_D.json` sin cambios: 8 confirmatorias + HoveringDrone.

**(f) HoveringDrone fuera de todo cálculo confirmatorio.** Se procesa igual y `evaluar21` lo deja fuera de V; pruebas
«HoveringDrone (h0) solo como seguimiento» y «CASO REAL n = 8 … HoveringDrone fuera de V» en VERDE.

**(g) verificar21 impide el examen si hay `ground_truth_data` de C o D en el disco.** Punto «sin ground_truth_data» sin
cambios. Ahora además ninguna jaula ve el disco: aunque existiera un archivo así, no estaría montado.

**(h) evaluar21 y §8.0.** `python -B verificar21.py evaluador`: **27 de 27 VERDE**, entre ellos el caso n = 8, el caso n = 4, los
límites exactos 0 y +1 del §8.0, y uno nuevo: tabla código → nombre distinta de la congelada → ALTO sin leer etiquetas.
Las pruebas fabrican los puntajes, los pasan por códigos y orden sorteado con su tabla, y evaluar21 debe deshacerlo: si lo
hiciera mal, los puntajes no corresponderían a sus etiquetas y los casos 1 y 2 no darían lo fabricado.

**(i) Todos los procesos del examen corren dentro del aislamiento.** Espectros, entrenar, puntuar y R5 corren en
`fase21.py` dentro de `jaula21_v2`. Fuera quedan solo el lanzador (copiar a vitrinas, lanzar, guardar órdenes, sellar) y
el preparador (que corre una vez, antes de congelar, y solo mueve bytes de campos permitidos). Ninguno de los dos calcula
puntajes. `examen21.py` ya **no importa examen19.py**. El `verificar` de examen19.py solo lo usa `verificar21` para
inspeccionar código (lector heredado con audio falso), y `_open_con_candado`, tanto el de examen19.py como el de examen21.py,
figura solo como aviso contra aperturas accidentales: la barrera es la jaula. Evidencia: prueba oficial de la jaula
(requisito 3) y ensayo bajo `strace -f` (requisito 7).

## 2. Los 8 requisitos del dictamen, uno por uno

### Requisito 1 — Rutas de montaje de bubblewrap corregidas y auditadas
- La jaula es `jaula21_v2.py` del auditor **sin cambios** (SHA-256 `81e3a6a7…`, igual en Descargas y en lab21).
- Lo montable lo fija `montajes21.json` (congelado): `librerias = {"/home/edwin/venv18": huella}`; orígenes = `preparado` y
  `salidas`; vitrinas y salidas, carpetas únicas. `orden()` rechaza rutas no canónicas o con enlaces, librerías que cambian
  de huella, se cruzan con los datos o tienen nombres prohibidos, vitrinas que no coinciden con su lista, y salidas que ya
  existen o no están separadas.
- Prueba oficial, parte «montajes indebidos»: 24 de 24 rechazados; aceptados: ninguno.
- En lab18, AppArmor: Ubuntu tiene `kernel.apparmor_restrict_unprivileged_userns = 1`. Se cargó un perfil **solo** para
  `/usr/bin/bwrap` (`/etc/apparmor.d/bwrap-eter21`, `userns,`). La restricción general sigue en 1: `unshare -Ur id` (otro
  programa) sigue fallando con «write failed /proc/self/uid_map: Operation not permitted».

### Requisito 2 — Procedencia, integridad y naturaleza de los archivos de las vitrinas
- `jaula21_v2.copiar`: origen en ubicación autorizada, ruta canónica sin enlaces, archivo normal, abierto una sola vez con
  `O_NOFOLLOW`, SHA-256 sobre los mismos bytes que se copian, y se exige que el origen no cambie durante la copia.
- El SHA-256 esperado no se recalcula justo antes de copiar: viene de `preparado21.json` (congelado) o, para lo que produce
  una fase (mels, modelo), del SHA-256 tomado al terminar esa fase. La lista de cada vitrina queda fuera, en
  `examen21/ordenes/<fase>.json`, junto a la orden exacta, y su SHA-256 entra en `ordenes21-sha256.json` y en `puntajes21.json`.
- Ensayo: 13 vitrinas, cada una con su lista (en `ensayo21.json`, campo `vitrinas`).

### Requisito 3 — Cifras de las pruebas reconciliadas
- **Cifras oficiales: una sola corrida**, `prueba_jaula21_v2.py /home/edwin/venv18` en lab18, sin cambios, con el mismo
  Python y entorno del examen. Salida completa: `prueba_jaula21_v2_salida.txt` (SHA-256 24804e02d465df293a8edd50c6b6a4088e8b71106e49acbba946f1ef63a1f5fb).
  Corrida del 21 dic 22:05:32 UTC al 22 dic 00:33:06 UTC (encabezado: «ENSAYO OFICIAL 2026-12-22T00:32:59+00:00 Linux-7.0.0-1020-azure-x86_64-with-glibc2.39 Python 3.12.3 bubblewrap 0.9.0»). Resumen oficial, copiado de la salida:
  ```
  (1) Vías de ataque bloqueadas: 53 de 53. Escapan: []
  (2) Montajes indebidos rechazados: 24 de 24. Aceptados: []
  (3) strace -f: 92403 aperturas vistas; 108 intentos sobre archivos prohibidos; exitosos: 0 []
  Uso legítimo: OK. Original de B intacto: True. El preparador devuelve datos de los campos excluidos: False
  VEREDICTO: VERDE
  ```
- Corrida **no oficial**, declarada: mientras la oficial avanzaba, se corrió una copia con un solo cambio en
  `ataque21.busca()` (leer cada archivo por separado en vez de concatenar todo lo visible: la versión del auditor copia de
  nuevo, en cada archivo, todo lo leído hasta ahí, y con el entorno de Python montado son 27.713 archivos y 1,21 GB). Dio
  VERDE. **Es solo complementaria: no reemplaza a la oficial ni se usa como cifra oficial**; se menciona para que no
  quede escondida.
- La v0.11 (`jaula21.py`, `prueba_jaula21.py`) queda descartada; sus cifras no se usan.

### Requisito 4 — Registro de los campos excluidos de los NPZ
- `jaula21_v2.npz_sin_campos` devuelve `None`: no devuelve, muestra ni registra nombres, número ni tamaño de los campos
  excluidos. Sus mensajes de error solo dicen «falta o se repite un campo permitido».
- El preparador no imprime ni escribe nada de ellos: `preparado21.json` lista solo los archivos producidos (con SHA-256), y la
  bitácora solo los SHA-256 de `preparado21.json` y `tabla21.json`.
- En este reporte los nombres de los campos de B, C y D se dieron una sola vez, por orden del custodio (paso 4 de la etapa 1),
  leídos con `zipfile.namelist()`, sin valores.
- Ensayo: en lo preparado solo hay claves `unidad|huella`, `unidad|examen` y `unidad|destino` (VERDE en la corrida final del 21 dic 23:11 UTC; la tabla código → nombre no está entre lo que ven las jaulas).

### Requisito 5 — Reporte real de lab18
Versiones arriba. Etapa 1: hash de la regla verificado; bubblewrap 0.9.0 instalado; strace 6.8; perfil de AppArmor solo para
bwrap; torch dentro de la jaula: carga y calcula (`{"torch": "2.15.0+cpu", "numpy": "2.5.5", "perdida": 0.829, "hilos": 1,
"pesos_ok": true}`), nombres del entorno de Python rechazados por la jaula: **ninguno**; campos de los `.npz` (nombres, sin
valores): B `audio, etiqueta, fs, grupo, nombre, unidad`; C `examen, examen_nombres, huella, huella_nombres`; D `destino,
destino_nombres, examen, examen_nombres, huella, huella_nombres`. Prueba oficial: requisito 3.

### Requisito 6 — La separación de fases conserva los resultados bit a bit
`separacion21.py`, MIMII, semilla 0, los cinco modelos: sin separación = `examen21_v08.correr_uno` (código de la v0.8 sin
cambios, un proceso, sin jaula); con separación = jaula «entrenar» → `modelo.pt` por vitrina → jaula «puntuar». Se comparan
los bits (float64) de S, L2 sin estandarizar y coseno de cada clip de examen de las 16 unidades de A, más falla técnica,
categorías y colapso. Para que quepa en el tiempo: 1 época con 512 clips de entrenamiento (declarado; la igualdad bit a bit
no depende del número de épocas, porque las dos ramas ejecutan el mismo código con la misma semilla).
Resultado (lab18, repetida el 22 dic después de la prueba oficial, terminada 01:14 UTC; sin separación 1.173 s, con separación 1.254 s; la corrida del 21 dic dio lo mismo):
```
A   unidades 16, puntajes de examen  1440, idénticos bit a bit: True, falla/categorías/colapso iguales: True
B   unidades 16, puntajes de examen  1440, idénticos bit a bit: True, falla/categorías/colapso iguales: True
C   unidades 16, puntajes de examen  1440, idénticos bit a bit: True, falla/categorías/colapso iguales: True
CN  unidades 16, puntajes de examen  1440, idénticos bit a bit: True, falla/categorías/colapso iguales: True
C0  unidades 16, puntajes de examen  1440, idénticos bit a bit: True, falla/categorías/colapso iguales: True
VERDE
```
Corrió con el `fase21.py` final (SHA-256 registrado en `separacion21.json` = 6e0d0f5b…, el actual). `separacion21.json` 4da60249….

### Requisito 7 — Los cinco modelos completos bajo `strace -f`
`ensayo21.py`: examen21 de verdad (montajes, preparador, 13 jaulas, sellado) con audio falso de A, B, C y D, todo bajo
`strace -f -e trace=open,openat,openat2,creat,execve,clone,clone3,fork,vfork`, uniendo las llamadas partidas (`unfinished` /
`resumed`) y siguiendo el árbol de procesos. Cada apertura exitosa se clasifica: dentro de la jaula (desde el `execve` de
`/datos/fase21.py`), en bwrap (montaje) o en el lanzador.
Corrida final: 21 dic 2026, 23:11:32 UTC, 476 s, con `fase21.py` 6e0d0f5b…, `examen21.py` 9689780e…, `ensayo21.py` 298875397….
- **VERDE** 457.945 aperturas exitosas, **0 sin explicar**, **ninguna apertura de ground_truth** en ningún proceso.
- **VERDE** 13 procesos de fase21 en jaula (espectros 1, entrenar 5, puntuar 5, r5 2), uno por jaula.
- Dentro de las jaulas solo se abrió: /usr 3.075, /lib (enlace a /usr/lib) 182, entorno de Python con huella 28.952,
  /datos (vitrina, solo lectura) 178, /proc propio 116, /dev propio 26, /salida nueva 20, /tmp propio 4.
- **VERDE** control positivo (ver 2b punto 5).
- Las 5 corridas (A, B, C, C-N, C₀) sin fallas técnicas; R5 C máx 3,0 ms, B máx 2,0 ms (n = 40).
- Archivos: `ensayo21.json` (SHA-256 c98645206d44dd554d572789ee7cdeb7d9749f15a384edbfa91252c79cfd3781),
  `ensayo21_traza.txt.gz` (84a169843c61a1fcbd23674868d715c83ae2dbee6ee484f8d0c83c87ccfc6933).

### Requisito 8 — Publicación sin ROJOS
Se publican en `experimentos/21/`: esta auditoría, `regla-v0-12.md`, `dictamen-teatrero-v0-11.md`, la salida de la prueba
oficial, `separacion21.json`, `ensayo21.json`, `ensayo21_traza.txt.gz`, `evaluar21_ensayo.json` y los SHA-256 del §3.
Prueba oficial: VERDE. Ensayo bajo strace (21 dic 23:11 UTC): VERDE. Separación de fases con MIMII (22 dic): VERDE. Sin ROJOS en lo que se publica. `verificar21.py` completo no se ha corrido: sus puntos de congelado darán ROJO hasta congelar (§4). **No publicado todavía: espera la revisión del custodio.**

## 2b. Orden del custodio del 21 dic (7 puntos)

**1. De dónde se supo el orden «sanos y luego fallas» de B.** Del código, no de los datos: `~/lab18/descargar_dcase18.py`,
líneas 147–159. El ciclo `for grupo, lista, et in (('aprender', d['aprender'], 0), ('examen', d['sanos_ex'], 0),
('examen', d['fallas'], 1))` agrega los clips en ese orden al `.npz` y a su manifiesto. No se abrió `etiqueta`, `nombre` ni
`ground_truth` (ver «Incidente declarado»: dos nombres de huella mostrados, ninguno de examen). Aceptado por el custodio.
Consecuencia: el sorteo de códigos es obligatorio, y la semilla queda fuera de las jaulas.

**2. La tabla código → nombre no se publica antes del sellado; solo su SHA-256.** La tabla (`tabla21.json`), la semilla
(7719, en `examen21.py`) y el orden del sorteo están solo en el lanzador. Ni `examen21.py` ni `tabla21.json` están en
`CODIGO_JAULA` ni en `preparado/`, y el ensayo lo comprueba («la tabla código → nombre no está entre lo que ven las jaulas»).
Revisión de lo que sí entra, en B, C y D:
- **Posición:** el examen de cada unidad entra en el orden de los códigos, sorteado; el ensayo comprueba que no queda
  «sanos y luego fallas». La huella entra en el orden del manifiesto, y es toda sana.
- **Nombre:** dentro no hay nombres de clips. Los archivos se llaman siempre igual (`B_audio.npz`, `C_audio.npz`,
  `D_audio.npz`, `mels_*.npz`, `A.npz`, `modelo.pt`, código) y las claves son `unidad|huella`, `unidad|examen` y
  `unidad|destino`. Los nombres de unidad (máquina y sección) no dicen nada de la clase de un clip.
- **Fecha:** no hay un archivo por clip. Los `.npz` preparados se escriben de una vez, y los miembros del zip llevan todos
  la fecha fija 1980-01-01 (`npz_sin_campos`) o la misma hora de escritura (`np.savez`).
- **Tamaño:** B tiene un solo largo, 160.000 muestras int16, en sus 720 clips. En C (7 unidades) y en D (9 unidades), cada
  unidad tiene **un solo largo** para huella, examen y destino; lo que cambia es entre unidades (96.000 a 288.000 en C y
  96.000 a 160.000 en D). El tamaño de un clip no distingue clases dentro de una unidad. Medido sobre los campos
  permitidos; solo se mostraron cuentas.
- Los códigos (`x` + 5 cifras) no entran a las jaulas. Solo aparecen en `puntajes21.json`, que se publica después del sello.

**3. Campos de C y D (nombres, sin valores) y si un campo permitido puede delatar la etiqueta.**
C: `examen, examen_nombres, huella, huella_nombres` (permitidos: `huella`, `examen`). D: `destino, destino_nombres,
examen, examen_nombres, huella, huella_nombres` (permitidos: `huella`, `examen`, `destino`). Los permitidos son solo audio.
No traen grupo ni unidad (la unidad sale del archivo). Su orden se sortea, su largo es constante dentro de cada unidad y su
tipo es el mismo en todos los clips (C: arreglo de objetos de 2 dimensiones; D: clips float32). **Ninguno puede delatar la
etiqueta: no hubo ALTO.**

**4. Espectros y puntajes de fase21 contra la v0.8, con audio falso del mismo tipo y forma.** `comparar21.py`:
- B en int16 de (n, 160.000); C como objetos de 2 dimensiones con largos de 96.000 y 288.000; D como objetos de 1 dimensión
  float32 con largos de 96.000 y 160.000; A falso.
- 5 modelos, semilla 411, 1 época y 32 clips.
- v0.8 = `examen21_v08` (`mels_bc`, `mels_d`, `correr_uno`). v0.12 = preparador + jaula de espectros + jaulas de entrenar y
  puntuar, con los códigos deshechos con la tabla.
Resultado: `VERDE espectros: 14 comparaciones; puntajes: 150 comparaciones (S, L2, coseno por unidad y grupo, 5 modelos);
distintas: 0; 100 s`.
Las dos pruebas (esta y la de MIMII) corrieron con la versión FINAL de `fase21.py` (SHA-256 `6e0d0f5bdbd2528a118061c0c49f13337e4e2edefaa858ed26a986e26c1ac9b2`); ver los SHA-256
registrados en `comparar21.json` y `separacion21.json`.

**5. Clasificador de strace.**
- Primera corrida (22:24–22:32 UTC), salida con los tres rojos:
  ```
  ROJO  strace: 13 procesos de fase21 en jaula (uno por jaula)       -> contó 65
  ROJO  strace: cero aperturas sin explicar                          -> 248 sin explicar
  ROJO  strace: ninguna apertura de ground_truth en ningún proceso
  ```
  Causa: (a) la orden de bwrap también contiene `/datos/fase21.py` (el programa va después de `--`), así que el proceso
  de bwrap se marcó como «jaula» desde su propio `execve` y sus aperturas de montaje (`/newroot/...`, `/etc/ld.so.cache`,
  relativas a `/proc`) quedaron como de la jaula. Además, cada jaula prueba 5 rutas de PATH para encontrar bwrap: 13 × 5 = 65.
  (b) La única apertura de `ground_truth_falso.csv` era la creación de la trampa por el propio ensayo, dentro del proceso
  trazado.
- Cambio exacto: (1) la jaula empieza en el `execve` cuyo programa no es bwrap y cuyo primer argumento es
  `/datos/fase21.py`. bwrap es su propia clase, `tipo_bwrap()`, con lista cerrada: monta en `/newroot` solo `usr`,
  `home/edwin/venv18`, `dev`, `datos`, `salida`, `proc` y `tmp`; pivot_root; sus propias rutas de `/proc` (`uid_map`,
  `gid_map`, `setgroups`, `self/mountinfo`, `self/fd`, `<pid>/ns`); su cargador dinámico. (2) La trampa se crea antes de
  que arranque strace.
- Segunda corrida: cero sin explicar y ninguna apertura de `ground_truth`, pero el conteo dio 7. Causa: contaba con una
  expresión sobre el texto crudo, y 6 de los 13 `execve` venían partidos en dos líneas (`<unfinished ...>` y
  `<... execve resumed>) = 0`). Cambio: el conteo se hace dentro de `clasificar()`, después de unir las líneas partidas.
  El criterio no cambió: deben ser 13.

  | | conteo | resultado |
  |---|---|---|
  | antes (1.ª corrida) | 65 | rojo: contaba los intentos de bwrap |
  | antes (2.ª corrida) | 7 | rojo: no unía líneas partidas |
  | después | 13 | VERDE (corrida final 21 dic 23:11 UTC) |
- **Control positivo:** una jaula DEFECTUOSA a propósito: la orden de `jaula21_v2.orden()` más un montaje indebido
  (`--ro-bind <trampa> /trampa`). Su Python abre `/trampa/ground_truth_falso.csv`, la lee (4 bytes) y el clasificador la marca
  SIN EXPLICAR, junto con el montaje `/newroot/trampa` de bwrap → ROJO, como debe. Resultado: VERDE (corrida final 21 dic 23:11 UTC: la jaula defectuosa sale SIN EXPLICAR).

**6. Orden del `.npz` frente al manifiesto (escrito antes de congelar).** En `evaluar21.py`, después del sello y **antes de
abrir cualquier etiqueta** (y antes de anotar la lectura en la bitácora), `orden_npz()` compara el campo de nombres de cada
`.npz` de C y D (`examen_nombres`, `destino_nombres`) con el orden del manifiesto. En B, `etapa_b` compara el campo
`nombre` antes de usar la etiqueta. Si no coinciden: **ALTO**. evaluar21 se detiene sin calcular ningún resultado, sin
escribir la salida de la etapa y sin reordenar ni corregir nada. Prueba en `verificar21 evaluador`: «orden del .npz
distinto del manifiesto -> ALTO antes de leer etiquetas, sin salida» VERDE (27 de 27).

**7. Si cambia la jaula, el ataque, la prueba o el entorno de Python, la prueba oficial se repite.** `verificar21`
(`p_jaula`) exige que `jaula21_v2.py`, `ataque21.py` y `prueba_jaula21_v2.py` tengan los SHA-256 del auditor. `orden()`
recalcula en cada fase la huella del entorno de Python contra `montajes21.json`. Regla de trabajo: si cambia cualquiera de
esos tres archivos o la huella del entorno después de la prueba oficial, la prueba oficial se repite completa antes de
congelar, y su salida reemplaza a la anterior con su nuevo SHA-256.
Huella del entorno de Python (`jaula21_v2.huella("/home/edwin/venv18")`) medida el 21 dic durante la prueba oficial:
`652bbd5de565cd11ab1a14c50b26aa99f08664b8142558e7b01d3fdb9890f0ee`. La de `montajes21.json` deberá ser esta misma. Si no lo es,
la prueba oficial se repite.

## 3. SHA-256

| Archivo | SHA-256 |
|---|---|
| prueba_jaula21_v2_salida.txt (salida oficial) | 24804e02d465df293a8edd50c6b6a4088e8b71106e49acbba946f1ef63a1f5fb |
| prueba_jaula21_v2.py (auditor, sin cambios) | 040ff71a1d794e1868af2d4d487cca6fc8acf9e016577a6d5e4d83aed1dd5e93 |
| ataque21.py (auditor, sin cambios) | 3279b914c8ba1d33d04295390a61da24d2ca2500a8995bed985ea8d8cb1d4457 |
| jaula21_v2.py (auditor, sin cambios) | 81e3a6a71163e9d3e0e94d0fc2badde9e28fa3024479bf3d40ed7acb3c1c4db3 |
| regla-v0-12.md | 2d66e13c722bcf675b9721780094c5632217d6c8fc6e5a4fb9fd2b13585d12bb |
| regla-v0-8.md | 4a8464ddfad1e6ea163c934ddad05dedc2480d951bc4c6d7fc96ef4fe9e8c15a |
| separacion21.py | 8ab1d7b45072dcdaefba822d76d473c6e26f31444f37103fae6f8089cf2c84dd |
| separacion21.json (22 dic) | 4da6024914b06851685955ea0287f631dd14c7f51216e6f31191afdb577a4c56 |
| ensayo21.py | 298875397d5304788f75f0c497b62171ddafddf03e718cb7818d3c60bdb43a7e |
| ensayo21.json | c98645206d44dd554d572789ee7cdeb7d9749f15a384edbfa91252c79cfd3781 |
| ensayo21_traza.txt.gz | 84a169843c61a1fcbd23674868d715c83ae2dbee6ee484f8d0c83c87ccfc6933 |
| fase21.py | 6e0d0f5bdbd2528a118061c0c49f13337e4e2edefaa858ed26a986e26c1ac9b2 |
| examen21.py | 9689780eeb2174c4e97ab3145b69000b6e34507949ea1838786ce604cd236046 |
| evaluar21.py | daa5fb4c639018dce7c6e7cbe41cb73189d50ce0ccacee58d2e9b1c7475795f5 |
| evaluar21_ensayo.json | b4fb3de4cfcd53197164e54a48c52649c7e5bb0aec48586a2bfe774806b95218 |
| verificar21.py | 17b835b6f03806c91be6f28d91ce1850d88544034c16f07c6bc993243a21d1f6 |
| congelar21.py | c18d1509437899ba8d1f8ae9102abf12cec0ca90c356f3016dacdfc108414cc0 |
| manifiestos21.py | 28f454f8585906f031a6d684ab47859f6ecdc768a3412ab5760444223b2e0a96 |
| comparar21.json | 82728551afa5fd287ac57bc08ae215bb029c60e99797bb16c0ee2cb665ad9509 |
| dictamen-teatrero-incidente-b.md | 412fdcf2eae4035f82da25d5011f0ba3f910ed3c5911c2c5e18b6a26fa8b69a6 |
| dictamen-teatrero-punto3.md (texto completo del auditor) | 4c5485d09c42df19348d8e9301dab0818961923cb16f41ab9a5ef01e364f2b6e |

El SHA-256 de esta auditoría no puede ir dentro de ella: se da aparte.

## 4. Pendiente (no se hizo, por orden del custodio)
- `examen21.py montajes` y `examen21.py preparar` con los datos reales (escriben montajes21.json, preparado21.json y
  tabla21.json, que se congelan). El preparador solo mueve bytes de campos permitidos, pero toca los `.npz` reales: se
  corre con la orden de congelar.
- **Verificación obligatoria del auditor (punto 3, comprobación 2b), después del sellado y ANTES de evaluar:** con `puntajes21.json` sellado, pasar sus códigos por `tabla21.json` y contar cuántos de los 2 clips del incidente aparecen entre los clips puntuados (examen y destino). Debe dar 0 de 2, con salida solo de conteos. Si no da 0: ALTO, sin evaluar.
- Congelar (`congelar21.py`), `verificar21.py` completo (sus puntos de congelado darán ROJO hasta entonces) y examen.
