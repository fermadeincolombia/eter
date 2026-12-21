# Laboratorio ÉTER-21 (ÉTER-JEPA): ¿predecir en el espacio latente ayuda a generalizar a máquinas nunca vistas?
## REGLA v0.10 (enmienda: barrera de lectura antes del sellado) — 21 dic 2026

Esta v0.10 es una enmienda de la v0.8 (congelada el 21 dic 2026). Tiene un solo cambio de fondo: cómo se impide leer
etiquetas antes del sellado (§10 paso 3 i, §10 paso 7 y §10.2). La v0.8 exigía que el candado heredado de examen19.py
bloqueara cualquier intento. La auditoría lo probó con archivos falsos y no lo cumple: 10 de 14 vías se escapan. La v0.10
lo reemplaza, como protección exigida, por una barrera propia de ÉTER-21. El cambio se escribió antes de congelar el
código y antes del examen. Ningún código de ÉTER-21 ha leído etiquetas de B, C o D; la exposición accidental y limitada
de D del 18 dic está declarada en §6.3 y no motivó este cambio.
El código deberá auditarse contra esta v0.10 antes de su congelación (§10 paso 3).
Ningún examen podrá comenzar hasta completar esa verificación.
Al aprobarse se congela con el SHA-256 de este archivo exacto (LF, sin salto final) y se publica en GitHub. Después de
congelada, cualquier cambio es una versión nueva con su propio hash.

### Nota de origen (leer primero)
- La v0.1 (15 dic 2026, SHA-256 672bbe9ba465e416befc7f4828e101cd8eaeb3d1ddf26d6d319cbc4f25ae5f05) planteó la pregunta,
  los cuatro modelos y las tres comparaciones.
- La v0.2 (18 dic 2026, SHA-256 66a9b3d543b5efc44b96e100a10f490643f713b586d9d14787c148debd44b23b) resolvió los siete
  puntos del teatrero. Su dictamen del 18 dic: APROBADO CON CORRECCIONES, NO CONGELABLE. Dos bloqueantes (estadística
  propia; orden de congelación y validación) y correcciones en los puntos 1, 4, 6, 7 y en la advertencia sobre C.
- La v0.3 (18 dic 2026, SHA-256 1bd807521f53030ecce1e5c0c98f1650d683648c9058898167870c8b2c95b1a2) aplicó ese dictamen.
  El teatrero la aprobó como congelable el 18 dic y quedó publicada en GitHub (commit
  0baa2ce6919039e802ba93aa7eef9b3a9356e992).
- **La v0.4 a la v0.7 son una enmienda quirúrgica de custodia.** Después de congelar la v0.3 hubo una exposición accidental y
  limitada de metadatos de D (§6.3). Dictamen del teatrero del 18 dic 2026: opción (b), excluir HoveringDrone del examen
  confirmatorio y conservar D como examen principal con las otras ocho unidades.
- La v0.7 NO cambia la hipótesis, la arquitectura, los objetivos, los controles, las semillas, el presupuesto, el
  procedimiento de puntaje ni las reglas de comparación. Solo cambia la población confirmatoria de D y los valores que
  dependen matemáticamente de n.
- **Código ya escrito (declarado):** tras congelar la v0.3, y siguiendo su §10 paso 3, se escribieron eter21.py y
  valida21.py, y corre la validación técnica solo con MIMII. Nada de ese código usa D ni la lista de unidades de D. Antes
  de congelar el código se audita contra esta v0.10 (§10 paso 3).
- **La v0.7** (SHA-256 5c52c1b6e01bba5c0a3304039b74e270e3b591bbeafb0078d32c0074613cda60) fue aprobada por el teatrero,
  congelada el 21 dic 2026 y publicada en GitHub (commit 2bd3a89ca750198ed4267bf3ae7fdfba448cca82). Se conserva íntegra
  como antecedente en experimentos/21/regla-v0-7.md.
- **Código escrito después de la v0.7 (declarado):** manifiestos21.py, examen21.py, evaluar21.py, congelar21.py y
  verificar21.py. De D solo se han usado los clips y atributos de entrenamiento y `ground_truth_domain`, como permite el
  §6.1. evaluar21.py solo se ha probado con puntajes y etiquetas falsos.
- **Por qué existe la v0.8.** Dictamen del teatrero del 21 dic 2026: acepta la definición de «IC ancho» y exige una
  versión nueva, porque determina cuándo un resultado se clasifica como FALLA y cuándo como INCONCLUSO.
- **Qué NO cambia la v0.8:** los cuatro requisitos de R1, R2 y R3, los demás umbrales, la hipótesis, la arquitectura, los
  objetivos, los controles, las semillas, los datos, la población confirmatoria, el presupuesto y la frontera de
  etiquetas. La definición nunca convierte un «no pasa» en «pasa».
- **Acta vigente:** las interpretaciones de `auditoria21.md` (SHA-256
  9a8af4950f7344765480f2d27aa13e3fff226fc3f7a9d79befb1b87195a50c96) sobre las etiquetas de B, la medición de R5 y la
  corrección del NaN siguen aplicando igual a esta v0.10.
- **La v0.8** (SHA-256 4a8464ddfad1e6ea163c934ddad05dedc2480d951bc4c6d7fc96ef4fe9e8c15a) se publicó en GitHub (commit
  7f22b6b) y se conserva íntegra. Ningún código se congeló ni se examinó con ella.
- **La v0.9** (21 dic 2026, SHA-256 597d22872ca5ea58446d33ca39466733011c40c1bf2c3e75a7d53fd96ff524a9) propuso la barrera.
  Dictamen del teatrero: aceptada en principio, con condiciones sobre fases, descriptores heredados, procesos secundarios,
  `strace -f` y conservación del registro. La v0.10 las incorpora en el §10.2. La v0.9 nunca se congeló.
- **Qué NO cambia la v0.10:** nada de lo que decide un resultado. Requisitos, umbrales, clasificación del §8.0, modelos,
  semillas, datos, población confirmatoria, presupuesto y tabla de etiquetas del §10.1 quedan idénticos a la v0.8.
- Es un documento autosuficiente. Donde dice "igual que ÉTER-19 §X", rige el texto literal de la regla v3.2 congelada
  de ÉTER-19 (repositorio fermadeincolombia/eter, experimentos/19/regla-v3-2.md).

