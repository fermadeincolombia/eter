# Laboratorio ÉTER-19: ¿qué produce la ventaja? Resonancia fija, aprendida o simple memoria
## REGLA v3.2 DE CIERRE + Anexo A (6 dic 2026, noche) — versión para congelar

v3.2 = v3.1 + las 4 correcciones finales del teatrero (6 dic, noche) + sus 2 observaciones dejadas por escrito.
**No cambia ningún umbral, modelo, margen ni la numeración R1–R8. No se reabre IDMT.**
Criterio de congelación (teatrero): otra persona debe poder ejecutarla sin preguntarle a nadie qué se quiso decir.
La versión final se publica en GitHub (fecha y sha256) ANTES de escribir el código nuevo del examen.

### Regla de cierre (v3.2)
Después de la v3.2 **no hay v3.3** salvo por una de estas dos causas: (a) una contradicción matemática dentro de la
regla, o (b) algo que el código no pueda cumplir literalmente. Cualquier otra observación se escribe en el informe
final como limitación, sin cambiar la regla. La validación técnica en MIMII (§10) puede empezar antes de congelar,
porque la regla ya lo permite: no toca B ni C.

### Qué cambió frente a la v3.1
| # | Punto del teatrero | Dónde quedó |
|---|---|---|
| 1 | Regla completa de n unidades válidas para TODAS las comparaciones y salvaguardas | §7.1 (y §6 remite allí) |
| 2 | Algoritmo determinista de reemplazo de archivos MIMII rechazados | A.7-1 |
| 3 | Alcance de R5: costo representativo de las arquitecturas, no de las 100 corridas | §8 R5, A.8 |
| 4 | Código heredado identificado por archivo y sha256, con lo que cada uno define | A.12, A.10 punto 10 |
| obs. | Mismo patrón de partición en las 16 unidades de MIMII: intencional | A.7-1 |
| obs. | Limitación de donantes de D-P: se menciona SIEMPRE en el informe | §5, §9 |

### Qué cambió de la v3 a la v3.1 (ya aprobado por el teatrero)
Selección exacta 90/60 de MIMII; no repetición dentro de cada semilla; dominio ≠ etiqueta en C; C y C ancho fuera del
bucle de sorteos; limitación de donantes D-P; R6 limitado a F − N; dos veredictos; WAV flotante y filtros mel;
medición de R5; parámetros entrenables en R1; entorno congelado; verificar19.

## La idea de Edwin
"Las máquinas no son iguales: cada una es como una huella digital. Un ingeniero educa el oído y, al escuchar, sabe
cuándo algo va mal."
- **Oído educado** = arquitectura y pesos, aprendidos SOLO con MIMII.
- **Huella** = cómo suena ESA máquina sana, calculada con 30 de sus sonidos sanos.
- ÉTER-19 prueba **adaptación con pocos ejemplos sanos en máquinas no vistas**. No es cero-shot ni cambio de dominio.
- Fuera del 19 (cada uno con su regla): evolución nueva→falla (intervalo P-F, edad, horas, temperatura), dominio
  destino de DCASE, una segunda familia externa (ÉTER-19b), voces, vibración, termografía, Calabi-Yau.

## Por qué existe
ÉTER-17 y 18 (examen reservado): la memoria resonante le gana al Transformer del mismo tamaño en MIMII (18: +3,0,
IC 2,4–3,5); entrenar los osciladores no aporta (85,56 vs 85,38 en MIMII; 62,66 vs 62,66 en DCASE 2021); en máquinas
nunca vistas la ventaja no se demostró (+1,1, IC −0,1–2,2).

## Pregunta
Con un oído aprendido solo en MIMII y la huella de 30 sanos de cada máquina nueva: ¿una memoria resonante FIJA escucha
mejor que un Transformer con un número comparable de parámetros entrenables, que una memoria del mismo tamaño que NO
oscila y que la misma memoria desacoplada del sonido juzgado? ¿Entrenar los osciladores equivale a dejarlos fijos?

## 1. La huella (qué hace y qué NO hace)
- **Pesos:** cada modelo se entrena UNA vez por corrida (F, L, N, D-P: por (s, r); C y C ancho: por s; ver §3) con los
  sanos de ENTRENAR de MIMII (A.7) y se congela. También se congela la normalización (A.7).
- **Error por cuadro:** con el modelo congelado, e[t, b] = (x̂[t, b] − x[t, b])², x normalizado (A.7), t = 8 … T−1
  (los 8 primeros cuadros no tienen predicción), b = 64 bandas.
- **Huella de una unidad u (por modelo y corrida):** con sus 30 clips de huella (§6): por clip c, m_c[b] = media de
  e[t, b] sobre sus cuadros; μ_u[b] = media de los 30 m_c[b] (cada clip pesa igual, sin importar su largo);
  σ_u[b] = raíz de la media sobre los 30 clips de [media sobre t de (e[t, b] − μ_u[b])²] (poblacional, peso igual por
  clip); σ mínima 1e-6.
- **Puntaje de un clip de examen:** S = media sobre t y b de (e[t, b] − μ_u[b]) / σ_u[b]. Más alto = más anómalo.
  Cada clip da UN puntaje (un clip largo no pesa más en el AUC). Orientación fija; un AUC < 50 se informa tal cual.
- **Prohibido:** que clips de huella o de examen (de A, B o C) cambien pesos, osciladores, LayerNorm, normalización,
  filtros, hiperparámetros, orientación del puntaje, selección de modelos o de unidades. La huella es SOLO μ_u y σ_u.
