# ÉTER-16b — resultado de la VALIDACIÓN (semillas 0 y 1), 5 dic 2026

Corrido en la VM lab16b de Google Cloud (e2-standard-8). Terminó Sat Dec 5 04:12:53 UTC 2026. El examen (101-105) NO se había abierto.

## Tabla visible (semilla 0, semilla 1), AUC
- stacking 80.8 / 79.3
- mejor_fijo (C) 82.7 / 80.7
- promedio 80.3 / 78.5
- A 79.0 / 76.8
- C 82.7 / 80.7
- K 78.3 / 77.9
(la fila de CA y del oráculo quedó arriba, fuera de la captura)

## Reglas
1. oráculo − CA = 2.4 (≤ 3) → PASA
2. CA − mejor fijo = −1.2 [−5.8, 3.4] → FALLA
3. CA − stacking = 0.4 [−0.3, 1.1] → FALLA
4. peor CA − A por máquina = −2.6 en valve_id_00 (≥ −5) → PASA
5. CA − CA sin carácter = 0.6 (≥ 2) → FALLA
6. abstención 15/32 (47 %); oráculo − A cuando se abstiene = 1.3 → PASA
7. costo CA / activados = 1.000 → PASA
8. CWRU: NO CORRIDA

VEREDICTO (validación): NINGUNO. El coordinador no le gana a usar siempre el Transformer (C).

## Huellas del código (congeladas para el examen)
- eter16.py c6c9eedba7506b52140878b70843f97fcdb0dbcad31bd88b80396e0e0403b652
- eter16b.py df1ef3fad6c5412903a609a2e7c446ce02d7cb570904434c0d5c2427c0fdbdc8
- correr16b.py abe2e685273150afa11ceccc68948697a2e8e373a24c99f5252c5d84842483ef

## Decisión
Sin corrección de código (no hubo error de programación; es resultado). Se corre el examen 101-105 con el código congelado para el registro oficial, y luego se BORRA la VM (antes del 6 dic).
