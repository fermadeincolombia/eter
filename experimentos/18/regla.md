# Laboratorio ÉTER-18: memoria resonante rápida (regla, 5 dic 2026)

Esta regla se escribe y se sube ANTES de escribir una sola línea del código nuevo.
El teatrero la revisa antes de abrir el examen. Se corre en Azure (máquina lab18, crédito de Microsoft for Startups).

## Por qué existe
El ÉTER-17 (examen, semillas 201–205) dejó tres lecciones, con veredicto oficial NINGUNO:
- **La memoria resonante sí ayuda:** R le ganó al Transformer C por +2,8 puntos de AUC (IC 95 % 1,7 a 4,0), le ganó a
  C ancho (+2,9) y al placebo (+4,1). En las máquinas difíciles, +5,0.
- **El acople y aprender los osciladores no ayudaron:** R sin acople dio 85,6 (más que R, 85,2) y R congelado 84,6.
- **Falló por dos cosas concretas:** valve_id_02 cayó 5,9 puntos (máximo permitido 5) y el costo fue 2,34 veces C
  (máximo 2), porque el banco se calculaba paso a paso.

ÉTER-18 no agrega complejidad: la quita. Osciladores **sin acople**, calculados **de un solo golpe** (no paso a paso),
con una **puerta** que deja al modelo apagar la memoria resonante donde no sirve.

## Pregunta
¿Un Transformer con memoria resonante sin acople, calculada rápido, escucha mejor que el mismo Transformer sin ella, con
el mismo tamaño, sin dañar ninguna máquina y sin costar más del doble? ¿Y se sostiene en máquinas que nunca vimos?

## La arquitectura: R18
- Entrada igual que en el 16 y el 17: cuadros mel (64 bandas, 16 kHz), se predice el cuadro siguiente con 8 de
  contexto; el puntaje de anomalía es el error de predicción.
- **32 osciladores de segundo orden independientes** (sin G): s_j[t] = a_j s_j[t−1] + b_j s_j[t−2] + (E·m[t])_j, con
  a_j = 2 q_j cos f_j y b_j = −q_j². Frecuencia f_j y amortiguamiento q_j aprendidos; q_j < 0,98.
  - Sin acople, cada oscilador tiene sus raíces en q_j·e^{±i f_j}: su radio es q_j < 0,98, **estable por construcción**.
- **Cálculo de un solo golpe:** como cada oscilador es un filtro lineal, su salida es la convolución causal de la entrada
  con su respuesta al impulso h_j[k] = q_j^k · sin((k+1) f_j) / sin f_j. Se calcula con FFT sobre todo el clip.
  Es el mismo resultado que el paso a paso, no una aproximación.
- **Puerta:** ficha(t) = m[t] + g ⊙ LayerNorm(proy(s[t])) + pos, con g un vector de 64 valores aprendidos que
  **arranca en 0**. Al empezar, la contribución resonante es nula y el modelo usa solo su rama Transformer (que es
  más angosta que C, por el presupuesto); solo usa la memoria resonante si le sirve. (Frase corregida por el Anexo A.C.)
- **Mismo presupuesto que C:** C tiene 38.144 parámetros. R18 debe quedar entre 34.330 y 41.958 (±10 %); para que quepa
  se achica la capa interna del Transformer. Mismas 20 épocas, Adam 1e-3, lotes de 256.

## Controles (mismas semillas, mismo presupuesto ±10 %)
- **C:** el Transformer del 16, sin tocar una línea.
- **C ancho:** C con la capa interna agrandada hasta el tamaño de R18.
- **R18 placebo:** los estados de los osciladores vienen de OTRO clip sano barajado.
- **R18 congelado:** frecuencias y amortiguamientos al azar, fijos (¿importa aprenderlos?).
- **R18 sin puerta:** g fijo en 1, como el R del 17 (¿la puerta protege las máquinas que se caían?).

