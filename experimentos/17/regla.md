# Laboratorio ÉTER-17: el Transformer resonante (regla, 5 dic 2026)

Esta regla se escribe y se sube ANTES de escribir una sola línea del código nuevo.
El teatrero la revisa antes de abrir el examen (semillas 201 a 205).
Se corre en una máquina de Microsoft Azure (crédito de Microsoft for Startups).

## Por qué existe
El ÉTER-16b (5 dic) dejó una lección: **un coordinador que escoge desde afuera entre especialistas sueltos no le gana
al mejor especialista solo** (el Transformer C). Veredicto de validación: NINGUNO (reglas 2, 3 y 5 fallaron).
La ambición de Edwin es una **arquitectura nueva**, no un jefe que escoge. Entonces la mezcla tiene que nacer ADENTRO:
los osciladores de ÉTER metidos dentro del Transformer, en un solo cerebro que aprende todo junto.

## Pregunta
¿Un Transformer al que se le meten adentro osciladores acoplados que **aprenden** su frecuencia, su amortiguamiento y su
acople escucha mejor las máquinas que el mismo Transformer sin ellos, con el **mismo tamaño** y en máquinas reales?
Y si gana: ¿gana por los osciladores (aprendidos y acoplados) o solo por tener más cosas?

## La arquitectura nueva: R (Transformer resonante)
- Entrada igual que en el 16: cuadros mel (64 bandas, 16 kHz). Se predice el cuadro siguiente con 8 de contexto; el
  puntaje de anomalía es el error de predicción (igual que C).
- **Banco de 32 osciladores de segundo orden** que corre sobre TODO el clip en orden (con memoria larga, no solo los 8
  cuadros): s_j[t] = a_j s_j[t−1] + b_j s_j[t−2] + (E·m[t])_j + Σ_k G_jk s_k[t−1].
  - a_j y b_j salen de una frecuencia f_j y un amortiguamiento q_j **aprendidos** (q limitado a < 0,99 para que nunca
    se dispare). G es la matriz de **acople** entre osciladores, aprendida, con norma limitada.
- Cada ficha del Transformer en el tiempo t = proyección del cuadro m[t] + proyección del estado de los osciladores s[t].
  El Transformer mira las dos cosas a la vez con su atención. Todo se entrena junto, de punta a punta.
- **Mismo presupuesto que C:** C tiene 38.144 parámetros. R debe quedar entre 34.300 y 42.000 (±10 %); para que quepan
  los osciladores se achica la capa interna del Transformer. Mismas 20 épocas, mismo Adam 1e-3, mismos lotes de 256.

