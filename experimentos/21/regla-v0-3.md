# Laboratorio ÉTER-21 (ÉTER-JEPA): ¿predecir en el espacio latente ayuda a generalizar a máquinas nunca vistas?
## REGLA v0.3 (candidata) — 18 dic 2026

Esta regla se cierra y se congela ANTES de escribir cualquier código de modelos. El orden completo está en el §10.
Al aprobarse se congela con el SHA-256 de este archivo exacto (LF, sin salto final) y se publica en GitHub. Después de
congelada, cualquier cambio es una versión nueva con su propio hash.

### Nota de origen (leer primero)
- La v0.1 (15 dic 2026, SHA-256 672bbe9ba465e416befc7f4828e101cd8eaeb3d1ddf26d6d319cbc4f25ae5f05) planteó la pregunta,
  los cuatro modelos y las tres comparaciones.
- La v0.2 (18 dic 2026, SHA-256 66a9b3d543b5efc44b96e100a10f490643f713b586d9d14787c148debd44b23b) resolvió los siete
  puntos del teatrero. Su dictamen del 18 dic: APROBADO CON CORRECCIONES, NO CONGELABLE. Dos bloqueantes (estadística
  propia; orden de congelación y validación) y correcciones en los puntos 1, 4, 6, 7 y en la advertencia sobre C.
- Esta v0.3 aplica ese dictamen. No cambia la hipótesis, las tres comparaciones, las cinco semillas, la pérdida, τ ni
  el predictor.
- Es un documento autosuficiente. Donde dice "igual que ÉTER-19 §X", rige el texto literal de la regla v3.2 congelada
  de ÉTER-19 (repositorio fermadeincolombia/eter, experimentos/19/regla-v3-2.md).

### Qué cambió frente a la v0.2
| # | Dictamen del teatrero | Dónde quedó |
|---|---|---|
| 1 | Definir LN₀ con varianza poblacional y épsilon; la EMA no toca lo fijo | §2.3 |
| 4 | ξ no es "congelado": cuatro categorías de parámetros; ±10 % sobre los optimizados por gradiente | §4.1 |
| 5 | BLOQUEANTE: §7.1 propia de unidades válidas | §7.1 |
| 6 | Máquina, tope en USD; R5 medido en el examen que decide | §9, §8 R5 |
| 7 | BLOQUEANTE: orden regla → código → validación → congelación de código → examen | §10 |
| 7 | La huella usa los 30 sanos; eso no es "normalizar" | §11 |
| adv. | DCASE 2024 como examen principal virgen; DCASE 2023 como seguimiento | §6.1, §6.2 |
| §13 | Licencia de MIMII cerrada documentalmente | §6 |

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
- No se agregan semillas si el intervalo sale ancho: un resultado impreciso se declara inconcluso.

## 6. Datos
Unidad = una máquina o una sección de un tipo de máquina. Los clips nunca son unidades.
| Conjunto | Unidades | Papel |
|---|---|---|
| A. MIMII 6 dB | 16 | entrena el oído; réplica dentro de distribución; no decide |
| B. DCASE 2021 (gearbox, ToyTrain) | 6 | réplica, ya vista en ÉTER-18 y 19; no decide |
| C. DCASE 2023 evaluación, sección 00 | 7 | seguimiento sobre un conjunto ya expuesto (§6.2); no decide |
| D. DCASE 2024 evaluación, sección 00 | 9 | **examen principal: decide** (§6.1) |
- El oído se entrena solo con los 480 clips de ENTRENAR(s) de MIMII. Ningún audio de B, C o D entra al entrenamiento.
- **Licencias (solo investigación; no se redistribuyen audios ni derivados; nada va a Repuestify):**
  MIMII: CC BY-SA 4.0 (Zenodo oficial de Hitachi, DOI 10.5281/zenodo.3384388, versión public 1.0, publicado el 20 sep
  2019; consultado el 18 dic 2026). B y C: las de ÉTER-19 §6. D: se aplica la más restrictiva entre el registro de
  evaluación, el de entrenamiento adicional y la del repositorio de etiquetas (§6.1); el custodio registra URL, fecha y
  texto de cada una antes de congelar el código.

### 6.1 D: DCASE 2024 Tarea 2, examen principal
- **Unidades:** los 9 tipos de máquina de la evaluación (3DPrinter, AirCompressor, BrushlessMotor, HairDryer,
  HoveringDrone, RoboticArm, Scanner, ToothBrush, ToyCircuit), sección 00. Nunca usados por el laboratorio.
- **Huella:** 30 clips normales del dominio FUENTE del conjunto de entrenamiento adicional de la unidad, elegidos como en
  ÉTER-19 §6 (estratos por atributo de `attributes_00.csv` de entrenamiento si existe, cuota proporcional por mayor
  resto, sorteo con semilla 7719, mismas excepciones). Los 10 normales del dominio destino NO se usan. Manifiesto con los
  30 nombres y su sha256 publicado ANTES del examen.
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
- **Potencia (declarada):** con 5 semillas y 9 máquinas el IC entre máquinas puede ser ancho. IC ancho → INCONCLUSO.
- **Fallas:** NaN o divergencia = resultado (AUC 50 en todas sus unidades). Fallas técnicas: hasta 2 repeticiones con
  la misma semilla, registradas; a la tercera, la corrida cuenta como AUC 50.

