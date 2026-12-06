# Laboratorio ÉTER-16: el coordinador que aprende a elegir, con datos reales (regla, 16 nov 2026)

Esta regla se escribe y se sube ANTES del código y de mirar un solo dato. El teatrero la revisa antes de que se abra nada.

## Pregunta (la del teatrero)
¿Puede un coordinador aprender a determinar qué especialista o combinación de especialistas conviene activar, según la evidencia disponible y las características del problema, en máquinas reales que nunca vio?

Se mide activación y ensamblaje. **La emergencia NO se mide ni se da por supuesta.**

## Aviso de honestidad escrito antes
- Ya intentamos un coordinador que aprende: el ÉTER-13b (selector aprendido, 45 % de acierto en lo cambiado). Lo que cambia aquí no es que aprenda, sino **qué señales** le damos y que se examina en **máquinas reales nunca vistas**.
- Toda regla del coordinador debe ser **general** (una fórmula que aprende de señales). Prohibido escribir "si es válvula, usa el transformer". El coordinador no ve el nombre ni el tipo de la máquina.
- Son solo 4 máquinas. Es poco. Por eso se examina en dos vueltas (desarrollo ↔ examen) y con 5 semillas, y se dice que el resultado es preliminar.

## Los datos (ya bajados el 25 oct y 31 oct por la EC2, en /home/ec2-user/lab_datos)
- **MIMII (sonido, 16 kHz, clips de 10 s, 6 dB):** ventilador id_00, ventilador id_02, válvula id_00, válvula id_02. 60 sanos + 60 con falla por máquina. Archivos mimii_fan.npz y mimii_valve.npz.
- **CWRU (vibración de rodamientos, 4 cargas):** cwru.npz, huella 03a1e944…. Ya sabemos (exp 8 y 9) que ahí TODOS los modelos dan 100. Por eso CWRU no decide nada: se usa solo como control de "no se daña donde todo funciona".
- Los dos dominios se evalúan POR SEPARADO. No se mezclan.
- Protocolo por máquina (el estándar de MIMII, el mismo de los exp 3 a 9): se aprende SOLO con 30 sanos; examen con 30 sanos aparte + 60 fallas; medida AUC (100 perfecto, 50 azar). Todos ven el mismo espectro mel de 64 bandas.

## Los especialistas (módulos permanentes), definidos antes
Tres oídos distintos, cada uno aprende solo con los sanos de la máquina:
- **A. Gauss:** distancia de Mahalanobis sobre 5 cuadros seguidos. Lo clásico y barato.
- **C. Transformer:** predice el cuadro siguiente; puntaje = error de predicción.
- **K. Resonadores:** banco de 64 resonadores con geometría al azar fija (el K1 del exp 7) + cabeza lineal que predice el cuadro siguiente.
Ya sabemos por el exp 7 que sus fuerzas son distintas: K gana en el ventilador id_00 (82 contra 76), C gana en la válvula id_00 (69), y K se hunde en la válvula id_00 (17 a 20, peor que el azar). **Esa es justo la situación que un coordinador debe saber manejar sin que nadie le diga el tipo de máquina.** Se reimplementan desde los documentos (el código del exp 7 no sobrevivió); los números pueden diferir un poco de los del exp 7 y se reportan.

## Las señales que ve el coordinador (calculadas SOLO con los 30 sanos de aprendizaje, nunca con fallas ni con el examen)
1. **Carácter de la señal:** curtosis y factor de cresta de la energía por cuadro (continua o a golpes), pendiente espectral, variabilidad entre cuadros. Son propiedades físicas generales, no identifican la máquina.
2. **Autoconsistencia de cada especialista:** se parte lo sano en 5 pedazos; cada especialista aprende con 4 y puntúa el quinto. Media y dispersión de sus puntajes en sanos que no vio (qué tan "tranquilo" queda con lo sano).
3. **Acuerdo entre especialistas:** correlación de sus puntajes en esos sanos no vistos (si se complementan o se repiten).
4. **Costo** de cada especialista (ms por clip, medido).
Nada de esto usa etiquetas de falla de la máquina examinada.