## Controles (mismas semillas, mismo presupuesto ±10 %)
- **C**: el Transformer del 16, sin tocar una línea (la vara a superar).
- **C ancho**: C con la capa interna agrandada hasta el tamaño de R (descarta "ganó por tener más parámetros").
- **R congelado**: osciladores al azar fijos, sin aprender (descarta "cualquier filtro sirve").
- **R sin acople**: G = 0 (descarta "el acople no importa").
- **R placebo**: los estados de los osciladores vienen de OTRO clip sano barajado (descarta "solo ganó por la forma
  del cálculo").
- **Stacking C+K** del 16b (las piezas puestas lado a lado, desde afuera).

## Datos y protocolo
- Las mismas 16 máquinas de MIMII a 6 dB del 16b (ventilador, bomba, deslizador, válvula × id_00/02/04/06), 60 sanos
  + 60 con falla por máquina, bajadas con descargar_mimii16.py; se comprueba que las huellas de los archivos sean
  IGUALES a las del 16b.
- Por máquina: se aprende SOLO con 30 sanos; examen con 30 sanos aparte + 60 fallas; AUC. Nada se ajusta mirando el examen.
- Validación del código: semillas 0 y 1. Se permite UNA corrección de programación registrada; ningún número de esta
  regla se toca.
- **Examen: semillas 201 a 205** (nuevas, no se reusan las 101-105). Código congelado con sha256 antes de abrirlas.

## Reglas del examen (16 máquinas × 5 semillas; diferencias pareadas por semilla, IC 95 % t con 4 g.l.)
1. **Le gana al Transformer:** R − C ≥ +2 puntos de AUC en promedio, y el IC no toca el 0.
2. **No es por tamaño:** R − C ancho ≥ +1,5, IC sin tocar el 0.
3. **Los osciladores aprendidos importan:** R − R congelado ≥ +1.
4. **El acople importa:** R − R sin acople ≥ +1.
5. **No es la forma del cálculo:** R − R placebo ≥ +2.
6. **Le gana a juntar por fuera:** R − stacking C+K ≥ +1.
7. **No se cae en ninguna:** en ninguna máquina (promedio de sus 5 semillas) R queda más de 5 puntos debajo de C.
8. **Costo:** tiempo de R por clip ≤ 2 × el de C (medido en la misma máquina).

**Veredictos:**
- "Arquitectura nueva que escucha mejor" = 1, 2, 5, 7 y 8.
- "y la mezcla de adentro vale más que juntar por fuera" = además 6.
- "y la razón son los osciladores acoplados que aprenden" = además 3 y 4.
Si falla la 1: el Transformer resonante NO es mejor y se dice así.

## Honestidad (escrita antes)
- Hay trabajos parecidos: redes de osciladores acoplados (coRNN, 2021), modelos de estado con osciladores (LinOSS,
  2024-25) y mezclas de Transformer con modelos de estado (por ejemplo Jamba). Lo nuestro es la versión física de
  "resonadores que vibran con la máquina" dentro del Transformer, medida con examen reservado y controles placebo.
  Si gana, es un resultado preliminar en un solo conjunto de datos (MIMII), no un invento probado en el mundo.
- Riesgo conocido: los ventiladores id_02 a id_06 dan casi 100 con todo. Se reporta cuántas máquinas tienen todos
  ≥ 95 (esas no informan).
- Calabi-Yau NO entra aquí. Si algún día entra (ÉTER-18), será con su propia regla y el mismo tipo de examen.
- Si no pasa: se dice qué regla falló y no se agregan excepciones para que pase.

## Anexo A — auditoría del teatrero (5 dic 2026, ANTES del código; ningún umbral cambia)
1. **Estabilidad del sistema acoplado completo** (no basta limitar q y la norma de G): el banco se escribe como un solo
   sistema lineal de 64 estados (32 osciladores × 2). En cada paso de entrenamiento se calculan los autovalores de su
   matriz de transición; si el radio espectral pasa de 0,99, G se reescala para dejarlo en 0,99. Se registra el radio
   espectral máximo visto. Prueba previa obligatoria: con 1.000 bancos al azar, ningún estado crece sin límite en 10.000 pasos.
2. **Normalización:** la proyección del estado de los osciladores pasa por LayerNorm antes de sumarse a la ficha del
   cuadro, para que no domine. Media y desviación de los cuadros se calculan SOLO con los 30 sanos de aprendizaje de
   cada máquina (nada del examen toca el entrenamiento ni la normalización).
3. **Cuenta de parámetros:** se cuenta TODO (osciladores, E, G, proyecciones, LayerNorm, Transformer, salida). El
   programa imprime la cuenta de R, C, C ancho y cada control, y se detiene si alguno sale del rango ±10 %.
4. **Reproducibilidad:** se guardan versión de Python, torch, numpy y scipy, huella de cada archivo de audio (deben
   coincidir con las del 16b), sha256 del código y la configuración completa de entrenamiento.
5. **Máquinas fáciles:** además del promedio de las 16, se reportan por aparte las máquinas donde todos los modelos
   dan ≥ 95 y las demás ("difíciles"), con R − C en cada grupo. Las reglas se juzgan con las 16, como está escrito;
   el reporte por grupos es para que unas pocas máquinas fáciles no escondan nada.

## Dónde se corre
Máquina de Azure con 8 núcleos (solo CPU basta: los modelos son pequeños). Se borra apenas termine.
