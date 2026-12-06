# Laboratorio ÉTER-16: resultado de la VALIDACIÓN (16 nov 2026). El examen NO se abrió.

Regla: claude/laboratorio-eter-16-regla.md (escrita antes). Código: claude/codigo/eter16.py y correr16.py. Datos: mimii_fan.npz, mimii_valve.npz (ventiladores y válvulas id_00 e id_02, 6 dB) y cwru.npz (huella 03a1e944…, verificada).

## Qué se hizo
- Se programaron los tres especialistas (A Gauss, C transformer pequeño, K resonadores con geometría al azar), las señales del coordinador y el coordinador aprendido (CA), el stacking y los controles, exactamente como dice la regla.
- Validación con las semillas 0 y 1 (de las 0 a 4 previstas). **Las semillas del examen (101 a 105) no se abrieron.**

## Los especialistas, con datos reales (AUC, semillas 0 y 1)
| Máquina | A Gauss | C Transformer | K Resonadores |
|---|---|---|---|
| Ventilador id_00 | 74,5 / 69,2 | 76,4 / 70,8 | 70,7 / 70,7 |
| Ventilador id_02 | 94,2 / 97,2 | 93,7 / 94,7 | 93,6 / 95,9 |
| Válvula id_00 | 43,1 / 37,5 | 66,8 / 43,3 | 20,9 / 21,3 |
| Válvula id_02 | 54,5 / 40,1 | 70,3 / 56,5 | 67,6 / 59,7 |
| CWRU (4 cargas) | 100 | 100 | 100 |
Se confirma lo del exp 7: K se hunde en la válvula id_00 (21, peor que el azar) y C es el mejor en las válvulas. Los números no son idénticos a los del exp 7 (el código se reimplementó; K dio menos en el ventilador id_00).

## Lo que se encontró: el coordinador NO puede aprender con 2 máquinas de desarrollo
- **Corrección registrada (la única permitida):** la regla entrenaba el coordinador con una fila por máquina de desarrollo (2 filas). Con eso la "desviación" de las señales no existe y la abstención se dispara siempre. Se corrigió a 3 sub-particiones por máquina (6 filas por vuelta).
- **Aun así, en las 8 decisiones de examen (2 semillas × 2 vueltas × 2 máquinas) el coordinador se abstuvo las 8 veces** y respondió con A. Causas, vistas en el diagnóstico:
  1. Las señales de la máquina nueva quedan "fuera del rango" de desarrollo en 1 a 8 de las 14 señales. Con 2 máquinas de desarrollo, cualquier máquina nueva es "nueva".
  2. Las predicciones de AUC salen disparatadas (predice 26 a 57 cuando lo real es 54 a 97): una regresión con 14 señales y 6 filas que vienen de solo 2 máquinas no puede extrapolar.
- **CA sin abstención** tampoco acierta de forma sistemática: en la válvula id_00 (semilla 0) sacó 48,7 contra 66,8 del oráculo; en el ventilador id_00, 71,7 contra 76,4.
- Es decir: **la regla del 16 no es ejecutable tal como está**. No es que el coordinador pierda: es que no hay con qué aprender. Cuatro máquinas (2 para aprender, 2 para examinar) son muy pocas para una política de selección, aunque ya lo habíamos advertido en la regla.

## Veredicto
**ÉTER-16 (versión 1): NO EJECUTABLE.** El examen no se corre, para no gastar las semillas reservadas en una prueba que no puede pasar ni fallar con sentido. El aviso escrito antes ("son solo 4 máquinas; es poco") resultó ser el problema entero, no un matiz.

## Lo que sí queda
- Los tres oídos funcionan con datos reales y se comportan distinto por máquina: el problema de coordinación existe de verdad.
- El control CWRU se cumple (100 en todo; el coordinador no daña nada).
- Una política que decide por máquina necesita **muchas máquinas**. MIMII tiene 16 a 6 dB (4 ventiladores, 4 válvulas, 4 bombas, 4 deslizadores); nosotros solo bajamos 4.

## Siguiente paso (propuesta): ÉTER-16b, con las 16 máquinas de MIMII
- Bajar por la EC2 las 16 máquinas a 6 dB (60 sanos + 60 fallas por máquina), como se hizo el 25 de octubre. Script: laboratorio/descargar_mimii16.py.
- Desarrollo con 12 máquinas, examen con 4 (una de cada tipo), en 4 vueltas (cada máquina queda en examen una vez). Semillas de examen 101 a 105, intactas.
- Mismo coordinador, pero con la lección aprendida: abstención por distancia global (no por "cualquier señal fuera") y pocas señales (el carácter de la señal y la autoconsistencia). Regla nueva, escrita antes.