## El coordinador (CA, aprendido)
- **Política:** regresión ridge que, con las señales de arriba, predice para cada especialista cuánto AUC va a sacar en esa máquina. Pesos de la mezcla = softmax de las predicciones (temperatura fija 5 puntos de AUC). Mezcla por rango (los puntajes de cada especialista se pasan a rango antes de mezclar).
- **Abstención (evidencia insuficiente):** si la diferencia entre la mejor predicción y la segunda es menor de 2 puntos, o si las señales de la máquina quedan fuera del rango visto en desarrollo (más de 2 desviaciones), el coordinador declara insuficiente y usa solo A (la base barata). Se cuenta cuántas veces.
- **Se entrena en las máquinas de desarrollo** (ahí sí se usan sus fallas para saber qué AUC sacó cada especialista) **y queda congelado** antes de abrir las máquinas de examen.
- Dos vueltas: V1 desarrollo = {ventilador id_00, válvula id_00}, examen = {ventilador id_02, válvula id_02}. V2 al revés. El resultado es el promedio de las dos vueltas; se reportan por separado.

## Controles (mismas semillas, mismos datos)
| Sistema | Qué mide |
|---|---|
| A, C, K solos | capacidad aislada |
| **Mejor fijo:** el especialista que mejor promedió en desarrollo, usado en examen | lo que haría alguien sin coordinador |
| Promedio de rangos (sin aprender) | combinación ingenua |
| Stacking: pesos aprendidos en desarrollo con etiquetas (igual que CA, pero sin las señales: un solo peso por especialista para todas las máquinas) | combinación convencional |
| CA sin señales de carácter (solo autoconsistencia y acuerdo) y CA sin abstención | ablaciones |
| Oráculo por máquina: el mejor especialista en cada máquina de examen | techo (no desplegable) |

## Semillas
- Desarrollo y validación del código: semillas 0 a 4 (particiones de sanos y arranque de modelos).
- **Examen: semillas 101 a 105.** Código congelado con huella antes.
- Se permite UNA corrección de programación en validación, registrada. Ningún número de la regla se toca.

## Reglas del examen (AUC en las máquinas de examen, promedio de las 2 vueltas, IC 95 % pareado por semilla)
1. **Recoge el techo.** CA queda a 3 puntos o menos del oráculo en promedio.
2. **Le gana al mejor fijo.** CA − mejor fijo ≥ +3, IC > 0.
3. **Le gana al stacking.** CA − stacking ≥ +2, IC > 0.
4. **No se deja engañar.** En ninguna máquina de examen CA queda más de 5 puntos debajo de A (la base). Esto es lo que mata a quien use K en una válvula.
5. **Las señales importan.** CA − CA sin señales de carácter ≥ +2 (si no, el coordinador no está leyendo el problema, solo la autoconsistencia).
6. **La abstención es sana:** cuando se abstiene, el oráculo tampoco le sacaba más de 3 puntos a A (es decir, se abstiene donde de verdad daba igual). Se reporta la tasa.
7. **Costo:** CA cuesta como máximo 1,3 veces la suma de los especialistas que activa (el coordinador no puede costar más que los oídos).
8. **Control CWRU:** CA ≥ 98 en las 4 cargas (donde todo da 100, no se daña).

**Veredictos:**
- **"El coordinador aprende a elegir"** = pasan 1, 2 y 4.
- **"Y le gana a lo convencional"** = además pasa 3.
- **"Y lee el problema, no solo a sus oídos"** = además pasa 5.

## Honestidad
- Si pasa: con 4 máquinas es un resultado preliminar. Es un coordinador que aprende, en datos reales, y por primera vez fuera del taller inventado. No es emergencia ni inteligencia general. Elegir modelos por meta-señales es técnica conocida (meta-learning); lo nuestro es que encaje en la arquitectura de módulos permanentes y se compruebe con examen reservado.
- Si no pasa: se dice qué regla falló y el 16 se cierra o se rediseña con regla nueva. No se agregan excepciones para que pase.
- Límite conocido: en la vuelta donde el ventilador id_02 queda en desarrollo (todo da 97-98 ahí), las señales de desarrollo son menos informativas. Se dirá cuál vuelta pesó más.

## Qué sigue si pasa
ÉTER-16b: más máquinas de MIMII (bombas y deslizadores, bajar por la EC2), para que el coordinador aprenda con 8 y se examine en 4. Y después el ensamblaje de verdad: varios especialistas a la vez con memoria de trabajo compartida.
