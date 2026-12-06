# ÉTER-17 (Transformer resonante) — resultado de la VALIDACIÓN (semillas 0 y 1), 5 dic 2026

Corrido en la VM lab16b (Google Cloud). Terminó Sat Dec 5 18:31:59 UTC. El examen (201-205) NO se había abierto.
Estabilidad (Anexo A.1): 1.000 bancos × 10.000 pasos, radio espectral máx 0,9900, estado máx 2025,2 -> PASA.
Tamaños: C 38.144 · C_ancho 41.498 · R y variantes 41.456 (rango 34.330-41.958).

## Sistemas (promedio de 16 máquinas; semilla 0, semilla 1), AUC
- C 82.7 80.7 · C_ancho 82.3 81.6
- R 85.0 84.0 · R_congelado 84.2 83.3 · R_sin_acople 85.2 84.5 · R_placebo 80.7 79.8
- K 78.3 77.9 · stacking_CK 81.1 79.7
- R − C en máquinas fáciles (5): −0.1 · en difíciles (11): +4.1
- Máquinas fáciles: fan_id_06, pump_id_04, slider_id_00, slider_id_02, slider_id_04

## Reglas
1. R − C = 2.8 [−4.4, 10.0] -> FALLA (promedio ≥ 2, pero con 2 semillas el IC toca 0)
2. R − C_ancho = 2.5 [1.1, 4.0] -> PASA
3. R − R_congelado = 0.8 -> FALLA (≥ 1)
4. R − R_sin_acople = −0.4 -> FALLA
5. R − R_placebo = 4.3 -> PASA
6. R − stacking_CK = 4.1 -> PASA
7. peor R − C = −10.1 en valve_id_02 -> FALLA
8. costo R/C por clip máx 2.06 -> FALLA (≤ 2)

VEREDICTO (validación): NINGUNO.

## Lectura honesta
- Hay señal: R le gana a C (+2.8) y no es por tamaño (pasa la 2) ni por la forma del cálculo (pasa la placebo, +4.3); la mejora está en las máquinas difíciles (+4.1).
- Pero la razón NO parece ser el acople ni el aprendizaje de los osciladores: sin acople da igual o mejor, y congelados casi igual. Lo que ayuda es tener la memoria larga de un banco de osciladores del propio clip.
- valve_id_02 se cae 10 puntos y el costo pasa por poco (2.06).

## Huellas (congeladas para el examen)
eter16.py c6c9eedba7506b52… · eter17.py 9564de359510b2ed… · correr17.py fe9563170ff59b58…