- Se publican además el error crudo y el AUC con él (información, no decide).

## 2. Modelos (parámetros ENTRENABLES dentro de ±10 %)
- **F (resonancia fija):** el R18 con f y q del sorteo r, CONGELADOS. (E, proyección, puerta, Transformer sí aprenden.)
- **L (resonancia aprendida):** el R18 tal cual; arranca del MISMO sorteo que F.
- **N (memoria sin oscilación):** emparejada filtro a filtro con F (§4).
- **D-P (desacople):** F con la memoria calculada sobre otro clip (§5).
- **C ancho:** el Transformer del 16 con la capa interna (dim_feedforward) agrandada. La ÚNICA dimensión que crece es
  esa; se elige el entero cuyo número de parámetros ENTRENABLES quede más cerca de los entrenables de F, y debe quedar
  dentro de ±10 % (se mide y fija antes de validar; si ningún entero cumple, ALTO). C ancho es un **control de
  capacidad entrenable**: no significa que F y C ancho tengan el mismo tamaño total (F tiene además osciladores
  congelados).
- **C:** el Transformer del 16 sin tocar (referencia, no decide).
Por modelo se publican por separado: entrenables, no entrenables (congelados), total, estados, operaciones por clip,
memoria pico y tiempo de inferencia. Igual número de entrenables NO significa igual capacidad ni igual costo.

## 3. Semillas y sorteos
s ∈ {401…410}; r ∈ {1, 2}; semilla del sorteo 5000 + 10·s + r.
| Modelo | Corridas | Qué comparte |
|---|---|---|
| F | 20 (s × r) | — |
| L | 20 | misma inicialización de osciladores que F(s, r) y misma s |
| N | 20 | q_j y energías de F(s, r), filtro a filtro; misma s |
| D-P | 20 | mismos osciladores de F(s, r); misma s; donantes del §5 |
| C ancho, C | 10 (UNA por s, fuera de los sorteos) | misma s; se comparan con el PROMEDIO de F(s,1) y F(s,2) |
Total: 4 × 20 + 2 × 10 = 100 entrenamientos. Ninguno se hace dos veces.

## 4. N, exactamente
Largo del kernel K = 311 cuadros (10 s), FIJO para F, L, N y D-P (h se trunca en K; con q ≤ 0,98 lo cortado es
< 0,2 % de la amplitud). Para cada filtro j de F con kernel h^F_j[k], k = 0…K−1:
- E_j = Σ_k h^F_j[k]² (después de truncar).
- h^N_j[k] = c_j · q_j^k, MISMO q_j de F, c_j = √(E_j / Σ_k q_j^{2k}). Normalización POR FILTRO.
- Si E_j < 1e-8: c_j = 0, se marca y se publica cuántos (en F y N).
- Todo lo demás idéntico (filtros, proyección, puerta, LayerNorm, FFT, cabeza).
- Se MIDEN y publican: distribuciones de q y f; energías; memoria efectiva (k donde la energía acumulada llega al 90 %);
  media y desviación de la salida de la memoria antes y después de LayerNorm y a la entrada de la puerta, en MIMII.

## 5. D-P, exactamente
Notación por filtro j: u_t = W_in·x_t; memoria m_t = Σ_k h_j[k]·u_{t−k}; y_t = Puerta(x_t, LayerNorm(m_t));
x̂_{t+1} = Cabeza(y_t).
- **D-P cambia SOLO m_t:** m^D_t = Σ_k h_j[k]·u^d_{t−k}, con u^d la entrada proyectada de un clip DONANTE d.
- **Del clip juzgado se conservan:** x_t en la puerta, el objetivo x_{t+1}, la cabeza, la huella y el puntaje.
- **Lo que se rompe:** que la memoria se calcule sobre el sonido juzgado. Entra contenido acústico del donante (MISMA
  máquina, sano). R3 solo permite concluir "la memoria debe calcularse sobre el sonido juzgado".
- **Largo:** donante más corto que el juzgado → se repite en ciclo; más largo → se toma desde el inicio.
- **Donante al entrenar (MIMII):** para cada clip de entrenamiento, otro de la MISMA unidad, por permutación sin puntos
  fijos con semilla 9000 + 10·s + r, fija para todas las épocas.
- **Donante en la HUELLA:** los 30 clips de huella de la unidad, en el orden del manifiesto (0…29).
  k = 1 + ((9700 + 10·s + r) mod 29), entre 1 y 29. El donante del clip i es el clip (i + k) mod 30. Nunca es el mismo
  clip (k ≠ 0). La huella de D-P se calcula CON esta intervención (misma operación que en el examen).
- **Donante en el EXAMEN:** UNO fijo por (unidad, s, r): el clip de huella número ((9500 + 10·s + r) mod 30). Nunca es un
  clip de examen. Se prefiere fijo para que el control no dependa de una elección ligada al clip examinado.
- **Limitación declarada:** en la huella cada clip recibe un donante distinto (30 donantes); en el examen todos los
  clips de la unidad reciben el mismo. La variabilidad de donantes de la huella y la del examen NO son idénticas. No se
  rediseña. **El informe final la menciona SIEMPRE junto a R3**, pase o falle.
- Los donantes dependen solo de (unidad, s, r) y del orden del manifiesto: NUNCA de la etiqueta del clip, de su
  anomalía ni de resultados de ningún modelo.
- Igual para todas las unidades. D-P se entrena con la intervención (no es solo un apagado al examinar).

