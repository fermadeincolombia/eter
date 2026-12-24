# ÉTER-21 — Auditoría contra la regla v0.14 (auditoria21-c.md)

Regla auditada: `regla-v0-14.md`, SHA-256 `75038fb23f4c3b3d6c95e4bee62426eb7418cb54287400e6f1a6ae18749bc74e`.
Si la regla cambia en un solo byte, esta acta se rehace.
Fecha: 23 de diciembre de 2026. Las actas `auditoria21.md` (v0.7) y `auditoria21-b.md` (v0.12) no se modifican.

**Resultado: NO CONFORME TODAVÍA.** No hay nada congelado, no se corrió el examen y no se abrió ningún dato del
examen. Falta lo del §2.

**Puesta al día del 23 dic 2026, 20:06 UTC en adelante:** el diff unido ya está aplicado en lab18 (§6). Lo que el §0, el §2 y el §4
dicen de antes de aplicarlo se conserva como estaba y lleva la nota «ver §6».

**Puesta al día del 24 dic 2026 (UTC):** el diff `26a44451…` está aplicado en lab18 y los ensayos se repitieron sobre lo aplicado (§8).
Los SHA-256 vigentes son los del §8.4. El diff `a0fdb7e6…` no se aprobó.

## 0. Cómo se hizo
- lab18 respondió el 23 dic desde las 18:16 UTC. Allí se recalcularon los SHA-256 y se corrió la regresión del punto 16.
- El 23 dic 2026, 18:26:35 UTC, con autorización del custodio, se aplicó en `~/lab21/verificar21.py` la corrección del punto 16,
  y nada más. Respaldo: `verificar21.py.ANTES_P16`. Los demás archivos de `~/lab21` tienen el mismo SHA-256 antes y después.
- No se corrió `verificar21` completo después de la corrección: no estaba en la autorización y escribe `verificar21.json`.
- Última corrida completa de `verificar21`: 23 dic 2026, 01:33 UTC, antes de la corrección y contra la v0.13: 20 VERDES y 5 ROJOS.
  Ya no es la última: ver §6.

## 1. Lo que cumple
| Punto | Evidencia |
|---|---|
| Nada científico cambió | §1 a §9, §11 y §12 idénticas byte a byte a la v0.8, la v0.12 y la v0.13. Cambian el encabezado, el §10 y el §13 |
| Identidad | ninguna línea de la v0.14 dice ya «esta v0.12» |
| Dictamen escrito | regla §10.4, literal: los bytes son los de `dictamen-teatrero-punto16.md` |
| §10.5: confirmación del teatrero que cita el SHA-256 de la v0.14 | `confirmacion-teatrero-v0-14_cita-SHA.md`, SHA-256 `5dc921daa0527647f3f0178f836a39f99b05dc517628652483b77696ca41b32d`. Es **posterior**: el dictamen original (§10.4) nombra la v0.13 y se emitió antes de confirmar la v0.14. El teatrero aclaró que no recalculó el SHA-256; Claude Code sí, y coincide |
| Punto 16 corregido y probado | §3: aplicado en lab18, 12 de 12 casos, entre ellos las seis pruebas del dictamen |
| Incidente de los dos clips | regla §10.3, tomado de `auditoria21-b.md`; los nombres completos quedan solo en esa acta |
| Puntos (a) a (i) del §10 paso 3 | valen las pruebas de `auditoria21-b.md`: el texto de esos puntos es el mismo y los programas que las sostienen (`fase21.py`, `examen21.py`, `evaluar21.py`, `manifiestos21.py`, `jaula21_v2.py`) tienen el mismo SHA-256. No se repitieron hoy |

## 2. Lo que NO cumple o falta
1. **Aceptación de la excepción: la decide el teatrero.** Su confirmación decía que la implementación seguía «pendiente de
   corregir y verificar». Ya se corrigió, se probó y se documentó (§3); falta que él lo revise.
2. **`verificar21.py` exige la v0.13, no la v0.14:** línea 40 (`REGLA_SHA`), la dirección de GitHub y la ruta de `p_regla`.
   Tampoco revisa esta acta. El diff está escrito y sin aplicar. **RESUELTO: aplicado, ver §6.**
3. **`congelar21.py` también exige la v0.13** y no incluye esta acta. Mismo diff, sin aplicar. **RESUELTO: aplicado, ver §6.**
4. **`examen21.py` (línea 40) y `evaluar21.py` (línea 30) llevan fijado el SHA-256 de la v0.12.** `examen21.py` lo escribe en
   los puntajes y `evaluar21.py` lo exige, así que el resultado quedaría sellado con la v0.12. La v0.13 no lo corrigió y ningún
   control lo detecta. Cambiarlos cambia su SHA-256 y obliga a repetir en lab18 el ensayo bajo `strace`, la separación bit a
   bit y el ensayo de `evaluar21.py`, que están atados a esos archivos. No se tocaron: espera decisión.
   **RESUELTO: aplicado y ensayos repetidos, ver §6.**
