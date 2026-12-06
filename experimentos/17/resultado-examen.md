# ÉTER-17 (Transformer resonante) — resultado OFICIAL del examen (semillas 201-205), 5 dic 2026

Código congelado (mismas huellas que la validación): eter16.py c6c9eedba7506b52… · eter17.py 9564de359510b2ed… · correr17.py fe9563170ff59b58…
Corrido en la VM lab16b (Google Cloud). Nota honesta: el teatrero pidió revisar antes de abrir el examen; se abrió sin cambiar ni una línea de código ni umbral (el crédito vencía el 6 dic). Cualquier corrección que salga de su revisión va a un ÉTER-18 con regla y semillas nuevas.

## Sistemas (promedio de 16 máquinas; semillas 201..205), AUC
- C 83.5 81.5 81.7 81.5 83.4
- C_ancho 82.7 81.6 82.3 81.5 83.3
- R 85.3 84.2 86.1 84.2 86.0
- R_congelado 85.8 84.4 84.5 83.8 84.3
- R_sin_acople 86.8 85.6 84.6 84.6 86.2
- R_placebo 81.8 80.4 82.5 79.9 80.9
- K 80.0 77.8 78.7 76.9 79.6 · stacking_CK 82.3 80.0 80.6 80.1 82.2
- R − C en máquinas fáciles (7): −0.0 · en difíciles (9): +5.0
- Fáciles: fan_id_02, fan_id_06, pump_id_04, pump_id_06, slider_id_00, slider_id_02, slider_id_04

## Reglas
1. R − C = 2.8 [1.7, 4.0] -> PASA
2. R − C_ancho = 2.9 [2.2, 3.5] -> PASA
3. R − R_congelado = 0.6 [−0.7, 1.9] -> FALLA
4. R − R_sin_acople = −0.4 [−1.9, 1.0] -> FALLA
5. R − R_placebo = 4.1 [3.2, 4.9] -> PASA
6. R − stacking_CK = 4.1 [3.0, 5.2] -> PASA
7. peor R − C = −5.9 en valve_id_02 (≥ −5) -> FALLA
8. costo R/C por clip máx 2.34 (≤ 2) -> FALLA
Radio espectral máximo en entrenamiento: 0.9900.

## VEREDICTO OFICIAL: NINGUNO (por las reglas 7 y 8, escritas antes)

## Lo que sí quedó demostrado (con examen reservado)
- Meter un banco de osciladores del propio clip dentro del Transformer le gana al Transformer solo: +2.8 AUC con IC 95 % [1.7, 4.0] que no toca el 0; +5.0 en las máquinas difíciles.
- No es por tamaño (le gana al Transformer agrandado, +2.9) ni por la forma del cálculo (placebo, +4.1), y le gana a juntar especialistas por fuera (+4.1).
- NO se demostró que el acople entre osciladores ni que aprenderlos ayude: sin acople da igual o mejor; congelados casi igual. Lo que sirve es la memoria resonante del propio sonido.
- Fallas reales: una válvula (valve_id_02) cae 5.9 (límite 5) y el costo es 2.34× el de C (límite 2×).

## Siguiente (ÉTER-18, regla nueva)
Quitar el acople (más simple), versión rápida del banco (cálculo en bloque) para bajar el costo, revisar valve_id_02; probar también otras señales (voz, vibración) como pide Edwin. Calabi-Yau / forma geométrica, con su propia regla.