## Datos
**A. MIMII (las mismas 16 máquinas del 16b y el 17):** ventilador, bomba, deslizador, válvula × id_00/02/04/06, a
6 dB, 60 sanos + 60 con falla por máquina, bajadas con descargar_mimii16.py. Se registran las huellas sha256 de los
archivos y se comparan con las del 16b donde estén guardadas.

**B. Máquinas que nunca vimos (la prueba de verdad):** del conjunto público DCASE 2021 Task 2, Development
(Zenodo 4562016): **gearbox** (caja de engranajes) y **ToyTrain**, secciones 00, 01 y 02, solo dominio fuente.
Seis "máquinas". Por cada una se toman 60 sanos y hasta 60 con falla con el mismo procedimiento de selección.
Antes del código se confirma que los archivos existen y cómo se llaman; si la estructura es distinta, solo se adapta el
lector, ningún número de esta regla.

**Protocolo (A y B):** por máquina se aprende SOLO con 30 sanos; examen con los otros sanos + las fallas; AUC.
La media y la desviación de los cuadros salen SOLO de los 30 sanos de aprendizaje. Nada se ajusta mirando el examen.

**Advertencia honesta sobre A:** las semillas nuevas solo barajan los mismos 120 clips por máquina que ya usamos en el
16b y el 17, y el diseño de R18 nace de los resultados del 17. Por eso A no es una prueba independiente. **La prueba
independiente es B.**

## Validación y examen
- Validación del código: semillas 0 y 1, solo en A. Se permite UNA corrección de programación registrada; ningún
  número de esta regla se toca. B no se mira durante la validación.
- **Examen: semillas 301 a 305** (nuevas), en A y en B a la vez. El código se congela con sha256 antes de abrirlas.

## Pruebas obligatorias antes de entrenar (si alguna falla, no se sigue)
1. **El cálculo rápido es exacto:** en 100 bancos al azar y clips al azar, la salida por FFT y la salida paso a paso
   difieren menos de 1e-4 (error relativo máximo).
2. **Estabilidad:** radio de cada oscilador ≤ 0,98 en todo el entrenamiento; 1.000 bancos al azar × 10.000 pasos sin que
   ningún estado crezca sin límite.
3. **Tamaños:** se cuenta TODO y el programa se detiene si algún modelo comparable sale del ±10 % de C.
4. **Reproducibilidad:** versiones de Python, torch, numpy, scipy y sklearn; huellas de los datos y del código.
   (Azure usa Python 3.12; el 17 usó 3.13. Se registra, no cambia nada.)

## Reglas del examen
Diferencias pareadas por semilla, IC 95 % t con 4 grados de libertad. Promedios sobre las máquinas de cada conjunto.

**En A (MIMII, 16 máquinas):**
1. **Le gana al Transformer:** R18 − C ≥ +2, IC sin tocar el 0.
2. **No es por tamaño:** R18 − C ancho ≥ +1,5, IC sin tocar el 0.
3. **No es la forma del cálculo:** R18 − R18 placebo ≥ +2.
4. **No daña ninguna máquina:** en ninguna (promedio de sus 5 semillas) R18 queda más de 5 puntos debajo de C.
5. **Costo:** tiempo de R18 por clip ≤ 2 × el de C, el máximo visto en todas las máquinas y semillas, medido en la
   misma máquina de Azure.

**En B (máquinas nuevas, 6):**
6. **Se sostiene en máquinas que nunca vio:** R18 − C ≥ +1, IC sin tocar el 0.

**Preguntas de explicación** (no deciden el veredicto principal):
7. ¿Importa aprender los osciladores? R18 − R18 congelado ≥ +1 (en A).
8. ¿La puerta protege? Se reporta la peor máquina de R18 y de R18 sin puerta, y valve_id_02 aparte.