5. **`montajes21.json`, `preparado21.json`, `tabla21.json` y `congelado21.json` no existen.** Por eso son ROJOS los puntos 3, 4 y 18.
6. **Punto 3 del teatrero:** CUMPLIMIENTO CONDICIONADO. El conteo en los registros de puntuación se hace después del sellado.
7. **Cinco SHA-256 citados en la regla sin comprobar** (§5).
8. **§10.5, SHA-256 de la confirmación:** ya está anotado en esta acta (§1 y §4) y en el borrador de `LEEME.md`. Queda una
   diferencia de nombre: la regla espera la confirmación en `confirmacion-teatrero-v0-14.md`, y la que cita el SHA-256 está en
   `confirmacion-teatrero-v0-14_cita-SHA.md`. Un borrador anterior de esta acta daba el §10.5 por cumplido solo con la primera
   confirmación, que no lo cita: era un error.
9. **La repetición en vivo de la prueba de la jaula del 22 dic no terminó** (45 minutos). La evidencia es la salida oficial del
   22 dic, 00:33 UTC, con los mismos programas.
10. **`evaluar21.py` se detiene con un error de Python, y no con un ALTO, en cinco casos.** Por decisión del teatrero se anota y
    no se corrige ahora. Probado el 23 dic 2026 en copias y con datos falsos, sobre `evaluar21.py` `54756656…` (con el diff
    propuesto, sin aplicar): publicación de los puntajes sin subir; falta `congelado21.json`; falta `tabla21.json`; falta
    `manifiesto21_D.json`; `congelado21.json` dañado. En los cinco sale con código 1 y no abre etiquetas, pero no lo anota en la
    bitácora. Si falta `puntajes21.json` o `bitacora21.txt`, sí da ALTO.
11. **Otras observaciones, solo anotadas:**
    - Ni `congelar21.py` ni `verificar21.py` comparan `manifiesto19_A.json` con el SHA-256 que guarda `congelado19.json`; con los
      de B y C, `verificar21.py` sí lo hace. Hoy el de A coincide: `8afbfe63b98621df76af166b1c8a094439c01c6e8270f679d3c93f8ff2c8e743`.
      **No bloquea el diff, pero SÍ bloquea la congelación** hasta que los dos programas hagan esa comparación.
      **HECHO el 24 dic 2026: los dos la hacen, ver §8. Bloqueo cerrado por el teatrero, ver §9.2.**
      La referencia sale de la evidencia original de ÉTER-19: `resumen19_mimii.txt` (7 dic 2026, al terminar la descarga) y
      `congelado19.json` (8 dic 2026, SHA-256 `df922dc59706705092be8cf8a9a883ce1669e9344f1e7892d0017bf894ac24ee`).
    - En `examen21.py` y `verificar21.py` no se ha buscado el patrón del punto 10.
12. **Ningún control mira las copias compiladas `.pyc` (§6.3). SÍ bloquea la congelación** hasta que el teatrero decida sobre el
    control propuesto, que está sin aplicar. **El control que autorizó está aplicado desde el 24 dic 2026, ver §8. Bloqueo cerrado por el teatrero, ver §9.2.**

## 3. Punto 16 frente al dictamen del 23 dic
### 3.1 Las condiciones del 23 dic frente a las transmitidas el 22 dic: SÍ difieren
| Dictamen del 23 dic | Transmitido el 22 dic | Diferencia |
|---|---|---|
| 1. Ruta y SHA-256 escritos en la regla; prohibido obtener el hash del archivo presente | Ruta exacta y SHA-256 exacto | **Más estricta:** la prohibición es nueva |
| 2. Existe, es archivo regular y no es enlace | Archivo regular, no enlace; si no existe, ROJO | Igual en el fondo |
| 3. Si falta, cambia el contenido o el hash, o es enlace, el control debe fallar | Un byte distinto, enlace o ausencia: ROJO y ALTO | Igual en el fondo; confirma que falla **el control**, o sea el punto 16 |
| 4. Ningún otro archivo queda exento | Ningún otro `*21.py` queda exceptuado | **Más amplia:** cualquier archivo, no solo `*21.py` |
| 5. Solo afecta al punto 16; siguen las pruebas de aislamiento y las adversariales | Sigue sometido a bubblewrap; no exime de ningún otro control | Igual en el fondo; nombra también las adversariales |
| 6. Deben ejecutarse seis pruebas de regresión | No estaba entre las condiciones (sí en las órdenes de trabajo) | **Nueva** |
| Cierre: aceptada solo con implementación y pruebas documentadas y verificadas | No estaba | **Nueva** |
| No aparece de forma expresa | No autoriza leer etiquetas reales de B, C o D | La regla la **mantiene**, por ser más estricta |