### Qué cambió frente a la v0.3 (v0.4 y v0.5)
| Cambio | Dónde quedó |
|---|---|
| Desviación de custodia documentada, con el acta y su SHA-256 | §6.3 |
| HoveringDrone fuera del examen confirmatorio; seguimiento descriptivo | §6, §6.1, §6.3 |
| D decide con 8 unidades: n esperado = 8, t(0,975; 7), conteo ⌈5·8/7⌉ = 6 | §7.1 |
| Redacción de las conclusiones con ocho máquinas | §8.1 |
| Declaración de custodia fijada para el informe | §6.3 |
| Decisiones cerradas | §13 |
| v0.5: el encabezado describe el orden real (regla v0.3 → código → enmienda) | encabezado |
| v0.5: el paso 3 reconoce el código existente y fija su auditoría | §10 paso 3 |
| v0.5: frontera entre los atributos de entrenamiento permitidos y `ground_truth_attributes` prohibido | §6.1, §10 paso 7 |
| v0.6: la potencia declarada dice 8 máquinas confirmatorias | §7 |
| v0.6: custodia temporal de las etiquetas de B y C, también las que van en el nombre del archivo | §10 pasos 3 y 7 |
| v0.7: una sola frontera de etiquetas por conjunto (A, B, C, D), igual en los pasos 3, 7 y 9 y en el §11 | §10.1, §10, §11, §7.1 |
| v0.8: definición de «IC ancho» y clasificación PASA / INCONCLUSO / FALLA | §8.0, §5, §7, §8.1, §13 |
| v0.8: la auditoría del código comprueba esa clasificación y las dos guardas de examen19.py | §10 paso 3 (h, i) |
| v0.10: barrera de lectura por lista permitida; el candado de examen19.py deja de contar como barrera | §10 pasos 3 (i) y 7, §10.2 |
- v0.4 (18 dic 2026, SHA-256 a38cc9b92466f9d4caab2e219a39802fbc0c1c18cf3477bd7f6513306634fe3f): dictamen del teatrero
  "aprobable con dos correcciones" (orden temporal y custodia de atributos). Nunca se congeló.
- v0.5 (18 dic 2026, SHA-256 1f139fd4e901327fa0c250128bae7180572aaf57c8c7a0b8baf3f87a747e6161): dictamen del teatrero
  "aprobada con una corrección pendiente". Nunca se congeló.
- v0.6 (18 dic 2026, SHA-256 0f87f5b1b398eeff0d12439a70340061761e6207b1de6d2e0cf178574e250052): dictamen del teatrero
  "aprobada con una corrección pendiente" (cronología de etiquetas de A, B y C). Nunca se congeló.

### Historial
- v0.2 → v0.3: LN₀ y EMA (§2.3), cuatro categorías de parámetros (§4.1), §7.1 propia, máquina y tope (§9), R5 en el
  examen que decide (§8), orden de §10, huella en §11, DCASE 2024 como examen principal (§6.1), licencia de MIMII (§6).

## Antecedente (resultado oficial de ÉTER-19, 11 dic 2026)
Puntajes sellados (sha256 cb616250ae37ab6eaeaf799d03db09b4b3736a4f49392248e36ed8b88523e169), evaluado una vez.
Veredicto 1: FALLA. En las 7 máquinas nunca vistas de DCASE 2023, F − C ancho = +0,21 AUC (IC entre máquinas −1,11 a
+1,54). Ahí todos los modelos quedan entre 53,6 y 56,9: apenas sobre el azar. En MIMII, F = 85,5. R8: entrenar los
osciladores equivale a dejarlos fijos. Esta regla no reinterpreta ese resultado.

## Pregunta
Con un oído aprendido solo en MIMII y la huella de 30 sanos por máquina nueva: ¿cambia la detección en máquinas nunca
vistas si el modelo, en vez de predecir el cuadro mel siguiente, predice la REPRESENTACIÓN LATENTE del cuadro
siguiente? ¿Y la memoria resonante aporta dentro de ese objetivo latente?

## 1. Lo que se hereda sin cambios
- Audio, espectro mel de 64 bandas, formato de archivo y rechazos: ÉTER-19 A.1.
- Selección de MIMII (90 sanos, 60 fallas), reemplazos deterministas y partición 30/30/30 por semilla: ÉTER-19 A.7-1.
- Normalización por banda con los 480 clips de ENTRENAR(s), congelada: ÉTER-19 A.7-2.
- Ventanas de contexto: 8 cuadros (i … i+7); el objetivo es el cuadro i+8.
- Entrenamiento: 20 épocas, lote 256, Adam 1e-3 con valores por defecto, sin recorte, dropout 0, CPU, 1 hilo.
- Osciladores: 32, sin acople, q = 0,5 + 0,48·sigmoide(q_raw), f = (0,02 + 0,43·sigmoide(f_raw))·π, kernel truncado
  en K = 311, memoria por FFT en doble precisión con relleno ≥ 2T (eter18.py, congelado en ÉTER-18).
- Manifiestos de huella y examen de B (DCASE 2021) y C (DCASE 2023): los MISMOS archivos de ÉTER-19, identificados por
  los sha256 publicados en congelado19.json. No se sortean de nuevo.

## 2. Arquitectura (punto 1)
Notación: x_t ∈ R^64 es el cuadro mel normalizado t. d = 64 en todos los modelos.

### 2.1 Tronco (encoder de contexto) f_θ
f_θ toma la ventana x_{t−7 … t} (y, en los modelos con memoria, la memoria causal del clip hasta t) y devuelve
h_t ∈ R^64: la salida del bloque Transformer en la última posición de la ventana, ANTES de cualquier cabeza.
- **Tronco resonante (B, C):** el de F de ÉTER-19: proyección de los osciladores (32 → 64), LayerNorm, puerta g de
  64 valores que arranca en 0, posicional en ceros, 1 bloque Transformer (d = 64, 4 cabezas, capa interna 112).
  Osciladores FIJOS (f y q congelados), como F; se justifica por R8 de ÉTER-19 (aprender = fijo).
- **Tronco no resonante (C-N):** idéntico al de C, con la memoria N de ÉTER-19 §4 (mismo q_j, energía igualada filtro
  a filtro, sin oscilación).
