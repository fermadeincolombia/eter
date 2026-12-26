# ÉTER-21 v0.15 — Operaciones por clip

**ESTIMACIÓN ESTÁTICA POSTERIOR A LA EVALUACIÓN.** No es una medición. No cambia ningún resultado ni veredicto.

- **Fecha:** 26 de diciembre de 2026, 20:02 UTC. La escribió Code, con autorización del custodio y del Teatrero.
- **Dónde:** en el PC del custodio. lab18 siguió apagada. No se cargó ningún modelo, puntaje, audio ni etiqueta.

## 1. Fuentes
Cada archivo se comprobó contra `congelado21.json` (SHA-256 `b2eaa588996f32df7435df169688d5b93e6ab0b16735b8ad4806aaeb575817e9`). La versión es la congelada para la regla v0.15.

| Archivo congelado | Qué se tomó | SHA-256 |
|---|---|---|
| `eter21.py` | modelos, LN₀, predictor, dos pasadas, error | `3008336f8f8818e9dba9a404fc1a9d5df4a125bdfbee648b4e9bc787d15c2eef` |
| `fase21.py` | orden de la inferencia (`puntuar` y `r5`) | `56d07c7fcb070eef5c4e7f95bffc70ff8da8066311d2fbfe56b70ff0a54f7d26` |
| `lab19/eter19.py` | banco de osciladores, modelo B, puntaje | `49aeae11fa22c57e8549323279314d9a754907a0f30f111a9ed780864798611d` |
| `lab18/eter18.py` | fichas, ventanas, Transformer de A | `fdd8072e2d7cbc292efc4477ac6b727db2b2945ee6f57af1aa5c66946aa17e62` |
| `lab18/eter16.py` | espectro mel | `c6c9eedba7506b52140878b70843f97fcdb0dbcad31bd88b80396e0e0403b652` |

El código usa PyTorch 2.15.0+cpu y NumPy 2.5.5. Esas librerías no están en el PC y no se revisó su código interno.

## 2. Unidades
- **MAC:** una multiplicación acumulada en un producto de matrices.
- **FLOP:** una operación suelta con decimales: suma, resta, multiplicación, división o raíz.
- Son cuentas separadas de operaciones distintas. **No se suman ni se convierten una en otra.** Los FLOP son un subtotal: falta lo del §6.

## 3. Resultado para un clip de 10 s (160.000 muestras, 311 cuadros, 303 ventanas)
B hace una pasada. C, CN, A y C0 hacen dos: θ (contexto y predictor) y ξ (encoder objetivo).

**MAC por clip**

| Modelo | Pasada θ | Pasada ξ | Total por clip |
|---|---|---|---|
| B | 79.462.400 | no tiene | 79.462.400 |
| C | 79.462.400 | 78.221.312 | 157.683.712 |
| CN | 79.462.400 | 78.221.312 | 157.683.712 |
| A | 88.737.792 | 87.496.704 | 176.234.496 |
| C0 | 79.462.400 | 78.221.312 | 157.683.712 |

**FLOP por clip, subtotal contado**

| Modelo | Pasada θ | Pasada ξ | Normalizar, error y puntaje | Total por clip |
|---|---|---|---|---|
| B | 1.726.912 | no tiene | 136.768 | 1.863.680 |
| C | 1.736.608 | 1.824.478 | 136.768 | 3.697.854 |
| CN | 1.736.608 | 1.824.478 | 136.768 | 3.697.854 |
| A | 1.624.080 | 1.711.950 | 136.768 | 3.472.798 |
| C0 | 1.736.608 | 1.824.478 | 136.768 | 3.697.854 |

El espectro mel es igual para todos y va aparte: 10.210.752 MAC y 497.911 FLOP por clip. En R5 entra en el reloj. En el examen se calculó una sola vez, en su propia fase.

## 4. Según el largo del clip
- **96.000 muestras:** 186 cuadros, 178 ventanas (6 s, el más corto de D y de C).
- **160.000 muestras:** 311 cuadros, 303 ventanas (10 s: A, B y el más largo de D).
- **288.000 muestras:** 561 cuadros, 553 ventanas (18 s, el más largo de C).

**MAC por clip**

| Modelo | 96.000 muestras | 160.000 muestras | 288.000 muestras |
|---|---|---|---|
| B | 46.694.400 | 79.462.400 | 144.998.400 |
| C | 92.659.712 | 157.683.712 | 287.731.712 |
| CN | 92.659.712 | 157.683.712 | 287.731.712 |
| A | 103.530.496 | 176.234.496 | 321.642.496 |
| C0 | 92.659.712 | 157.683.712 | 287.731.712 |
| Espectro mel, aparte | 6.106.752 | 10.210.752 | 18.418.752 |