### 3.2 ¿Cumple `verificar21.py`?
| # | Antes (`c3d66155…`) | Aplicado (`f15380fe…`) |
|---|---|---|
| 1. Ruta y hash escritos en la regla, no calculados del archivo | SÍ | SÍ |
| 2. Existe, es regular y no es enlace | **NO.** Ausente: VERDE | SÍ |
| 3. Si falta o cambia, el control falla | **NO.** Ausente, o cambiado sin leer la clave: VERDE | SÍ |
| 4. Ningún otro archivo exento | SÍ | SÍ |
| 5. Solo afecta al punto 16 | SÍ | SÍ. El punto 18 sigue comparando `ataque21.py` en cada caso |
| 6. Seis pruebas de regresión | **NO** | SÍ, corridas en lab18 sobre el archivo aplicado |

**Límite del punto 16, anterior a esta excepción y no creado por ella:** la inspección cubre los `*21.py` de `~/lab21`, menos
`verificar21.py`, y los archivos que estos importan. Un archivo con otro nombre que nadie importe no se inspecciona, y otras
lecturas ya permitidas por la regla (A, ensayos con datos falsos y `evaluar21.py` tras el sello) tienen su propia lista.

### 3.3 Regresión en lab18 con la corrección aplicada
Del 23 dic 2026, 18:27:03 UTC, al 23 dic 2026, 18:27:06 UTC. Función real `p_a1_codigo`, archivos copiados a una carpeta temporal
y enlaces simbólicos reales. En lab18 queda en `~/lab21/comprobaciones_23dic/`:
- salida completa: `regresion_punto16_aplicada.txt`, SHA-256 `65aa89303034ac6fe4e0f8308836c2d97a03324e71958f0dcc71f760ee84310a`;
- programa: `regresion_punto16_programa.txt`, SHA-256 `f90b116020edb36c7a2ea64b9ae26287652269b5026df9cc17b3a2f69111b3cc`.

| Prueba | Dictamen | Debe dar | Antes | Aplicado |
|---|---|---|---|---|
| archivo exacto y hash correcto | D1 | VERDE | VERDE | VERDE |
| un byte modificado, mismo largo | D2 | ROJO | ROJO | ROJO |
| mismo nombre con hash distinto | D3 | ROJO | **VERDE** | ROJO |
| hash distinto: ya no lee la clave | D3 | ROJO | **VERDE** | ROJO |
| otro archivo que lee etiquetas | D4 | ROJO | ROJO | ROJO |
| enlace simbólico al contenido oficial | D5 | ROJO | ROJO | ROJO |
| archivo ausente | D6 | ROJO | **VERDE** | ROJO |
| un byte de más | adicional | ROJO | ROJO | ROJO |
| enlace simbólico roto | adicional | ROJO | ROJO (por error) | ROJO (por error) |
| una carpeta con ese nombre | adicional | ROJO | ROJO (por error) | ROJO (por error) |
| copia idéntica con otro nombre | adicional | ROJO | ROJO | ROJO |
| otra falta del A1 en `ataque21.py` (simulada) | adicional | ROJO | ROJO | ROJO |

Antes: 9 de 12. Aplicado: 12 de 12. Además, el punto 16 sobre `~/lab21` real, solo lectura, da VERDE. «Por error»: el control se
interrumpe y `verificar21` lo cuenta como ROJO. La regresión del 22 dic ya había visto «ausente» en VERDE y lo dio por esperado.

## 4. SHA-256
Las filas de programas (`examen21.py`, `evaluar21.py`, `congelar21.py`, `verificar21.py`) y de resultados (`ensayo21`, `separacion21.json`,
`comparar21.json`, `evaluar21_ensayo.json`) son de ANTES de aplicar el diff. Los vigentes están en el §6.4.