- **Tronco sin memoria (A):** el Transformer C ancho de ÉTER-19 (capa interna 146), sin cabeza.

### 2.2 Objetivo mel (B, la referencia)
x̂_{t+1} = W_h·h_t + b_h (cabeza lineal 64 → 64). Pérdida = media de (x̂_{t+1} − x_{t+1})². Es F de ÉTER-19 tal cual.

### 2.3 Objetivo latente (A, C, C-N): JEPA
- **LN₀ (normalización sin parámetros):** para v ∈ R^64,
  LN₀(v)_k = (v_k − v̄) / √(s² + ε), con v̄ = (1/64)·Σ_k v_k, s² = (1/64)·Σ_k (v_k − v̄)² (varianza poblacional,
  divisor 64) y ε = 1e-5. Sin escala ni sesgo aprendibles.
- **Encoder objetivo g_ξ:** copia del tronco f_θ (misma arquitectura). Produce el objetivo latente del cuadro siguiente
  aplicando el tronco a la ventana corrida un cuadro: z_{t+1} = LN₀(g_ξ(x_{t−6 … t+1})).
- **Predictor p_φ:** ẑ_{t+1} = W₂·GELU(W₁·h_t + b₁) + b₂, con W₁ ∈ R^{32×64}, W₂ ∈ R^{64×32}. Tiene 4.192 parámetros,
  frente a 4.160 de la cabeza mel de B: la diferencia es de 32 parámetros.
- **Pérdida:** L = media sobre el lote de (1/64)·‖ẑ_{t+1} − sg(z_{t+1})‖², donde sg = sin gradiente.
- **Gradientes:** solo θ (tronco) y φ (predictor) reciben gradiente. ξ nunca recibe gradiente.
- **Actualización EMA:** ξ arranca como copia exacta de los parámetros entrenables de θ. Después de cada paso del
  optimizador, para cada parámetro entrenable: ξ ← τ·ξ + (1 − τ)·θ, con τ = 0,996 FIJO (sin calendario).
- **Lo fijo no se mueve:** los osciladores congelados (f, q) y los kernels de N son IDÉNTICOS en f_θ y g_ξ, son el mismo
  objeto en memoria, y la EMA no los toca.
- **Al examinar:** se usan θ, φ y ξ finales, congelados.

### 2.4 Colapso (riesgo propio de JEPA; se mide, no se arregla)
- Al final de cada época, sobre un lote fijo de MIMII ENTRENAR (las primeras 2.048 ventanas en el orden del
  manifiesto): desviación estándar de cada dimensión de z a través de las ventanas; se publica la media de las 64.
- **Colapso declarado** si esa media es < 0,01 al final del entrenamiento. Se publican además el rango efectivo de z
  (exponencial de la entropía de los valores singulares normalizados) y la curva por época.
- Una corrida colapsada NO se repite ni se reentrena con otros valores: entra al examen tal como quedó y su colapso se
  informa junto a su AUC.

## 3. Huella latente (punto 2)
Igual que la huella de ÉTER-19 §1, cambiando la banda mel b por la dimensión latente k (k = 1 … 64):
- Error por cuadro: e[t, k] = (ẑ_{t+1, k} − z_{t+1, k})², para los cuadros con predicción.
- Huella de la unidad u con sus 30 clips de huella: m_c[k] = media de e[t, k] sobre los cuadros del clip c;
  μ_u[k] = media de los 30 m_c[k] (peso igual por clip); σ_u[k] = raíz de la media, sobre los 30 clips, de la media
  sobre t de (e[t, k] − μ_u[k])²; σ mínima 1e-6.
- Puntaje de un clip: S = media sobre t y k de (e[t, k] − μ_u[k]) / σ_u[k]. Más alto = más anómalo. Un puntaje por clip.
- **Qué conserva:** el perfil de error de predicción latente de ESA máquina sana, dimensión por dimensión. No conserva
  audio ni representaciones crudas.
- **Cómo se evita contaminarla con anomalías:** la huella solo usa 30 clips normales del dominio fuente, fijados en un
  manifiesto antes del examen (§6). Ningún clip de examen entra. La huella no cambia θ, φ, ξ, osciladores,
  normalización ni nada más: es SOLO μ_u y σ_u.
- En B (mel), la huella es la de ÉTER-19 §1 sin cambios.

### 3.1 L2 como métrica primaria (punto 3)
- Error latente = distancia euclídea al cuadrado entre ẑ_{t+1} y z_{t+1} en las 64 dimensiones, sin reducción
  dimensional: d = 64 ya es la dimensión del modelo.
- **Por qué L2:** es exactamente la pérdida con que se entrenó y z ya está normalizado por LN₀, así que la escala de
  las dimensiones es comparable. Es el mismo tipo de error (cuadrático por componente) que usa B en el espacio mel.
- **Alternativas (exploratorias, se publican, no deciden):** distancia coseno entre ẑ y z, y el error L2 sin
  estandarizar con la huella. No se cambia de métrica después de ver resultados.

## 4. Modelos y controles (punto 4)
| Modelo | Tronco | Objetivo | Para qué |
|---|---|---|---|
| B | resonante fijo | mel (§2.2) | referencia: F de ÉTER-19 |
| C | resonante fijo | latente (§2.3) | ÉTER-JEPA |
| C-N | memoria no resonante (N) | latente | ¿resonancia o solo memoria? |
| A | Transformer sin memoria (C ancho) | latente | JEPA pura |
- **Control negativo (exploratorio, no decide):** C₀ = C con el tronco y el predictor SIN entrenar (inicialización de
  la semilla, 0 épocas; ξ = θ inicial). Si C₀ da un AUC parecido al de C, lo que detecta C no viene de lo aprendido.

### 4.1 Categorías de parámetros y comparabilidad
Por modelo se cuentan y publican por separado:
1. **Optimizados por gradiente:** θ y φ (en B: θ y la cabeza mel).
2. **Actualizados por EMA:** ξ (solo A, C y C-N). No reciben gradiente, pero cambian durante el entrenamiento.
3. **Fijos:** osciladores congelados (B, C) y kernels de N (C-N). No cambian nunca.
4. **Total:** suma de 1, 2 y 3.
- **El margen de ±10 % se aplica SOLO a la categoría 1:** los optimizados por gradiente de A, C y C-N deben quedar
  dentro de ±10 % de los de B. Se miden en la validación técnica (§10 paso 4). Si alguno queda fuera, ALTO: se publica
  una versión nueva de la regla antes del examen; la arquitectura no se cambia en silencio.