## 6. Datos
Unidad = una máquina o una sección de un tipo de máquina. Los clips nunca son unidades.
- **A. MIMII** (16 unidades, 6 dB): entrena el oído; réplica dentro de distribución (no decide). Selección y partición
  en A.7-1.
- **B. DCASE 2021** gearbox y ToyTrain (6 unidades): ya visto en el 18 → réplica, no decide.
- **C. DCASE 2023, evaluación: 7 categorías** (Vacuum, ToyTank, ToyNscale, ToyDrone, bandsaw, grinder, shaker), sección
  00 = **7 unidades. Examen externo principal.** Huella: 30 normales de entrenamiento, SOLO dominio fuente. Examen:
  clips de prueba del dominio fuente (normales y anómalos). **Prohibido el dominio destino** (ni sus 10 normales ni sus
  clips de prueba).
- **Metadatos de C — tres archivos, tres usos distintos:**
  | Información | Cuándo se puede leer | Para qué |
  |---|---|---|
  | `ground_truth_domain` | ANTES del examen | SOLO para escoger qué clips de prueba son de dominio fuente. Nada más. |
  | `ground_truth_data` (normal/anómalo) | SOLO DESPUÉS de cerrar los puntajes (A.9 paso 3) | calcular el AUC |
  | `ground_truth_attributes` (atributos de prueba) | NUNCA | no se usa ni se publica |
  Usar el dominio para escoger el subconjunto que la regla ya define como elegible no es fuga de etiquetas: no dice
  qué clip es anómalo y no toca el modelo. Los atributos que sí se usan son los de `attributes_00.csv` de los archivos
  de ENTRENAMIENTO, solo para estratificar la huella.
- **Unidad sin AUC calculable:** se trata con la regla completa del §7.1.
- **IDMT-ISA-Electric-Engine:** se inventarió (montar19.py) y **se retira**: un solo estado por motor (engine1 good,
  engine2 broken, engine3 heavyload); no permite huella y examen en la misma máquina.
- **Selección de la huella (B y C):** (1) todos los normales elegibles de la unidad (C: fuente/entrenamiento; B: grupo
  "aprender" fijo del 18); (2) si hay attributes_00.csv, estratos por atributo, cuota proporcional a su frecuencia
  (redondeo por mayor resto); (3) dentro de cada estrato, sorteo con semilla 7719; (4) manifiesto con los 30 nombres y
  su sha256 publicado ANTES del examen. En B y C la huella y el examen son los MISMOS para todas las semillas y sorteos.
- **Excepciones de la huella (decididas ahora):** estrato con menos archivos que su cuota → lo que falta pasa al estrato
  más grande que tenga sobrantes; archivo ilegible o rechazado por formato (A.1) → se reemplaza por el siguiente del
  mismo sorteo (antes del examen, queda en el manifiesto); sin atributos → sorteo simple con 7719; unidad con < 30
  normales elegibles → la unidad se informa aparte y no cuenta (en C no ocurre: 990 por unidad). "Independencia no
  verificable" NUNCA saca una unidad ni impide aprobar: se informa.
- **Clip de examen ilegible o rechazado por formato (A.1):** se detecta al armar el manifiesto (sin leer etiquetas), se
  saca del examen y queda registrado con su motivo. No se reemplaza.
- **Separación por grabación original:** en A, B y C los nombres no permiten verificarla → se publica "independencia
  por grabación original no garantizada" y la conclusión se limita a eso.
- **No repetición de audios:** dentro de una misma corrida (s, r) ningún audio puede estar en dos grupos
  (entrenar / huella / examen), comprobado por sha256 → ALTO si aparece. **Entre semillas los 90 sanos de MIMII se
  vuelven a repartir A PROPÓSITO:** un clip que entrena en la semilla 401 puede ser huella en la 402. Eso está permitido
  y previsto; nadie debe borrar archivos por haberse usado en otra semilla.
- **Licencias (solo investigación; no se redistribuyen audios ni derivados; nada va a Repuestify):** C: metadatos de
  Zenodo cc-by-4.0, página CC BY-NC-SA → se aplica la más restrictiva; se guardan URL, fecha de consulta y lo que dice
  cada lugar. Discrepancia no resuelta jurídicamente. Manifiestos con sha256.
- **Custodia (A, B y C):** la garantía es NO USO. El código se congela antes de que cualquier audio de B o C pase por él
  (salvo conteo, manifiestos y comprobación de formato, ya hecho o sin modelo). Prohibido usar B o C para normalizar,
  escoger hiperparámetros, filtros, épocas, orientación, unidades, clips o qué publicar.

## 7. Estadística
Métrica: AUC por unidad (×100), un puntaje por clip.
- **Δ_u (entre máquinas):** para cada unidad, promedio de las diferencias pareadas de sus corridas: F−L, F−N, F−D-P:
  promedio de 20 (s, r); F−C ancho: promedio de 10 (por s, F promediado en r).
- **Análisis principal (entre máquinas):** media de los n Δ_u; IC 95 % = media ± t(0,975; n−1)·DE/√n (DE muestral).
  Con las 7 unidades: t(0,975; 6).
- **Estabilidad (por semilla):** para cada s, promedio sobre las n unidades y los 2 sorteos de la diferencia pareada → 10
  valores; IC 95 % = media ± t(0,975; 9)·DE/√10. (Para F − C ancho: por s, promedio sobre las n unidades de
  F̄(s) − C ancho(s).)