**FLOP por clip, subtotal contado**

| Modelo | 96.000 muestras | 160.000 muestras | 288.000 muestras |
|---|---|---|---|
| B | 1.095.680 | 1.863.680 | 3.399.680 |
| C | 2.173.604 | 3.697.854 | 6.746.354 |
| CN | 2.173.604 | 3.697.854 | 6.746.354 |
| A | 2.040.548 | 3.472.798 | 6.337.298 |
| C0 | 2.173.604 | 3.697.854 | 6.746.354 |
| Espectro mel, aparte | 297.786 | 497.911 | 898.161 |

El largo exacto de cada máquina de D y de C no está en el PC. El acta `auditoria21-b.md` solo da los extremos. La cifra por máquina queda **NO CONTABILIZADA**; con el largo, sale de las fórmulas.

## 5. Qué incluye, para el clip de 10 s
Suma de todas las pasadas de cada modelo.

**MAC**

| Componente | B | C, CN y C0 | A |
|---|---|---|---|
| memoria: entrada a los osciladores | 636.928 | 1.273.856 | 0 |
| memoria: proyección 32 → 64 | 636.928 | 1.273.856 | 0 |
| encoder: consultas, claves y valores | 29.786.112 | 59.572.224 | 59.572.224 |
| encoder: productos de atención | 2.482.176 | 4.964.352 | 4.964.352 |
| encoder: salida de atención | 9.928.704 | 19.857.408 | 19.857.408 |
| encoder: capa interna | 34.750.464 | 69.500.928 | 90.599.424 |
| cabeza mel | 1.241.088 | 0 | 0 |
| predictor | 0 | 1.241.088 | 1.241.088 |

**FLOP**

| Componente | B | C, CN y C0 | A |
|---|---|---|---|
| memoria: sesgo de la proyección | 19.904 | 39.808 | 0 |
| memoria: puerta g | 19.904 | 39.808 | 0 |
| fichas: suma de cuadro, memoria y posición | 310.272 | 620.544 | 310.272 |
| encoder: sesgos | 1.047.168 | 2.094.336 | 2.259.168 |
| encoder: sumas residuales | 310.272 | 620.544 | 620.544 |
| sesgo de la cabeza mel | 19.392 | 0 | 0 |
| sesgos del predictor | 0 | 29.088 | 29.088 |
| LN₀ | 0 | 116.958 | 116.958 |
| normalizar la entrada | 39.808 | 39.808 | 39.808 |
| error cuadrático | 38.784 | 38.784 | 38.784 |
| puntaje con la huella | 58.176 | 58.176 | 58.176 |

## 6. NO CONTABILIZADO, y por qué
| Parte | Por qué no se cuenta |
|---|---|
| Transformadas de Fourier de la memoria y del espectro mel | el número depende del algoritmo interno de la librería. Abajo va cuántas se hacen |
| Productos complejos de la memoria | se da la cantidad; su costo en FLOP depende de la implementación |
| Construir el kernel de los osciladores (senos y potencias; en CN, además igualar la energía) | son funciones cuyo costo depende de la librería. El código lo reconstruye en cada pasada |
| LayerNorm del encoder y de la memoria | la rutina interna de PyTorch no se revisó |
| Softmax y escala de la atención, GELU | funciones exponenciales y afines, o rutinas internas |
| ReLU | es una comparación, no una operación aritmética |
| Módulo de los números complejos y logaritmo del espectro mel | dependen de la librería |
| Copias, índices, lectura de archivos y conversión de tipos | no son MAC ni FLOP |

| Modelo | Transformadas reales por clip | Largo de cada una | Productos complejos por clip |
|---|---|---|---|
| B | 96 | 1.024 | 16.416 |
| C | 192 | 1.024 | 32.832 |
| CN | 192 | 1.024 | 32.832 |
| A | 0 | 0 | 0 |
| C0 | 192 | 1.024 | 32.832 |

En el espectro mel hay además una transformada real de 1.024 puntos por cuadro.

**CN y C0 frente a C:** los totales contados son iguales. CN hace trabajo adicional al construir su kernel, que no está contado. **A frente a C:** A no usa memoria ni sus transformadas, así que
sus MAC no se pueden comparar con los de C como si fueran el costo completo.