- Toda conclusión dice "con una cantidad comparable de parámetros optimizados por gradiente". Nunca "del mismo tamaño"
  ni "con la misma capacidad": C tiene además el encoder objetivo (categoría 2).
- Se publican también operaciones por clip, memoria pico y tiempos de entrenamiento e inferencia.

## 5. Semillas
- Cinco semillas de examen: s ∈ {411, 412, 413, 414, 415}. No se reutilizan las 401–410 de ÉTER-19.
- Un sorteo de osciladores por semilla: semilla del generador = 5000 + 10·s + 1. B, C y C-N de la misma s comparten
  los mismos osciladores (C-N, sus q_j y energías).
- `torch.manual_seed(s)` justo antes de construir los módulos; orden de datos con `torch.randperm` por época.
- Corridas: 4 modelos × 5 semillas = 20 entrenamientos, más C₀ (5, sin entrenar). Ninguno se hace dos veces.
- Validación técnica: semillas 0 y 1, solo con MIMII (§10).
- No se agregan semillas si el intervalo sale ancho (§8.0): un resultado impreciso se declara inconcluso.

## 6. Datos
Unidad = una máquina o una sección de un tipo de máquina. Los clips nunca son unidades.
| Conjunto | Unidades | Papel |
|---|---|---|
| A. MIMII 6 dB | 16 | entrena el oído; réplica dentro de distribución; no decide |
| B. DCASE 2021 (gearbox, ToyTrain) | 6 | réplica, ya vista en ÉTER-18 y 19; no decide |
| C. DCASE 2023 evaluación, sección 00 | 7 | seguimiento sobre un conjunto ya expuesto (§6.2); no decide |
| D. DCASE 2024 evaluación, sección 00 | 8 + 1 | **examen principal: decide** con 8 unidades; HoveringDrone, solo seguimiento descriptivo (§6.3) |
- El oído se entrena solo con los 480 clips de ENTRENAR(s) de MIMII. Ningún audio de B, C o D entra al entrenamiento.
- **Licencias (solo investigación; no se redistribuyen audios ni derivados; nada va a Repuestify):**
  MIMII: CC BY-SA 4.0 (Zenodo oficial de Hitachi, DOI 10.5281/zenodo.3384388, versión public 1.0, publicado el 20 sep
  2019; consultado el 18 dic 2026). B y C: las de ÉTER-19 §6. D: se aplica la más restrictiva entre el registro de
  evaluación, el de entrenamiento adicional y la del repositorio de etiquetas (§6.1); el custodio registra URL, fecha y
  texto de cada una antes de congelar el código.

### 6.1 D: DCASE 2024 Tarea 2, examen principal
- **Unidades:** los 9 tipos de máquina de la evaluación (3DPrinter, AirCompressor, BrushlessMotor, HairDryer,
  HoveringDrone, RoboticArm, Scanner, ToothBrush, ToyCircuit), sección 00. Ningún modelo del laboratorio los ha
  usado. **Unidades confirmatorias: 8** (todas menos HoveringDrone). HoveringDrone se procesa igual (huella, examen,
  puntajes sellados), pero sus resultados se publican solo como seguimiento descriptivo, claramente identificado (§6.3).
- **Huella:** 30 clips normales del dominio FUENTE del conjunto de entrenamiento adicional de la unidad, elegidos como en
  ÉTER-19 §6 (estratos por atributo, cuota proporcional por mayor resto, sorteo con semilla 7719, mismas excepciones).
  Los 10 normales del dominio destino NO se usan. Manifiesto con los 30 nombres y su sha256 publicado ANTES del examen.
- **Frontera de los atributos (qué archivo se permite y cuáles se prohíben):**
  - **Permitido, solo para estratificar la huella:** el archivo `attributes_00.csv` que viene DENTRO del zip oficial de
    la unidad en el registro de Zenodo de entrenamiento adicional de DCASE 2024 (registro 11259435, descargado el 18 dic
    2026 y anotado en `~/lab21/descargas21.json`). Se identifica por su ruta dentro del zip y su sha256, que van al
    manifiesto antes del examen. Solo se usan sus filas que nombran clips de la carpeta de ENTRENAMIENTO de la unidad,
    que son todos normales. Si el archivo trae alguna fila que nombre un clip de prueba, o alguna columna de estado
    normal/anómalo, ALTO: no se usa y la huella se sortea sin estratos (sorteo simple con 7719, ÉTER-19 §6).
  - **Prohibido siempre:** cualquier archivo de una carpeta `ground_truth_attributes` (del repositorio evaluador o de
    cualquier otro), cualquier `*_test_correspondence.csv` o `*_train_correspondence.csv`, cualquier `eval_data_list*`,
    y cualquier archivo de atributos de los clips de prueba. Son archivos distintos del permitido: vienen de repositorios
    de etiquetas o listas de evaluación, no del zip oficial de entrenamiento.
  - En C, la huella es la de los manifiestos ya congelados de ÉTER-19; no se lee ningún archivo de atributos nuevo.
- **Examen:** los clips de prueba del dominio FUENTE (por diseño, 50 normales y 50 anómalos por unidad). El dominio
  destino no entra al examen principal.
- **Por qué solo fuente (y no la mezcla de dominios que sugirió el teatrero):** la huella sale solo del dominio fuente;
  mezclar dominios agregaría el cambio de dominio, que esta pregunta no estudia y que ÉTER-19 excluyó. Así D y C se
  examinan igual. El AUC sobre la mezcla de ambos dominios se calcula y se publica como **exploratorio**: no decide.
- **Fuente de las etiquetas:** repositorio oficial del organizador, github.com/nttcslab/dcase2024_task2_evaluator
  (carpetas `ground_truth_domain`, `ground_truth_data`, `ground_truth_attributes`). Se registran el commit exacto y el
  sha256 de cada archivo usado. Si esa fuente no puede verificarse como oficial antes de congelar el código, D no
  decide y se publica una versión nueva de la regla.
