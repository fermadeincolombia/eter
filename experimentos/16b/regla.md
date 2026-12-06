# Laboratorio ÉTER-16b: el coordinador que aprende a elegir, con las 16 máquinas de MIMII (regla, 4 dic 2026)

Esta regla se escribe y se sube ANTES del código nuevo y ANTES de bajar un solo dato de las 12 máquinas nuevas.
El teatrero la revisa antes de que se abra el examen (semillas 101 a 105).

## Por qué existe
El ÉTER-16 (16 nov) quedó **NO EJECUTABLE**: con 2 máquinas para aprender, el coordinador se abstuvo en las 8 decisiones
y sus predicciones salían disparatadas. El aviso escrito antes ("son solo 4 máquinas, es poco") resultó ser el problema
entero. Aquí se usan las 16 máquinas de MIMII a 6 dB. Se corre en un computador de Google Cloud pagado con el crédito
que vence el 6 dic 2026 (la EC2 de Repuestify no tiene disco).

## Pregunta (la misma del teatrero)
¿Puede un coordinador aprender a determinar qué especialista o combinación conviene activar, según la evidencia
disponible y las características del problema, en máquinas reales que nunca vio?
Se mide activación y ensamblaje. **La emergencia NO se mide ni se da por supuesta.**

## Datos
- **MIMII, 6 dB, 16 kHz, clips de 10 s.** 4 tipos (ventilador, bomba, deslizador, válvula) × 4 máquinas (id_00, id_02,
  id_04, id_06) = 16 máquinas. 60 sanos + 60 con falla por máquina, tomados a paso fijo del listado ordenado
  (descargar_mimii16.py, sin elegir a mano). Se guarda la huella de cada archivo.
- Protocolo por máquina (igual al 16): se aprende SOLO con 30 sanos; examen con 30 sanos aparte + 60 fallas; AUC.
- **CWRU:** control opcional "no se daña donde todo da 100". Si cwru.npz no está en el computador de Google, la regla 8
  se reporta como NO CORRIDA (no como aprobada).

## Especialistas: los mismos tres del 16, sin tocar una línea
A Gauss (Mahalanobis, 5 cuadros), C Transformer (predice el cuadro siguiente), K Resonadores (64 al azar + ridge).
Código: eter16.py, sin cambios.

## Vueltas (validación cruzada por máquina)
4 vueltas. En la vuelta k, el examen son las 4 máquinas con el id k (una de cada tipo) y el desarrollo las otras 12:
- V1 examen = id_00 de los 4 tipos; V2 = id_02; V3 = id_04; V4 = id_06.
Cada máquina queda en examen exactamente una vez: 16 decisiones de examen por semilla.

## Lo único que cambia en el coordinador (lección del 16, escrita antes)
1. **Menos señales:** solo carácter de la señal (5) + autoconsistencia de cada especialista (media y dispersión, 6).
   Se quita el acuerdo entre especialistas. Total 11 señales, calculadas SOLO con los 30 sanos de aprendizaje.
2. **Abstención por distancia global:** se abstiene si la distancia media de las señales (raíz del promedio de los z²,
   con media y desviación de desarrollo) es mayor de **2,0**, o si la mejor predicción no le saca **2 puntos** a la
   segunda. Ya no basta con que UNA señal quede fuera.
3. Todo lo demás igual: ridge (alfa 1), 3 sub-particiones por máquina (la corrección del 16), softmax con temperatura
   5 puntos, mezcla por rango, abstención → solo A.
Con 12 máquinas × 3 sub-particiones = 36 filas por vuelta para 11 señales.

## Controles (mismas semillas)
A, C, K solos · mejor fijo (el mejor promedio en desarrollo) · promedio de rangos · stacking (un peso por especialista,
aprendido en desarrollo, sin señales) · CA sin señales de carácter · CA sin abstención · oráculo por máquina (techo).

## Semillas
- Validación del código: 0 y 1. Se permite UNA corrección de programación registrada. Ningún número de esta regla se toca.
- **Examen: 101 a 105.** El código se congela con huella (sha256 de eter16.py, eter16b.py, correr16b.py) antes de abrirlas.

## Reglas del examen (16 máquinas de examen por semilla; diferencias pareadas por semilla, IC 95 % t con 4 g.l.)
1. **Recoge el techo:** oráculo − CA ≤ 3 en promedio.
2. **Le gana al mejor fijo:** CA − mejor fijo ≥ +3 y el IC no toca el 0.
3. **Le gana al stacking:** CA − stacking ≥ +2 y el IC no toca el 0.
4. **No se deja engañar:** en ninguna máquina de examen (promedio de sus 5 semillas) CA queda más de 5 puntos debajo de A.
5. **Las señales importan:** CA − CA sin carácter ≥ +2.
6. **La abstención es sana:** en las decisiones donde se abstuvo, el promedio de (oráculo − A) ≤ 3. Se reporta la tasa.
   Si se abstiene en más del 75 % de las decisiones, la regla 6 FALLA (un coordinador que casi nunca decide no coordina).
7. **Costo:** CA ≤ 1,3 × la suma de los especialistas que activa (por clip, medido).
8. **Control CWRU** (si se corre): CA ≥ 98 en las 4 cargas.

**Veredictos:** "aprende a elegir" = 1, 2 y 4 · "y le gana a lo convencional" = además 3 · "y lee el problema" = además 5.

## Honestidad
- Si pasa: 16 máquinas de un solo conjunto (MIMII), 4 tipos. Resultado preliminar. Elegir modelos con meta-señales es
  técnica conocida (meta-aprendizaje); lo nuestro es que encaje en módulos permanentes y se compruebe con examen reservado.
- Si no pasa: se dice qué regla falló. No se agregan excepciones para que pase.
- Riesgo conocido: los ventiladores id_02-id_06 pueden dar casi 100 con todos (como el id_02 en el 16): ahí el oráculo y
  todo coinciden y la máquina no informa. Se reporta cuántas máquinas tienen todos ≥ 95.