### 7.1 Unidades válidas (regla propia de ÉTER-21, fijada antes de abrir resultados)
1. **Unidad válida:** al abrir `ground_truth_data` (§10 paso 9), una unidad de D es válida si su examen elegible (§6.1)
   tiene al menos 1 clip normal y al menos 1 anómalo. Depende SOLO de las etiquetas, no de ningún modelo ni semilla.
   El conjunto de unidades válidas de D se llama V y tiene n unidades (lo esperado por diseño: n = 9).
2. **Un solo V:** el mismo V se usa para todos los modelos, semillas, comparaciones (R1–R3) y salvaguardas que usan
   etiquetas (R4).
3. **Fuera de V:** la unidad se publica como "AUC no calculable" y no entra en ningún cálculo de §7 ni §8.
4. **Medias entre máquinas:** sobre exactamente las n unidades de V, con n − 1 grados de libertad: t(0,975; n−1).
   Con n = 9: t(0,975; 8).
5. **Análisis por semilla:** promedian sobre exactamente las mismas n unidades de V (siguen siendo 5 valores y
   t(0,975; 4)).
6. **Conteo de R1, R2 y R3:** Δ_u > 0 en al menos ⌈5·n/7⌉ de las n unidades (n = 9 → 7; n = 8 → 6; n = 7 → 5;
   n = 6 → 5; n = 5 → 4).
7. **Si n < 5:** no hay veredicto confirmatorio. Se escribe "Examen en D inconcluso: solo n unidades con AUC
   calculable". R4 se publica solo como descripción.
8. **Lo que no usa etiquetas** (R5 costo, R6 colapso, conteos de parámetros) se calcula siempre con las 9 unidades de
   D o con MIMII, sea cual sea n.
9. **Réplicas y seguimiento:** A, B y C usan cada uno su propio conjunto de unidades válidas con el mismo criterio del
   punto 1 (C: el V de ÉTER-19 §7.1). Se publican como descripción; no deciden.

## 8. Reglas de decisión (en D, sobre las n unidades de V)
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
- Pasa R1: "En las nueve máquinas nunca vistas de la evaluación de DCASE 2024 (dominio fuente), predecir la
  representación latente del cuadro siguiente mejoró la detección frente a predecir el cuadro mel, con la misma memoria
  resonante y una cantidad comparable de parámetros optimizados por gradiente, conforme a los criterios
  predefinidos." (Si n < 9, "en las n máquinas con AUC calculable", nombrando las que quedaron fuera.)
- Falla R1: "No se demostró que predecir en el espacio latente mejore la detección en máquinas nunca vistas frente a
  predecir el cuadro mel." R2 y R3 pasan a exploratorias.
- Pasa R1, falla R2: "…no se demostró que la memoria resonante aporte dentro del objetivo latente frente a una JEPA sin
  memoria."
- Pasan R1 y R2, falla R3: "…no se demostró que el aporte sea de la resonancia y no de tener memoria."
- IC entre máquinas ancho: "inconcluso". n < 5: §7.1 punto 7.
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
3. Escribir el código, con la regla congelada a la vista. Importa sin editar eter16.py y eter18.py (mismos sha256 de
   congelado18.json); todo lo nuevo va en archivos nuevos.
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
   antes del sellado. Un ROJO → ALTO, no hay examen.
8. **Examen, una sola vez, con todo en VERDE:** semillas 411–415; puntajes en puntajes21.json; se publica su SHA-256
   ANTES de leer etiquetas.
9. Solo entonces: descargar `ground_truth_data` de D (registrar commit y sha256), fijar V y n (§7.1), calcular todo y
   publicarlo.

## 11. Condiciones de invalidez
El experimento se declara INVÁLIDO, y se publica como tal, si ocurre cualquiera de estas:
- se cambia un modelo, objetivo, métrica, semilla, umbral o criterio después de ver un resultado de B, C o D;
- se reentrena selectivamente una corrida por mal resultado o por colapso;
- se usa algún audio o etiqueta de B, C o D para entrenar pesos, para la normalización global por banda, para elegir
  hiperparámetros, para cambiar osciladores o para elegir modelos o unidades;
- se abre `ground_truth_data` de D o C antes de publicar el sha256 de los puntajes;
- el código que corre el examen no coincide con el hash congelado.
**Lo que SÍ está permitido y exige el §3:** usar los 30 clips sanos de huella de cada unidad exclusivamente para
calcular μ_u y σ_u. Eso no es normalizar ni entrenar.

## 12. Resultados negativos
Todo resultado (positivo, negativo, inconcluso o inválido) se publica completo, con el mismo detalle.

## 13. Decisiones cerradas en esta versión
1. DCASE 2024 entra como examen principal (D, 9 unidades); DCASE 2023 pasa a seguimiento (§6).
2. Máquina D8s_v6 y tope de USD 25 (§9).
3. Licencia de MIMII: CC BY-SA 4.0, documentada (§6).
Única diferencia con la propuesta del teatrero: el examen principal de D usa solo el dominio fuente, y la mezcla de
dominios queda como exploratoria (§6.1, con su razón).