- **Custodia de los metadatos de D (tres archivos, tres usos, como ÉTER-19 §6):**
  | Archivo | Cuándo se descarga y se lee | Para qué |
  |---|---|---|
  | `ground_truth_domain` | antes del examen | SOLO para escoger qué clips de prueba son del dominio fuente |
  | `ground_truth_data` (normal/anómalo) | SOLO después de publicar el sha256 de los puntajes | calcular el AUC |
  | `ground_truth_attributes` | nunca | no se usa |
  Antes de sellar los puntajes, en el disco del laboratorio solo existe `ground_truth_domain` de D: se descarga ese
  archivo, no el repositorio completo. `ground_truth_data` se descarga después del sellado y su sha256 queda en el acta.

### 6.2 C ya fue expuesto en ÉTER-19 (advertencia del teatrero)
- Las 7 máquinas de C, sus clips y sus etiquetas ya se usaron y se leyeron en ÉTER-19. **C no es un examen virgen.**
  En ÉTER-21 es un **seguimiento** y así se titula en los resultados. No decide ningún veredicto.

### 6.3 Desviación de custodia de D (18 dic 2026)
- **Evidencia:** "Acta de desviación de custodia (ÉTER-21, D = DCASE 2024 Tarea 2)", en `~/lab21/custodia21.md` de
  lab18 y su copia idéntica en el PC del custodio; SHA-256 del archivo
  0b66a12a80bbe19b75d5b5dc37e4d45e78b143d694a4aae479f6701ab6db17e0. Incluye el anexo con el sha256 de los 170 archivos
  del repositorio donde estaban los metadatos. El acta y su anexo se conservan; no se borra ni se reconstruye el
  historial.
- **Qué se expuso:** en un repositorio de ejemplo de los organizadores, clonado en lab18 el 6 dic 2026 para ÉTER-19,
  había metadatos de la evaluación de 2024. El 18 dic, al inventariarlo, se leyeron dos correspondencias de clips
  anómalos del dominio fuente de HoveringDrone (números 0001 y 0002, con sus atributos originales) y se obtuvieron
  conteos agregados de etiquetas (900 líneas con "anomaly" en una lista de la evaluación de 2024). No se leyeron
  etiquetas individuales de las otras unidades.
- **Qué no pasó:** nada de lo leído entró al código ni a ningún puntaje; el acta se escribió antes de existir código de
  modelos de ÉTER-21; ÉTER-19 solo listó nombres de ese repositorio, sin abrir archivos de 2024.
- **Decisión (cerrada antes del examen):** HoveringDrone queda fuera del análisis confirmatorio por la exposición de
  etiquetas, no por ningún resultado. No se vuelve a incluir si sus resultados son favorables, ni se excluye otra unidad
  por ningún motivo posterior.
- **Declaración de custodia que va en todo informe:** "Antes de la implementación de los modelos y de la generación de
  puntuaciones, se produjo una exposición accidental y limitada de metadatos de DCASE 2024. La exposición incluyó dos
  correspondencias identificadas como anómalas de HoveringDrone y conteos agregados de etiquetas. No se encontró evidencia
  de que esta información se utilizara para modificar la arquitectura, los hiperparámetros o los criterios de evaluación.
  Por precaución, HoveringDrone fue excluido del análisis confirmatorio." Prohibido escribir que D nunca fue consultado.
- Los archivos expuestos salieron de lab18 bajo custodia (copia verificada por sha256 en el PC del custodio).

## 7. Estadística (punto 5)
- **Unidad experimental:** la máquina o sección. Ni el clip ni la semilla son unidades.
- **Métrica:** AUC por unidad (×100), un puntaje por clip.
- **Δ_u:** para cada unidad, promedio sobre las 5 semillas de la diferencia pareada (misma s): C − B, C − A, C − C-N.
- **Entre máquinas (decide):** media de los n Δ_u; IC 95 % = media ± t(0,975; n−1)·DE/√n (DE muestral).
- **Estabilidad por semillas:** para cada s, promedio sobre las n unidades de la diferencia → 5 valores;
  IC 95 % = media ± t(0,975; 4)·DE/√5.
- **Conteo:** unidades con Δ_u > 0.
- **Multiplicidad:** gatekeeping fijo H1 → H2 → H3, cada una al 5 % bilateral solo si pasó la anterior; si una falla,
  las siguientes son exploratorias.
- **Potencia (declarada):** con 5 semillas y 8 máquinas confirmatorias, el IC entre máquinas puede ser ancho. IC ancho
  (definido en §8.0) → INCONCLUSO. (R5 sigue midiéndose en las 9 unidades de D: no usa etiquetas.)
- **Fallas:** NaN o divergencia = resultado (AUC 50 en todas sus unidades). Fallas técnicas: hasta 2 repeticiones con
  la misma semilla, registradas; a la tercera, la corrida cuenta como AUC 50.

### 7.1 Unidades válidas (regla propia de ÉTER-21, fijada antes de abrir resultados)
1. **Unidad válida:** al abrir `ground_truth_data` (§10 paso 9), una de las 8 unidades confirmatorias de D es válida si
   su examen elegible (§6.1)
   tiene al menos 1 clip normal y al menos 1 anómalo. Depende SOLO de las etiquetas, no de ningún modelo ni semilla.
   El conjunto de unidades válidas de D se llama V y tiene n unidades (lo esperado por diseño: n = 8). HoveringDrone
   nunca entra en V.
2. **Un solo V:** el mismo V se usa para todos los modelos, semillas, comparaciones (R1–R3) y salvaguardas que usan
   etiquetas (R4).
3. **Fuera de V:** la unidad se publica como "AUC no calculable" y no entra en ningún cálculo de §7 ni §8.
4. **Medias entre máquinas:** sobre exactamente las n unidades de V, con n − 1 grados de libertad: t(0,975; n−1).
   Con n = 8: t(0,975; 7).
5. **Análisis por semilla:** promedian sobre exactamente las mismas n unidades de V (siguen siendo 5 valores y
   t(0,975; 4)).
6. **Conteo de R1, R2 y R3:** Δ_u > 0 en al menos ⌈5·n/7⌉ de las n unidades (n = 8 → 6; n = 7 → 5;
   n = 6 → 5; n = 5 → 4).