- **Conteo:** cuántas de las n unidades tienen Δ_u > 0.
- **Gatekeeping fijo:** H1 → H2 → H3, cada una al 5 % (bilateral) solo si pasó la anterior; si una falla, las siguientes
  son exploratorias.
- Diez semillas = presupuesto confirmatorio (referencia ÉTER-18: ~0,5 puntos → IC por semillas ±0,36 aprox.); no es
  garantía de potencia entre máquinas. No se agregan semillas. IC entre máquinas ancho → INCONCLUSO.
- **Fallas:** NaN o divergencia al entrenar = resultado (esa corrida puntúa AUC 50 en todas sus unidades y se informa).
  Fallas técnicas (proceso muerto, memoria, disco, red): se repite con la MISMA semilla, máximo 2 veces; cada repetición
  se registra. Tercera falla técnica → la corrida se informa como perdida y cuenta como AUC 50.

### 7.1 Unidades válidas de C (v3.2: regla completa, fijada antes de abrir resultados)
1. **Qué es una unidad válida:** al abrir `ground_truth_data` (A.9 paso 4), una unidad de C es válida si su examen de
   dominio fuente tiene al menos 1 clip normal y al menos 1 anómalo. Esto depende SOLO de las etiquetas, no de ningún
   modelo ni semilla: el conjunto de unidades válidas es UNO y el mismo para todos los modelos, semillas, sorteos,
   comparaciones y salvaguardas. Se llama V y tiene n unidades (lo esperado por el diseño de DCASE 2023: n = 7).
2. **Las unidades fuera de V** se publican con "AUC no calculable" y no entran en ningún cálculo de §7 ni §8.
3. **Todas las medias entre máquinas** (R1, R2, R3, R6, R8 y las réplicas descriptivas en C) usan exactamente las n
   unidades de V, con n − 1 grados de libertad: IC 95 % con t(0,975; n−1); IC 90 % de R8 con t(0,95; n−1).
4. **Todos los análisis por semilla** promedian sobre exactamente las mismas n unidades de V (siguen siendo 10 valores
   y t(0,975; 9)).
5. **Conteo de R1 y R2 (y de R6, que repite R2):** Δ_u > 0 en al menos ⌈5·n/7⌉ de las n unidades
   (n = 7 → 5; n = 6 → 5; n = 5 → 4).
6. **R3:** mismos umbrales (media ≥ +2; IC entre máquinas e IC por semillas con límite inferior > 0), calculados sobre V.
7. **R4:** "en ninguna de las n unidades de V" el promedio de F queda más de 5 puntos debajo de C ancho.
8. **R5:** no usa etiquetas; se mide siempre con las 7 unidades de C (A.8), sea cual sea n.
9. **R6:** los cuatro requisitos de R2, con los puntos 3 a 5 de esta lista, calculados solo con r = 1 y solo con r = 2.
10. **R8:** IC 90 % entre máquinas sobre V con t(0,95; n−1); mismas cuatro salidas.
11. **Si n < 5:** no hay Veredicto 1 en C: se escribe "Examen en C inconcluso: solo n unidades con AUC calculable".
    R8 se escribe "sin decidir". R4, R5 y R6 se publican solo como descripción. Las réplicas en A y B se publican igual.
12. Con n = 7 (el caso esperado) todo lo anterior coincide exactamente con las fórmulas de siempre.

## 8. Reglas (numeración fija; umbrales sin cambios; todas sobre las n unidades de V, §7.1)
**Confirmatorias, en C, en este orden (deciden la EVIDENCIA CONFIRMATORIA):**
- **R1 (H1) No es por tamaño:** F − C ancho (control de capacidad ENTRENABLE comparable, §2): media entre máquinas ≥ +1;
  IC entre máquinas con límite inferior > 0; IC por semillas con límite inferior > 0; Δ_u > 0 en al menos 5 de 7
  (⌈5·n/7⌉ de n, §7.1).
- **R2 (H2) La resonancia aporta:** F − N: los mismos cuatro requisitos.
- **R3 (H3) Importa el sonido propio:** F − D-P: media entre máquinas ≥ +2; IC entre máquinas e IC por semillas con límite
  inferior > 0.
**Salvaguardas, en C (deciden las CONDICIONES DE VALIDEZ PRÁCTICA; se informan aparte):**
- **R4 No daña:** en ninguna unidad el promedio de F queda más de 5 puntos debajo de C ancho.
- **R5 Costo de uso:** max_F ≤ 2 × max_C y max_F ≤ 2 × max_C ancho, medidos como dice A.8 (solo inferencia, misma
  máquina, 1 hilo). Se informan además mediana, p90 y memoria pico. **Alcance (v3.2):** R5 es una medición de costo
  representativa de las tres arquitecturas bajo una configuración fija (semilla 401, sorteo 1); no caracteriza la
  variación del costo entre las 100 corridas entrenadas.
- **R6 Robustez al sorteo:** los cuatro requisitos de R2 se cumplen calculados SOLO con r = 1 (10 corridas por unidad) Y
  SOLO con r = 2. Mide SOLO la comparación F − N.
- R4–R6 nunca rescatan una H fallida, y no borran una H aprobada: se informan junto a ella.
**R7:** retirada (era IDMT). No se renumera nada.
**Mecanismo, en C:**
- **R8 Aprender vs. fijo:** L − F pareado (misma s, mismo r). Decide el IC 90 % ENTRE MÁQUINAS (media ± t(0,95; n−1)·DE/√n;
  con 7 unidades t(0,95; 6)): todo dentro de [−1, +1] = equivalentes; todo por encima de +1 = aprender aporta; todo por
  debajo de −1 = el fijo supera; otro caso = sin decidir. El IC por semillas se publica como estabilidad. ±1: menor que
  el efecto más chico considerado relevante en ÉTER-16 a 18 (+1,5 a +2) y del orden de la variación de una sola corrida.