**Veredictos:**
- "Memoria resonante rápida que escucha mejor (en MIMII)" = 1, 2, 3, 4 y 5.
- "…y se sostiene en máquinas nuevas" = además 6. **Este es el que vale para contarlo afuera (Mozilla, artículo).**
- "…y aprender los osciladores importa" = además 7.
- Si falla la 1 o la 6: se dice así, con la regla que falló, y no se agregan excepciones.

## Reporte obligatorio
- Por máquina: todos los modelos.
- Máquinas fáciles (todos ≥ 95) y difíciles por aparte, con R18 − C en cada grupo.
- valve_id_02 por aparte (fue la que tumbó el 17).
- Valores aprendidos de la puerta g y de las frecuencias f (para ver qué "escuchan" los osciladores).
- Horas de máquina y costo aproximado en créditos de Azure.

## Honestidad (escrita antes)
- Osciladores lineales calculados por convolución se parecen a los modelos de estado como S4, LRU y LinOSS. Lo nuestro
  no es inventar esa familia: es probar con examen reservado, controles placebo y máquinas nuevas si una memoria
  resonante física y pequeña ayuda a escuchar fallas.
- Un resultado en dos conjuntos de datos públicos sigue siendo preliminar.
- **Fuera de ÉTER-18** (cada uno con su propia regla, después): voz, vibración y la idea geométrica de Calabi-Yau.

## Dónde se corre
Azure, máquina lab18 (Standard D8s_v6: 8 núcleos, 32 GB, solo CPU), con apagado automático a las 23:00 hora de Bogotá.
Se apaga cuando no corre nada y se borra al terminar el laboratorio.

## Anexo A — auditoría del teatrero (5 dic 2026, ANTES del código; ningún umbral, semilla ni criterio cambia)

**A. Datos y fugas**
1. Antes de entrenar se genera un **manifiesto** congelado (sha256) de cada archivo: ruta, huella, máquina/sección,
   dominio, etiqueta y grupo (aprendizaje o examen) por semilla.
2. Solo los 30 sanos de aprendizaje entran al entrenamiento y a la normalización. Las fallas y los sanos de examen nunca
   se usan para entrenar, normalizar, escoger épocas ni ajustar nada. Ningún archivo (ni copia ni pedazo) está en los dos grupos.
3. Todos los hiperparámetros quedan fijos en esta regla antes de abrir las semillas 301–305.

**B. Osciladores (valores fijados aquí)**
1. Amortiguamiento: q = 0,5 + 0,48 · sigmoide(q_raw), o sea **0,5 ≤ q < 0,98** siempre (nunca negativo).
2. Frecuencia en **radianes por cuadro mel**: f = (0,02 + 0,43 · sigmoide(f_raw)) · π, o sea **0,02π ≤ f ≤ 0,45π**.
   Así sin(f) ≥ sin(0,02π) ≈ 0,063 y no hay división por casi cero.
3. Por época se registran: q mínimo y máximo, estado máximo, y si hubo NaN o infinitos (si hay NaN, la corrida se marca
   como falla técnica, no se repite a escoger).
4. **Exactitud FFT vs. paso a paso:** error relativo máximo < 1e-4 en los 32 osciladores y en todos los cuadros, con
   clips de 3 largos distintos (incluido uno 4 veces más largo que los normales), con f y q en los bordes de su rango, y
   con los parámetros aprendidos al final de la validación. Se usa relleno con ceros (largo ≥ 2T) para que la
   convolución sea lineal, no circular, y ambos cálculos parten de estado cero.
5. **Causalidad:** si se cambian los cuadros 80 en adelante de un clip, los estados de los cuadros 0 a 79 quedan
   idénticos (diferencia < 1e-6). Se prueba con el banco y con el modelo completo.

**C. Puerta**
1. Por época se registran mínimo, máximo, media y norma de g, su gradiente, y la magnitud de la contribución resonante
   frente a la ficha del cuadro. También cuántos g quedan prácticamente en cero (|g| < 0,01).