7. **Si n < 5:** no hay veredicto confirmatorio. Se escribe "Examen en D inconcluso: solo n unidades con AUC
   calculable". R4 se publica solo como descripción.
8. **Lo que no usa etiquetas** (R5 costo, R6 colapso, conteos de parámetros) se calcula siempre con las 9 unidades de
   D o con MIMII, sea cual sea n.
9. **HoveringDrone:** sus AUC y comparaciones se publican aparte, como seguimiento descriptivo, sin intervalos
   confirmatorios ni conteos.
10. **Réplicas y seguimiento:** A, B y C usan cada uno su propio conjunto de unidades válidas con el mismo criterio del
   punto 1 (C: el V de ÉTER-19 §7.1). Es una regla solo para los análisis descriptivos, que se calculan en el paso 9,
   después del sellado (§10.1). Se publican como descripción; no deciden y sus etiquetas no intervienen en ninguna
   decisión anterior al examen.

## 8. Reglas de decisión (en D, sobre las n unidades de V)
### 8.0 Cómo se clasifica cada comparación: PASA, INCONCLUSO o FALLA
Se aplica a R1 y, cuando sean confirmatorias, a R2 y R3. Se usa el IC 95 % entre máquinas de §7, sin redondear.
1. **PASA:** cumple los cuatro requisitos de la comparación.
2. **INCONCLUSO (IC ancho):** no pasa y el IC incluye a la vez el 0 y el +1, es decir, límite inferior ≤ 0 y límite
   superior ≥ +1. Los datos no distinguen entre ningún efecto (0) y el efecto mínimo exigido (+1).
3. **FALLA:** no pasa y el IC no incluye a la vez el 0 y el +1.
- INCONCLUSO cuenta como «no pasó»: las comparaciones siguientes del gatekeeping (§7) quedan exploratorias.
- Con n < 5 rige §7.1 punto 7: no hay veredicto confirmatorio y no se aplica esta clasificación.
- **Antecedente declarado:** en ÉTER-19 el IC entre máquinas fue −1,11 a +1,54 y el resultado se publicó como FALLA.
  Sigue siendo FALLA: esta definición no se aplica hacia atrás.

**Confirmatorias:**
- **R1 (H1) El objetivo latente cambia la detección:** C − B: media ≥ +1; IC entre máquinas con límite inferior > 0;
  IC por semillas con límite inferior > 0; Δ_u > 0 en al menos ⌈5·n/7⌉ de n.
- **R2 (H2) La resonancia aporta en el objetivo latente:** C − A: los mismos cuatro requisitos.
- **R3 (H3) Es la resonancia y no solo la memoria:** C − C-N: los mismos cuatro requisitos.
**Salvaguardas (se informan aparte; nunca rescatan ni borran una H):**
- **R4 No daña:** en ninguna unidad de V el promedio de C queda más de 5 puntos por debajo del de B.
- **R5 Costo de uso:** max_C ≤ 2 × max_B en tiempo de inferencia por clip. Se mide como ÉTER-19 A.8, pero EN D:
  corridas C(411) y B(411); para cada una de las 9 unidades de D, en el orden del manifiesto de examen, los 3 primeros
  clips son calentamiento y los 20 siguientes se miden: 9 × 20 = 180 mediciones por modelo, los MISMOS clips para
  ambos, mismo hilo, misma máquina, mismo proceso, sin otros trabajos. C necesita dos pasadas (θ y ξ): ambas entran en
  el reloj. Se publican además mediana, p90 y memoria pico.
- **R6 Colapso:** cuántas corridas de A, C y C-N colapsaron (§2.4). Si colapsa más de 1 de las 5 de un modelo, toda
  conclusión sobre ese modelo se escribe "con colapso en k de 5 corridas".
**Réplicas y seguimiento (no deciden):** todas las comparaciones en A, B y C.

### 8.1 Conclusiones (redacción fijada antes)
- Pasa R1: "En ocho máquinas nunca vistas de la evaluación de DCASE 2024 (dominio fuente), predecir la
  representación latente del cuadro siguiente mejoró la detección frente a predecir el cuadro mel, con la misma memoria
  resonante y una cantidad comparable de parámetros optimizados por gradiente, conforme a los criterios
  predefinidos. Una novena máquina, HoveringDrone, se excluyó del análisis confirmatorio por una exposición de
  custodia previa al examen." (Si n < 8, "en las n máquinas con AUC calculable", nombrando las que quedaron fuera.)
- Falla R1: "No se demostró que predecir en el espacio latente mejore la detección en máquinas nunca vistas frente a
  predecir el cuadro mel." R2 y R3 pasan a exploratorias.
- Pasa R1, falla R2: "…no se demostró que la memoria resonante aporte dentro del objetivo latente frente a una JEPA sin
  memoria."
- Pasan R1 y R2, falla R3: "…no se demostró que el aporte sea de la resonancia y no de tener memoria."
- Las frases de falla de arriba se usan solo cuando la clasificación es FALLA (§8.0).
- INCONCLUSO en R1: "Resultado inconcluso: el intervalo entre máquinas incluye a la vez ningún efecto (0) y el efecto
  mínimo exigido (+1), así que estos datos no permiten decidir si predecir en el espacio latente mejora la detección
  frente a predecir el cuadro mel." R2 y R3 pasan a exploratorias.
- INCONCLUSO en R2 o R3, si son confirmatorias: la misma frase, con su comparación (C − A: el aporte de la memoria
  resonante; C − C-N: el aporte de la resonancia y no solo de la memoria). Si es R2, R3 pasa a exploratoria.
- En los tres casos se publican la media y el IC. n < 5: §7.1 punto 7.
- Los resultados en C se titulan siempre "seguimiento sobre un conjunto ya usado en ÉTER-19".
- Prohibido llamar a ÉTER "una JEPA" o a C "ÉTER mejorado" si R1 no pasa.

## 9. Presupuesto y comparabilidad (punto 6)
- Mismo número de épocas, lote, optimizador, ventanas y datos para los cuatro modelos. Comparabilidad de parámetros:
  §4.1.
- **Máquina:** Azure Standard D8s_v6 (8 vCPU, 32 GB de RAM, solo CPU), la configuración de lab18. Un hilo por proceso.
- **Tope:** USD 25 en total, incluidos VM, discos y almacenamiento. Es un techo, no una estimación.
- **Antes de empezar:** se registran región, precio por hora efectivo y costo previsto. Si el costo previsto supera el
  tope, no se inicia el examen.