## 7. Qué queda fuera de «un clip»
- Preparar la huella: 30 clips sanos por máquina, una sola vez. Cada uno cuesta lo mismo que un clip, sin el puntaje.
- La distancia coseno, exploratoria: en el examen repitió las dos pasadas de los modelos latentes. No entra en R5 ni en estas cifras.
- El entrenamiento.
- La división por 32.768 del audio de B.

## 8. Fórmulas
T = 1 + ⌊(muestras − 1024) / 512⌋ cuadros. W = T − 8 ventanas. F = capa interna: 112 en B, C, CN y C0; 146 en A.

| Parte | MAC | FLOP |
|---|---|---|
| Entrada a los osciladores | T·64·32 | — |
| Proyección | T·32·64 | T·64 (sesgo) + T·64 (puerta) |
| Fichas | — | W·8·64·2; en A, W·8·64 |
| Consultas, claves y valores | W·8·64·192 | W·8·192 |
| Atención, 4 cabezas de 16 | 2·W·4·8·8·16 | — |
| Salida de atención | W·8·64·64 | W·8·64 |
| Capa interna | 2·W·8·64·F | W·8·(F + 64) |
| Sumas residuales | — | 2·W·8·64 |
| Cabeza mel, solo B | W·64·64 | W·64 |
| Predictor, solo latentes | W·(64·32 + 32·64) | W·(32 + 64) |
| LN₀, solo en ξ | — | W·(6·64 + 2) |
| Normalizar la entrada | — | 2·T·64 |
| Error cuadrático | — | 2·W·64 |
| Puntaje | — | 3·W·64 |
| Espectro mel | T·513·64 | T·(1024 + 513 + 64) |

Largo de las transformadas de la memoria: la potencia de 2 que cubre 2·max(T, 311). Productos complejos por pasada: (largo/2 + 1)·32.

## 9. Supuestos
1. Se cuentan las 8 posiciones de cada ventana, aunque solo se use la última, porque el código calcula las 8.
2. La memoria se calcula una vez por clip y por pasada, y luego se reparte. Así lo hace el código.
3. En C, CN y C0 la memoria se calcula dos veces: θ y ξ tienen su propia matriz de entrada.
4. Las capas de PyTorch se cuentan por su definición matemática: productos completos y sumas de sesgo. Una librería puede fusionar instrucciones sin cambiar esta cuenta.
5. En LN₀ la resta de la media se cuenta dos veces, porque el código la escribe dos veces.
6. El promedio de n números se cuenta como n operaciones: n − 1 sumas y una división.
7. El producto del banco mel se cuenta completo, con sus ceros, porque el código usa la matriz llena.
8. Parte del cálculo va en doble precisión (memoria, espectro y puntaje). Una operación cuenta igual en las dos precisiones.

## 10. Procedimiento y comprobación
1. `operaciones21.py` aplica las fórmulas. No usa librerías externas.
2. El mismo programa repite el recorrido con números al azar y un contador en cada operación. Se comparó en clips diminutos de 9 y 12 cuadros. No es una ejecución de los modelos
   congelados: comprueba las fórmulas contra una segunda escritura hecha por el mismo autor.
3. En la primera corrida la fórmula de LN₀ omitía una resta (daba 64 FLOP menos por ventana). El contador lo detectó y se corrigió. Los MAC coincidieron desde el principio.
4. Con las mismas dimensiones se calcularon los parámetros por gradiente, EMA y fijos. Son iguales a los guardados en las 25 corridas del examen.

| Caso | Fórmula: MAC / FLOP | Conteo: MAC / FLOP | Iguales |
|---|---|---|---|
| B T=9 | 294.912 / 8.192 | 294.912 / 8.192 | sí |
| B T=12 | 1.081.344 / 26.624 | 1.081.344 / 26.624 | sí |
| C T=9 | 585.728 / 15.266 | 585.728 / 15.266 | sí |
| C T=12 | 2.146.304 / 51.848 | 2.146.304 / 51.848 | sí |
| A T=9 | 581.632 / 12.482 | 581.632 / 12.482 | sí |
| A T=12 | 2.326.528 / 46.856 | 2.326.528 / 46.856 | sí |

| Archivo | SHA-256 |
|---|---|
| `operaciones21.py` | `ab4c198fc2d6f568fd983c427d662a27da43d78277222674e19df3799c661e90` |
| `operaciones21_26dic.json` | `26ecf6c707cda39509db2bc75d517ed1f0ca0b19f176ce94432b8c0c64548f84` |