**Réplicas (se informan, no deciden):** todas las comparaciones en A y en B.

## 9. Conclusiones (dos veredictos separados + mecanismo)
**Veredicto 1 — Evidencia confirmatoria (solo R1, R2, R3 con gatekeeping):**
- **Pasan R1, R2 y R3:** "En las siete categorías de máquinas evaluadas del dominio fuente de DCASE 2023, con un oído
  aprendido solo en MIMII y una huella de 30 sanos por máquina, la memoria resonante fija mostró una ventaja frente al
  control de capacidad entrenable comparable, la memoria no resonante y el control de desacople, conforme a los
  criterios confirmatorios predefinidos. La independencia de los clips respecto de su grabación original no pudo
  verificarse. El control de desacople usa donantes distintos en la huella y en el examen (§5)." (Si n < 7, se dice
  "en las n categorías con AUC calculable" y se nombran las que quedaron fuera.)
- **Falla R1:** "En las condiciones y con la potencia de ÉTER-19, no se demostró una ventaja de la resonancia frente
  al Transformer con un número comparable de parámetros entrenables." R2 y R3 pasan a exploratorias.
- **Pasa R1, falla R2:** "…no se demostró una ventaja atribuible a la resonancia frente a la memoria sin oscilación."
- **Pasan R1 y R2, falla R3:** "…no se demostró que la memoria deba calcularse sobre el sonido juzgado." (Se agrega la
  limitación de donantes del §5.)
- **IC entre máquinas ancho:** "inconcluso", aunque el IC por semillas sea estrecho.
- **n < 5:** §7.1 punto 11.

**Veredicto 2 — Condiciones de validez práctica (R4, R5, R6; se informa SIEMPRE, cada una por separado):**
- R4: "En ninguna unidad F quedó más de 5 puntos por debajo de C ancho" / "En la(s) unidad(es) X, F quedó más de 5
  puntos por debajo de C ancho."
- R5: "El tiempo máximo por clip de F no superó el doble del de C y de C ancho (medición representativa: semilla 401,
  sorteo 1)" / "F superó el límite de costo (valores)."
- R6: "La ventaja de F frente a N cumplió por separado los criterios predefinidos en ambos sorteos. Esta comprobación
  no demuestra robustez frente a todos los reservorios posibles ni se extiende automáticamente a las demás
  comparaciones." / o: "La ventaja de F frente a N no cumplió los criterios en el sorteo r = X."
- Ejemplo de lectura conjunta: pasan R1–R3 y falla R5 → "Hay evidencia confirmatoria de la ventaja, pero F no cumplió
  la condición de costo de uso." Un fallo de R4–R6 no borra el Veredicto 1; un acierto de R4–R6 no lo crea.

**Mecanismo — R8 (independiente; se informa siempre):**
- equivalentes: "Bajo el margen práctico predefinido (±1 punto), entrenar los osciladores no aporta una mejora
  relevante frente a mantenerlos fijos." Si además el Veredicto 1 es positivo: "…y el reservorio fijo basta."
- aprender aporta: "Bajo el margen predefinido, entrenar los osciladores dio una mejora mayor a 1 punto frente a
  mantenerlos fijos en estas siete categorías."
- el fijo supera: "Bajo el margen predefinido, mantener los osciladores fijos superó por más de 1 punto a entrenarlos."
- sin decidir: "Con la precisión de ÉTER-19 no se puede decidir si entrenar los osciladores aporta o no."
Todo resultado (positivo, negativo o inconcluso) se publica completo.

## 10. Validación, ensayo y examen
- **Validación técnica (puede empezar ya; termina antes de congelar): SOLO A**, semillas 0 y 1, sorteo 1, con la
  partición de A.7-1. **Puede** comprobar: ejecución, formas, espectros, los 64 filtros mel (A.1), reproducibilidad,
  errores numéricos, correspondencia con las fórmulas (FFT = paso a paso, causalidad, N filtro a filtro, donantes de
  D-P) y que los controles funcionen. **Puede** corregir un error de programación documentado (qué, por qué, línea).
  **NO puede** elegir hiperparámetros, arquitectura, filtros, épocas, umbrales, orientación ni variantes, ni cambiar
  nada porque F salga desfavorable u otro modelo mejor. Ningún número de esta regla se toca. Las semillas 0 y 1 no son
  del examen (401–410). Al terminar se fija el entorno (A.8).
- **Ensayo de infraestructura (antes de congelar):** audio FALSO (ruido con semilla fija), 16 kHz mono, con las 7
  duraciones reales de C (15, 8, 6, 18, 10, 10 y 10 s), 30 de huella + 100 de examen por unidad, mismo procesamiento y
  mismas longitudes de secuencia del examen. Mide memoria, tiempo y estabilidad; no rendimiento. Ningún audio real de C.
  Aquí también se prueba la medición de R5 (A.8) de punta a punta.
- **Antes del examen:** verificar19 en VERDE (A.10).
- **Examen:** semillas 401–410 × sorteos 1–2; huellas y examen en A, B y C a la vez, una sola vez, código congelado.

---
# ANEXO A