| Archivo | SHA-256 | Cómo se sabe |
|---|---|---|
| prueba_jaula21_v2_salida.txt | 24804e02d465df293a8edd50c6b6a4088e8b71106e49acbba946f1ef63a1f5fb | recalculado hoy en lab18: coincide con auditoria21-b.md |
| prueba_jaula21_v2.py | 040ff71a1d794e1868af2d4d487cca6fc8acf9e016577a6d5e4d83aed1dd5e93 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| ataque21.py | 3279b914c8ba1d33d04295390a61da24d2ca2500a8995bed985ea8d8cb1d4457 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| jaula21_v2.py | 81e3a6a71163e9d3e0e94d0fc2badde9e28fa3024479bf3d40ed7acb3c1c4db3 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| separacion21.py | 8ab1d7b45072dcdaefba822d76d473c6e26f31444f37103fae6f8089cf2c84dd | recalculado hoy en lab18: coincide con auditoria21-b.md |
| separacion21.json | 4da6024914b06851685955ea0287f631dd14c7f51216e6f31191afdb577a4c56 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| ensayo21.py | 298875397d5304788f75f0c497b62171ddafddf03e718cb7818d3c60bdb43a7e | recalculado hoy en lab18: coincide con auditoria21-b.md |
| ensayo21.json | c98645206d44dd554d572789ee7cdeb7d9749f15a384edbfa91252c79cfd3781 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| ensayo21_traza.txt.gz | 84a169843c61a1fcbd23674868d715c83ae2dbee6ee484f8d0c83c87ccfc6933 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| fase21.py | 6e0d0f5bdbd2528a118061c0c49f13337e4e2edefaa858ed26a986e26c1ac9b2 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| examen21.py | 9689780eeb2174c4e97ab3145b69000b6e34507949ea1838786ce604cd236046 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| evaluar21.py | daa5fb4c639018dce7c6e7cbe41cb73189d50ce0ccacee58d2e9b1c7475795f5 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| evaluar21_ensayo.json | b4fb3de4cfcd53197164e54a48c52649c7e5bb0aec48586a2bfe774806b95218 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| manifiestos21.py | 28f454f8585906f031a6d684ab47859f6ecdc768a3412ab5760444223b2e0a96 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| comparar21.json | 82728551afa5fd287ac57bc08ae215bb029c60e99797bb16c0ee2cb665ad9509 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| dictamen-teatrero-incidente-b.md | 412fdcf2eae4035f82da25d5011f0ba3f910ed3c5911c2c5e18b6a26fa8b69a6 | recalculado hoy en lab18: coincide con auditoria21-b.md |
| dictamen-teatrero-punto3.md | 4c5485d09c42df19348d8e9301dab0818961923cb16f41ab9a5ef01e364f2b6e | recalculado hoy en lab18: coincide con auditoria21-b.md |
| regla-v0-8.md | 4a8464ddfad1e6ea163c934ddad05dedc2480d951bc4c6d7fc96ef4fe9e8c15a | recalculado hoy en el PC del custodio |
| regla-v0-12.md | 2d66e13c722bcf675b9721780094c5632217d6c8fc6e5a4fb9fd2b13585d12bb | recalculado hoy en el PC del custodio |
| regla-v0-13.md | aa580e3d068c388ae70b3a150cc781176a036e36b455385d603f6443a1af541f | recalculado hoy en el PC del custodio |
| verificar21.py.ANTES_P16 (respaldo en lab18) | c3d661558fabb17c6f855d101989c7da6594083a1b2732c239c08bd354abf6e3 | recalculado hoy en lab18 |
| congelar21.py (vigente en lab18) | 349e7732e22c6da16891a7881c6c223a878725bf290f6ee1b6573ef6bfa74ae1 | recalculado hoy en lab18 |
| auditoria21-b.md | 0e2e57d092df8b3ff3d1e0bcc892ebf96c202983c147d3b2f580252a42caf489 | recalculado hoy en lab18 |
| auditoria21.md | 9a8af4950f7344765480f2d27aa13e3fff226fc3f7a9d79befb1b87195a50c96 | recalculado hoy en lab18 |
| dictamen-teatrero-punto16.md (texto literal) | 8dd08aecac9e78b708a60954b88005abc5c81d0eb3ae3d1fcccb87c51b9dfea6 | recalculado hoy en el PC del custodio |
| autorizacion-punto16-ataque21-22dic.md | 9ce0687de6cf704e151c7ed0a1869291d4a0fd25c62b405a4793dc5ae186f350 | recalculado hoy en lab18 |
| verificar21.py (vigente en lab18, corregido) | f15380fe3600432499eeaa215ae3773d56fa7af7287bb2d22aa6c54de9a93263 | recalculado hoy en lab18 |
| confirmacion-teatrero-v0-14.md | fb3675d6c6f7da3c7efafc625ead24fc976ab382ddfef692e1cf30ebee64629e | recalculado hoy en el PC del custodio |
| confirmacion-teatrero-v0-14_cita-SHA.md | 5dc921daa0527647f3f0178f836a39f99b05dc517628652483b77696ca41b32d | recalculado hoy en el PC del custodio |
| regresion_punto16_aplicada.txt | 65aa89303034ac6fe4e0f8308836c2d97a03324e71958f0dcc71f760ee84310a | recalculado hoy en lab18 |
| regresion_punto16_programa.txt | f90b116020edb36c7a2ea64b9ae26287652269b5026df9cc17b3a2f69111b3cc | recalculado hoy en lab18 |

