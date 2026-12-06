# ÉTER-16b — resultado OFICIAL del examen (semillas 101-105), 5 dic 2026

Código congelado (mismas huellas de la validación): eter16.py c6c9eedba7506b52…, eter16b.py df1ef3fad6c54129…, correr16b.py abe2e685273150af…
Corrido en la VM lab16b (Google Cloud), terminó Sat Dec 5 ~18:08 UTC.

## Sistemas (promedio de 16 máquinas; semillas 101..105)
- oráculo 83.4 84.5 83.1 85.2 83.2
- CA 80.9 80.7 80.2 82.8 81.4
- CA sin abstención 81.0 81.3 80.9 82.9 81.1
- CA sin carácter 80.6 81.6 80.5 83.0 80.9
- stacking 80.7 81.2 80.3 82.1 80.5
- mejor fijo (C) 82.5 83.0 81.9 84.2 82.4
- promedio 79.6 80.5 79.5 81.3 79.6
- A 77.6 78.0 78.1 79.0 77.7 | C 82.5 83.0 81.9 84.2 82.4 | K 77.9 79.3 77.8 79.5 77.9
Máquinas donde los tres dan ≥ 95: fan_id_06, pump_id_04, slider_id_00, slider_id_02.

## Reglas
1. oráculo − CA = 2.7 (≤ 3) → PASA
2. CA − mejor fijo = −1.6 [−2.1, −1.0] → FALLA (el IC queda entero por debajo de 0: CA es peor que usar siempre C)
3. CA − stacking = 0.3 [−0.5, 1.0] → FALLA
4. peor CA − A por máquina = −3.1 en pump_id_02 → PASA
5. CA − CA sin carácter = −0.1 → FALLA
6. abstención 24/80 (30 %); oráculo − A cuando se abstiene = 3.2 (≤ 3) → FALLA
7. costo = 1.000 → PASA
8. CWRU: NO CORRIDA

## VEREDICTO OFICIAL: NINGUNO
El coordinador que escoge desde afuera entre A, C y K no aprende a elegir mejor que usar siempre el Transformer C.
Coincide con la validación (semillas 0 y 1). Lección que da origen al ÉTER-17: la mezcla tiene que nacer adentro de la arquitectura.