## A.1 Audio y espectro mel — copia exacta de eter16.mel (el mismo del 16, 17 y 18; archivo identificado en A.12)
| Parámetro | Valor |
|---|---|
| Frecuencia | 16.000 Hz (A, B y C ya vienen a 16 kHz; verificado en el conteo para C). Otra frecuencia → archivo rechazado |
| Entrada | ver "Formato de archivo" abajo; un canal (MIMII: canal 0 de 8; B y C: mono) |
| Ventana | Hann simétrica, `np.hanning(1024)` |
| NFFT | 1.024 muestras (64 ms) |
| Salto | 512 muestras (32 ms) → 31,25 cuadros/s |
| Relleno / centrado | ninguno. Cuadros = 1 + ⌊(muestras − 1024)/512⌋ (10 s → 311) |
| Espectro | potencia \|rfft\|² |
| Bandas | 64 mel HTK (2595·log10(1 + f/700)), 0 a 8.000 Hz, 66 puntos equiespaciados en mel |
| Filtros | triangulares sin normalizar área (pico 1); bin = ⌊(NFFT+1)·f/FS⌋ |
| Logaritmo | ln(potencia + 1e-8) |
| Largo | MIMII: primeras 160.000 muestras (10 s). B y C: clip completo, sin recortar ni rellenar; largo en el manifiesto |

**Formato de archivo:**
- WAV PCM entero de 16 bits → float32 y se divide por 32.768.
- WAV flotante (32 bits) → se conserva su escala, SIN dividir por 32.768.
- Cualquier otro formato (PCM 8, 24 o 32 bits entero, comprimido, otra frecuencia, número de canales distinto al
  esperado) → **rechazado**; no se convierte. Se registra en el manifiesto con su motivo.
- Tras leer: si hay algún valor no finito (NaN, ±inf) → rechazado y registrado.
- Qué pasa con un rechazado: huella → §6 excepciones; examen → §6 "clip de examen ilegible"; MIMII → A.7-1.
- La comprobación de formato se hace al armar el manifiesto, sin modelo y sin leer etiquetas.

**Verificación de los 64 filtros mel:** la validación comprueba y PUBLICA: número de filtros con al menos un bin de
peso > 0 (debe ser 64), bins de inicio/pico/fin de cada filtro, y que ningún filtro sea idéntico a otro. Un filtro
vacío o degenerado → ALTO (no se corrige en silencio: se documenta y la regla se enmienda antes de congelar).

## A.2 Manifiestos
Por conjunto: ruta, unidad, grupo (entrenar / huella / examen / fuera / rechazado), semilla (A: una asignación por cada
s; B y C: la misma para todas), dominio (C: de `ground_truth_domain`), formato y motivo de rechazo si lo hay,
reemplazos de MIMII (índice rechazado → índice que lo reemplazó), duración, sha256 del audio. La etiqueta
normal/anómalo (C: `ground_truth_data`) se agrega SOLO en la evaluación final (A.9 paso 4). Inventario ya hecho:
zips19.json 8db820aa…, manifiesto19_C_crudo.json f83a047b….
**Comprobación por sha256:** (a) dentro de cada (s, r) y cada unidad: ningún audio en dos grupos; (b) entre unidades:
ningún audio en dos unidades; (c) los manifiestos de B y C son idénticos para todas las corridas. Cualquier falla →
ALTO. La reutilización de clips de MIMII entre semillas NO es una falla.

## A.3 Huella: §1 (cuadros 8…T−1, peso igual por clip, σ poblacional, mínimo 1e-6).

## A.4 N: §4 (K = 311, c_j por filtro, E_j < 1e-8 → c_j = 0 y se publica).

## A.5 D-P: §5 (donantes de entrenamiento, huella y examen; ciclo/recorte por largo; limitación declarada).

## A.6 Semillas: §3. Partición de MIMII por semilla (A.7-1).

## A.7 Entrenamiento
Igual al 18 (código identificado en A.12): contexto 8 cuadros → predice el 9; 20 épocas; lote 256 ventanas; Adam, tasa
1e-3, sin decaimiento ni recorte; pérdida = error cuadrático medio del cuadro siguiente normalizado; dropout 0;
Transformer 1 bloque, d = 64, 4 cabezas, capa interna C = 128, F/L/N/D-P = 112, C ancho = la de §2; 32 osciladores sin
acople, q = 0,5 + 0,48·sigmoide(q_raw), f = (0,02 + 0,43·sigmoide(f_raw))·π; puerta g de 64 valores que arranca en 0;
memoria por FFT en doble precisión con relleno ≥ 2T; `torch.set_num_threads(1)`; CPU, sin GPU.
Cambia en el 19 (porque cambió la pregunta):
1. **Datos de MIMII (selección exacta y reemplazos):**
   - Por unidad, dos listas ordenadas por nombre de archivo (orden de bytes, `sorted()` de Python sobre la ruta
     relativa): sanos (n_s archivos) y fallas (n_f). Se toman exactamente m = 90 sanos con índices i_j = ⌊j·n_s/90⌋,
     j = 0…89, y exactamente m = 60 fallas con i_j = ⌊j·n_f/60⌋, j = 0…59 (mismo descargador, canal 0, primeros 10 s).
     Si n_s < 90 o n_f < 60 → ALTO (en MIMII 6 dB no se espera).
   - **Reemplazos (v3.2, deterministas):** primero se marcan los m índices de la fórmula como "asignados". Luego se
     recorren los rechazados en orden ascendente de índice. Para cada rechazado se examina el índice siguiente
     (índice + 1, + 2, …); al llegar al final de la lista se sigue desde el índice 0; se toma el primero que NO esté
     asignado y NO haya sido rechazado, y pasa a "asignado". Si ese candidato también se rechaza al leerlo, se marca
     rechazado y se sigue buscando desde él. Ningún índice se usa dos veces. Cada rechazo y su sustituto quedan en el
     manifiesto. Si se recorre la lista completa sin completar m → ALTO. Sanos y fallas se tratan por separado, cada una
     en su lista.
   - **Partición:** por semilla s, los 90 sanos (en el orden de sus índices finales, ascendente) se barajan con
     `np.random.RandomState(s).permutation(90)` y se parten en posiciones 0–29 ENTRENAR / 30–59 HUELLA / 60–89 EXAMEN;
     las 60 fallas van todas a EXAMEN. **Intencional (v3.2):** como la permutación depende solo de s, las 16 unidades
     usan el mismo patrón de posiciones relativas en cada semilla (los archivos son distintos porque cada unidad tiene
     los suyos). No se cambia.
   - El oído se entrena con los 30 × 16 = 480 de ENTRENAR. La huella de A nunca usa clips de entrenamiento de esa
     corrida. La partición depende solo de s (no de r): F, L, N, D-P, C y C ancho de la misma s ven la misma partición.
     MIMII no informa la grabación original → "independencia no garantizada" también en A.