## 5. Los 7 SHA-256 citados en la regla que faltaba comprobar
| Archivo | SHA-256 | Resultado |
|---|---|---|
| custodia21.md (§6.3) | 0b66a12a80bbe19b75d5b5dc37e4d45e78b143d694a4aae479f6701ab6db17e0 | **COINCIDE**, recalculado hoy en lab18 y en la copia del custodio |
| regla v0.1 | 672bbe9ba465e416befc7f4828e101cd8eaeb3d1ddf26d6d319cbc4f25ae5f05 | SIN COMPROBAR: el archivo no aparece |
| regla v0.2 | 66a9b3d543b5efc44b96e100a10f490643f713b586d9d14787c148debd44b23b | SIN COMPROBAR: el archivo no aparece |
| regla v0.4 | a38cc9b92466f9d4caab2e219a39802fbc0c1c18cf3477bd7f6513306634fe3f | SIN COMPROBAR: el archivo no aparece |
| regla v0.5 | 1f139fd4e901327fa0c250128bae7180572aaf57c8c7a0b8baf3f87a747e6161 | SIN COMPROBAR: el archivo no aparece |
| regla v0.6 | 0f87f5b1b398eeff0d12439a70340061761e6207b1de6d2e0cf178574e250052 | SIN COMPROBAR: el archivo no aparece |
| puntajes19.json | cb616250ae37ab6eaeaf799d03db09b4b3736a4f49392248e36ed8b88523e169 | **COINCIDE**, recalculado hoy sobre `~/lab19/puntajes19.json` de lab18 |

Las cinco reglas antiguas se buscaron por SHA-256 en el PC del custodio (Descargas, Documentos, Escritorio, el repositorio con
todo su historial y los textos de las conversaciones guardadas) y en los `.md` y `.txt` de la cuenta de lab18. No aparecen.
No se afirma que esos números sean falsos: no hay contra qué comprobarlos.

El SHA-256 de esta acta no puede ir dentro de ella: se da aparte.

## 6. Aplicación del diff unido, rojo del `strace` y repetición (23 dic 2026)
### 6.1 Aplicación
- Autorización: `dictamen-teatrero-aplicar-diff-9856d8a6.md`, SHA-256 `5731a882e31e67d17cbaa5eefb6707f2cfa369c2f5fa7c9498f59801021066f7`.
  Limitada a aplicar el diff `9856d8a6b00dbfafffc5ea7b5fe51bfd94c1921783c181b7d474d59c9347c65a`. No autoriza publicar, congelar ni
  ejecutar el examen.
- Aplicado en lab18 a las 20:06:30 UTC. Cambiaron solo `examen21.py`, `evaluar21.py`, `verificar21.py` y `congelar21.py`; sus SHA-256
  son los esperados (§6.4). Respaldo previo: `~/respaldo21_23dic_antes_diff3`, 50 archivos.
- Sobre lo aplicado: punto 16, 13 de 13 (incluye `~/lab21` real); evaluador, 27 de 27; la regla en los puntajes, 8 de 8.

### 6.2 Rojo inesperado del `strace` (20:15:34 UTC)
- Resultado: 457.946 aperturas, **2 sin explicar**; los otros 13 chequeos, verdes. Ninguna apertura de `ground_truth`.
- Las dos: `~/lab21/__pycache__/examen21.cpython-312.pyc` y `~/lab21/__pycache__/jaula21_v2.cpython-312.pyc`.
- **Causa comprobada:** esas copias existían desde el 22 dic, 00:33:34 UTC; el `strace` verde anterior es del 21 dic, 23:11 UTC, y en
  su traza esas mismas dos aperturas fallan porque los archivos no existían. No las creó el diff.
- **Causa probable, no comprobada:** las dejó un programa que se corrió ese día sin `python -B`.
- **Efecto:** la copia de `examen21` era de la versión anterior y Python la descartó (en la traza abre después el `.py`). La de
  `jaula21_v2` sí se usó; su contenido es idéntico a compilar el `.py` auditado.
- La cadena se detuvo sola. Con autorización del custodio se siguió con el §6.3.

### 6.3 Lo guardado, lo movido y la repetición
- Respaldo nuevo, solo lectura: `~/respaldo21_23dic_rojo_strace`; su `SHA256SUMS`, `6411e4ca59b356650fb5b2ab78fc1e9669e113a5a658076a1c9ab3c792204985`.
  Contiene `ensayo21_ROJO.json` (`e94ec8235d00cad4358b2a69da6cb4cf29949f51df1a21eced0a46d07bc67d73`), su traza
  (`e1074107d975263c9c6a860b0200607fe86e28f1b69cd426d08b37ae41a08576`), su salida `3_strace.txt`
  (`a57c94cf59693f207fd7567e3dc76feee66c38acb2a933ee48ed68c5ff0b7f2a`) y las demás salidas de esa corrida.
- **Movida, no borrada:** la carpeta `~/lab21/__pycache__`, con 7 copias, a ese respaldo. Los 34 `.py`, `.md` y `.json` de `~/lab21`
  tenían el mismo SHA-256 antes y después.
- Dictamen del teatrero: «ANOTAR Y REPETIR. No congelar» (`dictamen-teatrero-anotar-y-repetir-23dic.md`, SHA-256
  `e97127097867d32316f8e11005587e0d80e3ac0e031b5239cf5b9c59cf72af25`). Llegó cuando la carpeta ya se había movido y el
  `strace` ya corría, con autorización del custodio. Antes de mover no quedaba ningún proceso de la prueba (21:28:00 UTC).