- **Durante:** apagado automático programado y detención al alcanzar el tope. Se publica lo terminado, sin escoger
  corridas por sus resultados. Si no están completas las corridas que necesita R1–R3, no hay veredicto confirmatorio.
- Se publican: tiempo de entrenamiento por corrida, memoria pico, tiempos de inferencia y costo real en USD.

## 10. Orden de trabajo: regla, código, validación y examen (punto 7)
1. Cerrar esta regla (decisiones del teatrero resueltas).
2. Congelar la regla: publicar en GitHub este archivo y su SHA-256. Desde aquí ningún número de la regla cambia.
3. **Código: ya escrito bajo la v0.3; se audita contra esta v0.10.** eter21.py y valida21.py se escribieron el 18 dic
   2026 después de congelar la v0.3, como autorizaba su paso 3. No se reescriben. Importan sin editar eter16.py,
   eter18.py y el código de ÉTER-19 (mismos sha256 congelados); todo lo nuevo va en archivos nuevos. Antes del paso 6
   se hace una auditoría escrita del código contra esta v0.10, que comprueba como mínimo:
   (a) que el código respeta la frontera de etiquetas del §10.1 para cada conjunto: en A solo usa las etiquetas que
   el protocolo heredado de ÉTER-19 usa para preparar entrenamiento y validación; en B y C ninguna función (principal,
   auxiliar o de preparación) extrae ni usa etiquetas antes del sellado, tampoco las escritas en el nombre del
   archivo; en D solo lee `ground_truth_domain`;
   (b) que ninguna selección de unidades, clips o modelos depende de resultados;
   (c) que semillas, τ, ε, ancho del predictor, épocas y demás números coinciden con la regla;
   (d) que la validación técnica usa exclusivamente MIMII;
   (e) que los manifiestos de D se construyen con las 8 unidades confirmatorias más HoveringDrone como seguimiento;
   (f) que HoveringDrone no entra en ningún cálculo confirmatorio (V, intervalos, conteos, R1–R4);
   (g) que verificar21 impide el examen si existe `ground_truth_data` de C o D en el disco antes del sellado;
   (h) que evaluar21 clasifica según §8.0 y supera sus pruebas con datos falsos, incluido el caso n = 8;
   (i) que la barrera del §10.2 está activa en todos los procesos del examen y supera su prueba, sin ninguna vía que se
   escape; que `verificar` de examen19.py solo inspecciona código y no carga, consulta ni procesa etiquetas; y que
   `_open_con_candado` de examen19.py figura como aviso contra aperturas accidentales, no como barrera.
   La auditoría contra la v0.7 está en `~/lab21/auditoria21.md`, que no se modifica. La auditoría contra esta v0.10 se
   escribe en `~/lab21/auditoria21-b.md` con su sha256. Si encuentra algo que no cumple, se corrige el
   código (error de programación documentado) o, si es un número de la regla, ALTO y versión nueva de la regla.
4. **Validación técnica, solo con MIMII (A), semillas 0 y 1:** ejecución, formas, conteo de parámetros por categoría
   (§4.1), que ξ no reciba gradiente, que la EMA siga la fórmula y no toque lo fijo, LN₀, causalidad de la memoria,
   medición de colapso y medición de R5 de punta a punta con audio falso. Ningún audio de B, C o D.
5. En la validación solo se corrigen errores de programación documentados (qué, por qué, línea). NO se eligen τ, ancho
   del predictor, épocas, umbrales ni nada porque un modelo salga mejor o peor. Si la validación muestra que la
   arquitectura o el conteo de parámetros no cumplen lo predefinido: ALTO, se publica una versión nueva de la regla y
   se vuelve al paso 2.
6. Congelar código y entorno: SHA-256 del código y `pip freeze` en congelado21.json (como ÉTER-19 A.8); manifiestos
   de A, B, C y D con sus sha256; precio y región de la VM (§9).
7. **verificar21 (solo lee):** lo de verificar19 (ÉTER-19 A.10) más: 20 entrenamientos + 5 de C₀; τ = 0,996; ancho del
   predictor 32; ε de LN₀ = 1e-5; ±10 % de la categoría 1; en el disco no existe `ground_truth_data` de D ni de C
   antes del sellado; ningún archivo de etiquetas de B está en el disco; la frontera del §10.1 se cumple en el código
   (ninguna función toca etiquetas de B, C o D antes del paso 9, incluidas las de nombres de archivo); en el disco no existe ningún archivo prohibido del §6.1 (frontera de los atributos); el
   `attributes_00.csv` usado en cada unidad de D tiene el sha256 del manifiesto y solo nombra clips de entrenamiento;
   HoveringDrone no figura en V ni en ningún cálculo confirmatorio; la barrera del §10.2 está activa y su prueba pasa
   completa. Un ROJO → ALTO, no hay examen.
8. **Examen, una sola vez, con todo en VERDE:** semillas 411–415; puntajes en puntajes21.json; se publica su SHA-256
   ANTES de leer etiquetas.
9. Solo entonces, en este orden y con la hora de cada lectura en la bitácora:
   (a) descargar `ground_truth_data` de D (registrar commit y sha256), fijar V y n (§7.1) y calcular el examen
   confirmatorio (R1–R6) y el seguimiento descriptivo de HoveringDrone;
   (b) devolver a lab18 el evaluador de DCASE 2023 desde la custodia (custodia21.md) y leer las etiquetas de C para su
   seguimiento descriptivo;
   (c) leer las etiquetas de B (de sus archivos o de los nombres de archivo) para su réplica descriptiva;
   (d) calcular las réplicas descriptivas en A con sus puntajes sellados;
   (e) publicarlo todo. Nada de (b), (c) ni (d) puede cambiar el veredicto de (a).