2. **Normalización:** μ y σ por banda, una vez por s, con los 480 de ENTRENAR(s) (cuadros 8 en adelante, como el 18);
   quedan congeladas con el modelo. Nunca se recalculan con B o C.
3. **K = 311 fijo** (§4); las pruebas FFT = paso a paso y de causalidad se repiten con K fijo.
4. **Sorteo:** 5000 + 10·s + r (el 18 usaba 5000 + s).
5. **D-P:** donantes del §5 (el placebo del 18 usaba corrimiento cíclico y un clip al azar por puntaje).

## A.8 Costo y entorno
**Medición de R5:**
- **Qué se cronometra (por clip):** desde la onda ya cargada en memoria como float32 hasta el puntaje S: mel →
  normalización → modelo sobre todas las ventanas del clip (incluida la memoria resonante/FFT o la atención) → error
  por cuadro → puntaje con μ, σ ya calculados. **Fuera del reloj:** leer y decodificar el archivo del disco, calcular la
  huella, escribir resultados.
- **Qué corridas:** F(401, 1), C(401) y C ancho(401). Una sola vez, al final del examen, con los modelos ya congelados.
  Es una medición representativa de las arquitecturas (§8 R5), no de las 100 corridas.
- **Qué clips:** para cada una de las 7 unidades de C, en el orden del manifiesto de examen: los 3 primeros =
  calentamiento (no cuentan); los 20 siguientes (posiciones 4 a 23 del manifiesto) = medidos. Población = 7 × 20 = 140
  mediciones por modelo, los MISMOS clips para los tres modelos.
- **Cómo:** `time.perf_counter()` antes y después de cada clip; `torch.set_num_threads(1)`; misma máquina, mismo
  proceso de Python por modelo, uno tras otro, sin otros trabajos corriendo; `torch.no_grad()`.
- **Decide:** max_M = máximo de las 140 mediciones del modelo M. Se publican además mediana, p90, máximo por unidad y
  memoria pico (por la misma población).
**Entorno:** al terminar la validación se escriben en congelado19.json: versión de Python, torch, numpy, scipy,
sklearn, soundfile (o el lector usado), `pip freeze` completo y su sha256, sistema operativo, nombre de máquina, modelo
de CPU, número de CPUs. El examen corre en ese mismo entorno; verificar19 compara el `pip freeze` del examen con el
congelado: cualquier diferencia → ALTO. CPU, 1 hilo por proceso. sha256 del código y los datos también en
congelado19.json.

## A.9 Pseudocódigo del examen
```
# Paso 0: verificar19 en VERDE (A.10). Sin etiquetas de anomalía de C en memoria.
para s en 401..410:
    particion = particion_mimii(s)                    # A.7-1, depende solo de s
    norm = normalizacion(particion.ENTRENAR)          # una vez por s, congelada
    # --- Paso 1: modelos SIN sorteo: UNA vez por s, FUERA del bucle de r ---
    entrenar C(s) y C_ancho(s) con particion.ENTRENAR
    para cada unidad u en A, B, C:
        para M en {C, C_ancho}: μ,σ = huella(M, H_u); guardar puntajes S(M, X_u; μ,σ) en puntajes[M, s, u]
    # --- Paso 2: modelos CON sorteo: una vez por (s, r) ---
    para r en 1..2:
        sorteo = 5000 + 10*s + r
        entrenar F(s,r), L(s,r), N(s,r), D_P(s,r) con particion.ENTRENAR
        para cada unidad u en A, B, C:
            H_u = 30 clips de huella de u ; X_u = clips de examen de u
            para M en {F, L, N, D_P}:
                μ,σ = huella(M, H_u)          # D-P con donantes de huella (§5)
                guardar puntajes S(M, X_u; μ,σ) en puntajes[M, s, r, u]   # D-P con donante de examen
# Paso 3: cerrar puntajes: escribir puntajes19.json y publicar su sha256. Desde aquí no se toca nada.
# Paso 4: SOLO ahora leer ground_truth_data de C (y las etiquetas de A y B); fijar V y n (§7.1); AUC por (M, s, [r], u)
# Paso 5: Δ_u: F−L, F−N, F−D-P pareados por (s, r); F−C ancho con F̄(s) = (F(s,1)+F(s,2))/2
# Paso 6: §7 y §8 sobre V; Veredicto 1, Veredicto 2, R8; medición R5 (A.8); escribir todo
```
Entrenamientos: 10 × (C + C ancho) + 20 × (F + L + N + D-P) = 100. Ninguno se repite (salvo fallas técnicas, §7).