- Los dos `.pyc`, movidos sin modificar (mismo SHA-256 antes y después):
  - `examen21`: `47257f3bb4ccbf33d52ac0e06796923024f1843f798261312e47f7deec2987b6`;
  - `jaula21_v2`: `6b8525bbffb6a44fff70a1d3201a8c263524ebb62ac7fcea21b85920184e6ed8`.
- **Copia movida de `jaula21_v2` contra compilar su `.py`,** con el mismo Python 3.12.3: **0 diferencias.** Ruta de origen
  `/home/edwin/lab21/jaula21_v2.py`; fecha del `.py` en el encabezado, 2026-12-21 22:14:54 UTC; tamaño, 7.666 bytes; 16 objetos de
  código y 288 campos iguales; los 15.879 bytes del código guardado, iguales.
  - Se reporta también: una comprobación adicional del programa de comparación dio «False». Volvía a guardar el código sin dejarlo
    antes en una variable, y eso cambia 200 bytes de marcas internas de guardado. Hecho como lo hace Python al importar, son 0 bytes
    distintos. El primer intento del programa falló además por una línea `import` que faltaba. Se conservan las tres salidas.
- La repetición lleva `PYTHONDONTWRITEBYTECODE=1`, comprobado en los tres procesos vistos en marcha; las jaulas ya la ponían por su cuenta.
- Todo se repitió con `python -B`:

| Ensayo | Resultado |
|---|---|
| Separación bit a bit (empezó antes del rojo) | VERDE: 5 modelos, 16 unidades y 1.440 puntajes de examen cada uno, idénticos. Fin 20:45:24 UTC |
| `strace` | VERDE: 457.945 aperturas, 0 sin explicar. 2026-12-23 21:36:45 UTC |
| `comparar21` | VERDE: 14 comparaciones de espectros y 150 de puntajes, 0 distintas. 2026-12-23 21:29:58 UTC |
| `verificar21` completo | 20 VERDES y 5 ROJOS de 25; los rojos son exactamente los que se escribieron como esperados antes de aplicar. 2026-12-23 21:37:42 UTC |

- Los cinco rojos esperados: la regla v0.14 y las actas no están publicadas; no hay código ni entorno congelados; y el punto de la
  jaula espera `montajes21.json`, que no existe (los archivos del auditor y su prueba oficial siguen bien).
- Al terminar no apareció ningún `__pycache__` nuevo. Quedan los de `~/lab18` y `~/lab19`, anteriores: 8 copias, todas con el mismo
  código que su `.py`. `verificar21` importa programas de esas carpetas. No se movieron: no estaba autorizado.
- **Hueco:** `congelar21.py`, `verificar21.py` y `examen21.py` comparan los `.py`, no los `.pyc`. En copias, con datos falsos, el
  `examen21.py` aplicado ejecutó un `.pyc` alterado de `jaula21_v2`. Hay un control propuesto, SIN APLICAR, con SHA-256
  `e1005caaa0d641e325083d9e108c9fb32074941a5c64ed1b561cc7b76d4e7bec`.

### 6.4 SHA-256 vigentes en lab18
*(Vigentes hasta el 24 dic 2026, 00:00:50 UTC. Los de ahora: §8.4.)*

| Archivo | SHA-256 |
|---|---|
| examen21.py | c725430e577f8d02a2f9b80fbe3837f966673d60c783a0ccd07748784d9f4860 |
| evaluar21.py | 54756656b50f90404eeb92fb0469d04ed9063418ec0b5c47e0c306e26ef07a03 |
| verificar21.py | 182d587cb7c87a0e9cf67e8f6021e0e5c28a024e6813d61c735936ac0b7458c1 |
| congelar21.py | 1c3325d806b3ab200e1358d4ffdc0fd8059dd48a9abd0d9097d29fa7d64d88c7 |
| ensayo21.json | 5fdfe8343002ef9f7ec0ce7b19ebc0677d33c5153468437703ed3d31a3b763f1 |
| ensayo21_traza.txt.gz | 6a00c601898373f6361c21ce1a0841a8d52543c5e6022712d278b621a3c3eb75 |
| separacion21.json | 595448296f8a9f17f67203007d4a012a8bfbe3f434c7b9c9499256ecda123e1d |
| comparar21.json | 8081ec525c730eae209eb370689da9c78c9bfe684d66d332576ed8825889c2d2 |
| evaluar21_ensayo.json | 7b4d494677fce7f27494a8033f5afa960a2c9d2ac702a9db64ddde3a314deb95 |
| verificar21.json | d819f26ba2327235de4362ef515d3c9d0b45e4a85720ce738842f672035f4e42 |

## 7. Alcance del control de módulos y versión nueva propuesta (23 dic 2026)
- El custodio transmitió que el teatrero **cerró el incidente `.pyc`** (§6.2 y §6.3) y **no aprobó** el diff unido
  `7f1941ced77eaae62b6edabc3df1688359def382c0a4b832373a5a58ac594dbc`. El texto literal de ese dictamen no está en estos archivos.