### 10.1 Frontera de etiquetas (una sola, para los pasos 3, 7 y 9 y el §11)
| Conjunto | Antes del sellado de los puntajes | Después del sellado (paso 9) |
|---|---|---|
| A. MIMII | Uso permitido de las etiquetas que el protocolo heredado de ÉTER-19 (A.7-1) necesita para seleccionar los clips y preparar entrenamiento y validación | Réplica descriptiva con los puntajes sellados |
| B. DCASE 2021 | Se conservan los audios y los manifiestos congelados de ÉTER-19 tal como están, nombres incluidos. Ninguna función extrae ni usa sus etiquetas | Se leen para la réplica descriptiva (paso 9c) |
| C. DCASE 2023 | Igual que B. Sus etiquetas ya se leyeron en ÉTER-19 (§6.2): lo que se protege es que el código de ÉTER-21 no las lea ni las use antes del sellado. `ground_truth_data` de C está fuera de lab18, bajo custodia | Se devuelve el evaluador y se leen para el seguimiento descriptivo (paso 9b) |
| D. DCASE 2024 | Solo `ground_truth_domain`, para escoger los clips del dominio fuente | Se descarga `ground_truth_data` y se calcula el examen confirmatorio (paso 9a) |
No se borran ni se renombran archivos heredados para esconder etiquetas: se controla cuándo se interpretan, sin alterar la
evidencia.

### 10.2 Barrera de lectura antes del sellado
1. **Primera protección, la ausencia:** los archivos de etiquetas de C y D no están en el disco (paso 7). Las etiquetas de
   B siguen dentro de sus archivos heredados; se protegen con el control A1 del acta, que esta barrera no reemplaza.
2. **Segunda protección, la lista permitida:** cada proceso del examen instala, después de importar las librerías y antes
   de leer cualquier dato, un gancho de auditoría de Python (`sys.addaudithook`), que no se puede quitar. Solo permite
   abrir los archivos de la lista de la fase en curso, las carpetas de librerías de Python, la carpeta de salida y una
   lista corta y publicada de archivos del sistema. Cualquier otra apertura detiene el programa.
3. **Listas por fase:** cada proceso declara sus fases en orden y la lista exacta de archivos de cada una, uno por uno, a
   partir de los manifiestos congelados. Nunca se autoriza una carpeta de datos completa. Se avanza de fase en un solo
   sentido: no se vuelve, no se salta y no se amplía una lista.
4. **Rutas y enlaces:** se compara la ruta real, después de resolver enlaces simbólicos. Un archivo de la carpeta de
   salida con más de un enlace duro se rechaza. `os.open` con ruta relativa se rechaza, porque podría traer `dir_fd`.
5. **Descriptores heredados:** al instalarse, la barrera revisa los descriptores abiertos. Si alguno permite leer
   una carpeta o un archivo no permitido, ALTO. Los que solo escriben (la bitácora del lanzador) se aceptan.
6. **Procesos secundarios:** quedan bloqueados los programas externos y los procesos nuevos que no heredarían la barrera
   (`subprocess`, `os.system`, `os.exec*`, `os.posix_spawn`, `multiprocessing` en modo spawn o forkserver). Un hijo
   creado por `fork` hereda la barrera. El lanzador solo inicia los procesos del examen y no lee datos.
7. **Prueba obligatoria, con archivos falsos y en lab18:** intenta deliberadamente las 10 vías que escaparon al candado de
   examen19.py y, además, enlaces duros, `numpy.load`, descriptores heredados, procesos secundarios, cambio de fase
   indebido y captura de la excepción. **Criterio:** todas las vías bloqueadas y el uso legítimo funcionando. Una sola que
   escape, o una vía que no se haya probado: ROJO y ALTO.
8. **Límite declarado:** el gancho no ve aperturas hechas por código nativo sin pasar por Python. `strace` no es una
   barrera: es evidencia independiente. Antes de congelar, un ensayo completo de los modelos A, B, C, C-N y C₀ con audio
   falso se corre bajo `strace -f`, que sigue los procesos secundarios y registra `open`, `openat`, `openat2` y `creat`.
   **Criterio:** después de instalada la barrera, cada apertura exitosa de un archivo regular vista por `strace` está en la
   lista permitida y en el registro de la barrera. Una sola diferencia sin explicar por escrito: ROJO y ALTO.
9. **Evidencia que se conserva:** cada proceso escribe en disco, a medida que ocurre, un registro de solo agregar con la
   fase, el resultado y la ruta real de cada apertura. Los registros del examen, el del ensayo bajo `strace -f` y la salida
   de la prueba se conservan; sus SHA-256 se publican, los del examen junto al de los puntajes.
10. evaluar21.py queda fuera de la barrera porque solo corre después del sellado (paso 9) y exige el SHA-256 publicado.

## 11. Condiciones de invalidez
El experimento se declara INVÁLIDO, y se publica como tal, si ocurre cualquiera de estas:
- se cambia un modelo, objetivo, métrica, semilla, umbral o criterio después de ver un resultado de B, C o D;
- se reentrena selectivamente una corrida por mal resultado o por colapso;
- se usa algún audio o etiqueta de B, C o D para entrenar pesos, para la normalización global por banda, para elegir
  hiperparámetros, para cambiar osciladores o para elegir modelos o unidades;
- se abre `ground_truth_data` de D o C, o se extraen o usan etiquetas de B, C o D (también desde nombres de archivo),
  antes de publicar el sha256 de los puntajes, contra la frontera del §10.1;
- el código que corre el examen no coincide con el hash congelado.
**Lo que SÍ está permitido y exige el §3:** usar los 30 clips sanos de huella de cada unidad exclusivamente para
calcular μ_u y σ_u. Eso no es normalizar ni entrenar.

## 12. Resultados negativos
Todo resultado (positivo, negativo, inconcluso o inválido) se publica completo, con el mismo detalle.

## 13. Decisiones cerradas en esta versión
1. DCASE 2024 es el examen principal con 8 unidades confirmatorias; HoveringDrone, seguimiento descriptivo por la
   desviación de custodia (§6.3); DCASE 2023 es seguimiento (§6).
2. Máquina D8s_v6 y tope de USD 25 (§9).
3. Licencia de MIMII: CC BY-SA 4.0, documentada (§6).
4. «IC ancho» = el IC entre máquinas incluye a la vez el 0 y el +1 (§8.0). Dictamen del teatrero, 21 dic 2026.
5. La protección exigida antes del sellado es la del §10.2, no el candado heredado de examen19.py.
Única diferencia con la propuesta del teatrero: el examen principal de D usa solo el dominio fuente, y la mezcla de
dominios queda como exploratoria (§6.1, con su razón).