## A.10 Integridad y verificación automática
sha256 de código, datos, manifiestos y regla antes del examen; bitácora con inicio/fin de cada corrida; lo terminado
nunca se repite; fallas según §7.
**verificar19 (corre antes del examen, solo lee, sin etiquetas de anomalía de C):** comprueba y escribe VERDE/ROJO por
punto:
1. sha256 de la regla publicada = el de GitHub; sha256 del código = congelado19.json.
2. `pip freeze` actual = el congelado (A.8).
3. MIMII: 90 sanos y 60 fallas por unidad; índices = ⌊j·n/m⌋ salvo los reemplazos registrados, y cada reemplazo
   reproducible con el algoritmo de A.7-1; partición de cada s reproducible.
4. Manifiestos: comprobaciones (a), (b), (c) de A.2; huellas de B y C = 30 por unidad; C solo dominio fuente.
5. Donantes de D-P de huella y examen recalculados con las fórmulas del §5 = los que usa el código.
6. C ancho dentro de ±10 % de entrenables de F; conteo de parámetros por modelo.
7. Pseudocódigo: contar en el plan de corridas del código 10 entrenamientos de C, 10 de C ancho y 20 de cada F, L, N,
   D-P (cualquier otro número → ROJO).
8. Los 64 filtros mel válidos (A.1).
9. Ningún archivo de `ground_truth_data` ni `ground_truth_attributes` es abierto por el código antes del paso 4
   (revisión del código + registro de archivos abiertos).
10. **(v3.2) Código heredado:** los sha256 de eter16.py y eter18.py usados por el 19 son iguales a los publicados en
    congelado18.json (A.12). Cualquier diferencia → ROJO.
Un ROJO → ALTO, no hay examen.

## A.11 Resultados negativos
Se publican completos, con el mismo detalle que los positivos.

## A.12 Código heredado (v3.2)
**Referencia inequívoca:** los archivos de ÉTER-18 tal como quedaron congelados en `~/lab18/congelado18.json`
(campo `codigo`, sha256 completos), publicado antes del examen del 18. Copia de lectura en el proyecto:
`claude/codigo/eter18.py`, `claude/codigo/correr18.py`, `claude/codigo/mels18.py`. El 19 IMPORTA estos archivos sin
editarlos; todo lo nuevo va en archivos nuevos (eter19.py, correr19.py, mels19.py, descargar_mimii19.py, verificar19.py).
| Archivo heredado (sha256 en congelado18.json) | Qué define para el 19 |
|---|---|
| `eter16.py` | `mel()` del A.1; el Transformer C (`E.Transformer`, capa interna 128) sin tocar; `_Predictor`, armado de pares ventana→cuadro siguiente (`_xy`), `auc()` |
| `eter18.py` | `Banco18` (osciladores, respuesta al impulso h[k] = q^k·sin((k+1)f)/sin f, FFT con relleno ≥ 2T en doble precisión, `paso_a_paso`); `TransformerFF` (C ancho); `Resonante18` (proyección, LayerNorm, puerta g, armado de fichas); pruebas `prueba_fft`, `prueba_causalidad`, `prueba_estabilidad`; `contar` |
| `mels18.py` | cómo se guardan los espectros (.npz) |
**Detalles de entrenamiento heredados (escritos aquí para que no haya que leer el código):**
- **Inicialización:** `torch.manual_seed(semilla)` justo antes de construir los módulos; pesos con la inicialización por
  defecto de PyTorch; posicional `pos` en ceros; puerta g en ceros. Osciladores: `torch.Generator().manual_seed(·)`
  propio con `f_raw`, `q_raw` ~ N(0,1) y `E` ~ N(0,1)/√64, en ese orden. En el 19 la semilla de ese generador es la del
  sorteo, 5000 + 10·s + r (A.7-4); `semilla` de `torch.manual_seed` = s.
- **Ventanas:** todas las parejas (clip, inicio i) con i = 0 … T−9; la ventana son los cuadros i … i+7 y el objetivo el
  cuadro i+8. Para R18 y sus variantes los clips de entrenamiento se recortan al largo del más corto (T = mínimo; en
  MIMII todos miden 311).
- **Orden de los datos:** en cada época `torch.randperm(número de ventanas)` (generador global de torch, ya sembrado);
  lotes consecutivos de 256 sobre esa permutación; el último lote puede ser menor.
- **Optimizador:** `torch.optim.Adam(parámetros entrenables, 1e-3)` con sus valores por defecto (β = 0,9 y 0,999,
  ε = 1e-8, sin decaimiento de pesos); `zero_grad → backward → step` por lote; sin recorte de gradiente.
- **NaN:** si la pérdida no es finita, la corrida se marca como falla y se detiene (§7: AUC 50).
- **Lo que el 19 cambia de esa herencia** está SOLO en A.7 (1–5), §2 (F, N, D-P, C ancho) y §1 (huella y puntaje).
Cualquier otro detalle no escrito aquí es el del código heredado identificado por su sha256.