- **Alcance fijado:** el control protege contra contaminación accidental y contra manipulación local no autorizada, dentro de lo definido
  aquí. **No promete resistir a quien controle el sistema, las credenciales del custodio o el entorno.**
- **Lo definido:** `examen21.py`, `evaluar21.py`, `verificar21.py` y `congelar21.py`, lanzados con `python -I -B`, y los subprocesos de Python que
  lanzan. Cada módulo sale de Python, del entorno `~/venv18` o de una lista fija de programas propios, siempre de su `.py`.
- **Fuera de lo definido:** los archivos del auditor, que no se tocan, y `valida21.py`, `manifiestos21.py` y `bajar21.py` cuando se lanzan solos.
- La primera versión nueva fue el diff `a0fdb7e6a458c69a94801831257f389d700357e940e0fd949f0145d5d6c8d990`. Cambia también `fase21.py`
  y `ensayo21.py`. **NO APROBADA y nunca aplicada:** el teatrero encontró que fallaba el punto 4 (§8.1).
- Lo que siguió está en el §8.
- La regla v0.14 y su SHA-256 no cambian.

## 8. Diff `26a44451…`: aplicación y repetición de los ensayos (24 dic 2026, UTC)
### 8.1 Decisiones
- Diff `a0fdb7e6a458c69a94801831257f389d700357e940e0fd949f0145d5d6c8d990`: **NO APROBADO** por el teatrero. Fallaba el
  punto 4: un módulo del entorno con el nombre de un programa propio podía cargarse en su lugar. Comprobado en copias: pasaba en los
  cuatro programas y también dentro de la jaula. Nunca se aplicó.
- Diff `26a44451884ddc28f28931c7c2cd69c9837707dad6b62d3c592737d198ddf34c`: **APLICADO**. El teatrero y el custodio
  autorizaron solo aplicarlo. La autorización la transmitió el custodio; su texto literal no está en estos archivos. No autoriza
  publicar, congelar ni ejecutar el examen.
- Qué corrige: los nombres propios salen solo de su `.py` exacto, también en la jaula; `origenes()` rechaza cualquier otro origen; y
  `/datos` se comprueba contra la lista exacta de cada fase. El alcance es el del §7.
- El mismo diff trae la comparación de `manifiesto19_A.json` con `congelado19.json` en `congelar21.py` y `verificar21.py` (§2, punto 11).

### 8.2 Aplicación (00:00:50 UTC)
- Antes: SHA-256 del diff comprobado en el PC y en lab18; los seis programas eran la base del diff.
- Respaldo: `~/respaldo21_24dic_antes_26a44451`, 51 archivos de `~/lab21` (programas y resultados), con sus SHA-256.
- `~/lab18/__pycache__` (3 archivos) y `~/lab19/__pycache__` (5) se movieron a ese respaldo, sin borrar y con los mismos SHA-256.
- Cambiaron solo los seis programas del §8.4. Después cambiaron también los resultados que escriben los ensayos.

### 8.3 Ensayos sobre lo aplicado, todos con `python -I -B`
| Ensayo | Resultado | Fin (UTC) |
|---|---|---|
| `strace` | VERDE: 458.171 aperturas, 0 sin explicar | 2026-12-24 00:09:59 |
| `comparar21` | VERDE: 164 comparaciones, 0 distintas | 2026-12-24 00:03:12 |
| Evaluador | VERDE: 27 de 27 | 2026-12-24 00:10:01 |
| Separación bit a bit | VERDE: 5 modelos idénticos | 2026-12-24 00:44:08 |
| Punto 16, con `~/lab21` real | 13 de 13 | 2026-12-24 00:02:11 |
| `verificar21` completo | 21 VERDES y 5 ROJOS de 26; los rojos son los esperados | 2026-12-24 00:44:42 |

Bancos de prueba, con los programas aplicados pero en casas falsas o copias: colisión 96 de 96; `/datos` 14 de 14; suplantadores 61 de 61;
`congelar21` 125 de 125; mismo SHA de la regla 14 de 14; manifiesto de A 4 de 4; regla en los puntajes 8 de 8. Con un entorno contaminado,
`ensayo21`, `separacion21` y `comparar21` se detienen sin ejecutar el intruso.

- Los cinco rojos esperados: la regla v0.14 y las actas no están publicadas; no hay código ni entorno congelados; y el punto de la jaula
  espera `montajes21.json`, que no existe.
- No apareció ningún `__pycache__` nuevo. `~/venv18` no cambió durante los ensayos.
- Registros y resultados: `~/corrida21_24dic`, con `SHA256SUMS.txt`.