2. Son registros para entender, no reglas de aprobación.
3. g = 0 anula al inicio la contribución resonante, pero el Transformer de R18 no es idéntico a C (es más angosto).

**D. Controles (definidos aquí)**
1. **Placebo:** igual que en el 17. Al entrenar, cada clip recibe los estados de OTRO clip sano de aprendizaje de la
   **misma máquina** (permutación sin puntos fijos, semilla 9000 + s). Al evaluar, los estados vienen de un clip sano
   de aprendizaje de la misma máquina escogido al azar (semilla 9500 + s), nunca del clip juzgado. No usa etiquetas.
2. **Congelado:** f_raw y q_raw ~ Normal(0, 1) con semilla 5000 + s (la misma inicialización de R18), fijos todo el
   entrenamiento. Todo lo demás igual.
3. **Sin puerta:** g = 1 fijo en entrenamiento y evaluación. Todo lo demás igual.
4. **C ancho:** mismo entrenamiento, datos y condiciones; su capa interna se fija en el código antes de la validación
   para quedar dentro de ±10 % de R18, y no se toca después.
5. El programa imprime parámetros **entrenables y no entrenables** de cada pieza de cada modelo y se detiene si un modelo
   comparable sale del ±10 % de C.

**E. DCASE 2021 (conjunto B)**
1. Los 30 sanos de aprendizaje salen de **train** (dominio fuente). Los 30 sanos de examen y hasta 60 fallas salen de
   **source_test**. **target_test no se usa** para nada.
2. Selección: nombres ordenados y tomados a intervalos iguales (el mismo método del descargador de MIMII). Se anotan
   las cantidades disponibles por sección.
3. Se reportan como **6 unidades máquina-sección de 2 tipos de máquina**, no como 6 máquinas físicas independientes.
4. B no se mira en la validación (semillas 0 y 1).

**F. Estadística**
1. Por semilla: AUC de cada unidad, promedio sobre las unidades del conjunto, diferencia contra el control. El IC t
   (4 g.l.) se calcula con esas 5 diferencias por semilla. La unidad de análisis es la semilla.
2. El IC mide la variación entre semillas con estas máquinas y estos archivos; no la variación de toda la industria.
3. Puntaje por clip = **error cuadrático medio de predicción sobre todos los cuadros del clip** (igual que el 17); más
   alto = más anómalo. No se cambia después.
4. A y B se reportan por separado, nunca sumados. Se publican las 5 semillas, cada máquina, las fallas y las fáciles.
5. Las reglas 3 y 7 no exigen IC; se dirá que su evidencia es más débil que la de 1, 2 y 6.

**G. Tiempo (regla 5)**
1. Misma máquina D8s_v6, 1 hilo de CPU por proceso (como el 17), float32, mismos clips.
2. Se calientan 3 clips sin medir; luego se mide cada clip de examen.
3. La cifra que decide es el tiempo de puntuar un clip desde sus cuadros mel hasta el puntaje (memoria resonante +
   Transformer). El cálculo de los mel es igual para todos y se registra aparte.
4. Se guardan todas las mediciones, su dispersión y el pico de memoria. Decide el máximo, como dice la regla.

**H. Congelación**
Antes de abrir 301–305 se congelan con sha256: código, configuración, manifiestos A y B, versiones, y el comando exacto.
Prohibido: correr una semilla de examen a medias para mirar, parar porque va mal, repetir semillas, excluir máquinas,
cambiar archivos o etiquetas, escoger épocas con el examen, o elegir entre versiones de código ya vistas.
**Si se cae la máquina:** cada (semilla, máquina) terminada queda guardada; se corre solo lo que falta, con el mismo
código congelado. Lo terminado nunca se repite. Toda interrupción se anota.

**I. Qué se puede concluir**
A es continuidad (no independiente). B es una prueba en tipos de máquina nuevos dentro del dominio fuente. Un buen
resultado no prueba robustez ante cambios de dominio, otras señales ni todas las máquinas. Lo negativo se publica igual.