### 8.4 SHA-256 vigentes en lab18
| Archivo | SHA-256 |
|---|---|
| `congelar21.py` | `0df991f6e4178b3e6f344697cf46bdfd71cd72a0398aa8d119dc765f0dcb6214` |
| `ensayo21.py` | `5216f4b2c317fe58e07669a76cf68a1899e3eac5ebe3cc2491fa7464f3f2abd5` |
| `evaluar21.py` | `a12f84dddcc2b6829e8f137730e0e05eb20f02e40ef2fb94d77c2bb93beb89cf` |
| `examen21.py` | `22b9651be48aa16bd040e158d558209a0a9aa960f6472cba530fbfbcfea63879` |
| `fase21.py` | `4d4eb633c483c4c737e00b7c255055f4b980e331cfb7e8633d0cf78f3651479f` |
| `verificar21.py` | `202376e8bc906b37e628dade56e6c216d5284a2a72b8d8639f09dfe582017aeb` |

### 8.5 Límites que siguen
- Un `.pth` puesto en el entorno puede ejecutar código al arrancar Python, antes que estos programas. Lo detectan y se detienen, pero ese
  código ya corrió. Queda fuera del alcance (§7).
- El SHA-256 de lo que hay en `/datos` se comprueba fuera de la jaula, justo antes de lanzar y al salir. Dentro se comprueban los nombres y
  que sean archivos normales.
- `prueba_jaula21_v2.py`, del auditor, lanza `ataque21.py` sin `-I`. No se tocó.
- **Esta acta no levanta por sí sola el bloqueo de la congelación:** lo decide el teatrero al revisar este §8. La regla v0.14 y su
  SHA-256 no cambian.

## 9. Límite de /datos, autorizaciones y bloqueos (24 dic 2026, UTC)
### 9.1 Límite del modelo de amenazas (texto literal)
> Límite del modelo de amenazas de la ventana /datos: ÉTER-21 verifica la composición y las condiciones de acceso de /datos conforme a los controles implementados y las pruebas definidas. No ofrece protección frente a modificaciones concurrentes realizadas por una persona que tenga acceso autorizado a la misma cuenta o entorno de ejecución durante el proceso. Ese escenario queda expresamente fuera del alcance de la garantía. Esta delimitación no elimina los controles de composición, integridad, origen y validación de archivos que sí están dentro del alcance.

### 9.2 Autorizaciones y bloqueos
Textos literales, transmitidos por el custodio:

| Autorización | Alcance |
|---|---|
| «SÍ, AUTORIZO SOLO APLICAR» | diff `26a44451884ddc28f28931c7c2cd69c9837707dad6b62d3c592737d198ddf34c` (§8) |
| «SÍ: AUTORIZADO SOLO PUBLICAR» | la regla v0.14 y las actas |

- Ninguna de las dos autoriza crear montajes, congelar ni ejecutar el examen.
- El custodio transmitió que el teatrero **dio por cerrados los bloqueos 11 y 12 del §2**. Eso completa el último punto del §8.5.
- Publicar no es congelar. Al escribir esta sección no existen `montajes21.json`, `preparado21.json`, `tabla21.json`, `congelado21.json` ni
  `puntajes21.json`: no hay nada congelado y no se ha corrido el examen.

### 9.3 Publicación de `auditoria21-b.md` con los dos nombres de clips
- Esa acta trae completos los dos nombres del incidente declarado en la regla §10.3. Antes de publicar se detuvo el trabajo y se avisó.
- **Decisión:** el teatrero y el custodio autorizaron publicarla tal cual, sin tachar ni modificar, y anotar en `LEEME.md` la confirmación del
  teatrero. El texto literal está en `LEEME.md`; SHA-256 del archivo `Confirmacion_Teatrero_ETER21.txt`:
  `fbad54834456608e5917c310781e64ed929695b372082a05c632b9011226bdf9`.
- **Condición:** que correspondan solo a clips sanos de aprendizaje, fuera del examen y sin puntaje, y que sus nombres no revelen etiquetas del
  examen. Comprobada en lab18 el 24 dic 2026 (UTC), solo con conteos y sin mostrar nombres:

| Comprobación | Resultado |
|---|---|
| Son los 2 nombres del acta y los 2 primeros de la huella de `gearbox_s00` | sí |
| De aprendizaje: huella de B, carpeta `train`, grupo «aprender» en el manifiesto original | 2 de 2 |
| Sanos: su nombre lleva la marca de normal, y la huella es sana por regla | 2 de 2 |
| Fuera del examen, por nombre y por SHA-256 del audio | B: 0 de 2 entre 540; C: 0 de 2 entre 743; D: 0 de 2 entre 1.800 |
| Sin puntaje: el examen no se ha corrido y el código solo puntúa los grupos de examen y destino | sí |
| Sus nombres no revelan etiquetas del examen: no son clips de examen ni aparecen en ninguno | sí |

- Sigue pendiente la comprobación 2b del punto 3: después del sellado y antes de evaluar, contar cuántos de los 2 clips aparecen entre los
  puntuados. Debe dar 0 de 2.
- El SHA-256 de `auditoria21-b.md` sigue siendo el que cita la regla: no cambió.
