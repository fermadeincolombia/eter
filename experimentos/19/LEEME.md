# ÉTER-19 — pre-registro (publicado el 7 dic 2026, ANTES de escribir el código del examen)

- Regla: `regla-v3-2.md`
- sha256 de la regla: `e9bc79cf7c3e95643544dcd7056ad47d336146a6869acc81f2ce44214ce61b56`
- El examen (semillas 401–410, conjuntos A, B y C) todavía NO se ha corrido. El código del examen se escribe DESPUÉS de
  este commit. La fecha de este commit es la prueba de que la regla quedó fija antes.

## Validación técnica (§10 de la regla): solo MIMII (A), semillas 0 y 1, sorteo 1 — NO decide nada
Terminó el 7 dic 2026, 22:18 UTC. Ningún entrenamiento falló. AUC ×100 por unidad:

| unidad | C | C ancho | F | L | N | D-P |
|---|---|---|---|---|---|---|
| fan_id_00 | 69.2 | 70.6 | 72.6 | 70.0 | 70.0 | 72.1 |
| fan_id_02 | 89.5 | 92.8 | 91.8 | 93.1 | 92.9 | 92.4 |
| fan_id_04 | 82.9 | 89.2 | 88.6 | 87.6 | 88.9 | 90.0 |
| fan_id_06 | 97.4 | 99.9 | 99.7 | 99.7 | 98.5 | 99.4 |
| pump_id_00 | 75.7 | 76.6 | 74.2 | 74.7 | 75.1 | 74.8 |
| pump_id_02 | 47.6 | 42.9 | 42.9 | 43.2 | 40.4 | 43.9 |
| pump_id_04 | 98.1 | 98.8 | 99.1 | 99.1 | 98.2 | 94.4 |
| pump_id_06 | 83.1 | 82.3 | 77.7 | 77.9 | 79.9 | 76.2 |
| slider_id_00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| slider_id_02 | 95.5 | 96.0 | 96.4 | 96.0 | 95.8 | 93.9 |
| slider_id_04 | 100.0 | 99.9 | 100.0 | 100.0 | 99.8 | 99.9 |
| slider_id_06 | 97.9 | 91.2 | 97.8 | 97.8 | 96.7 | 94.9 |
| valve_id_00 | 61.1 | 73.1 | 89.3 | 89.9 | 67.5 | 61.6 |
| valve_id_02 | 63.7 | 65.5 | 66.5 | 69.7 | 65.3 | 59.2 |
| valve_id_04 | 77.2 | 85.8 | 97.9 | 98.6 | 86.3 | 80.6 |
| valve_id_06 | 65.9 | 70.8 | 82.6 | 75.9 | 72.6 | 63.1 |
| MEDIA | 81.6 | 83.5 | 86.1 | 85.8 | 83.0 | 81.0 |

Diferencias (media de 16 unidades; réplica en A; no decide): F−C ancho +2.60 (10 de 16); F−N +3.06 (11 de 16);
F−D-P +5.03 (11 de 16); L−F −0.24 (9 de 16); F−C +4.51 (10 de 16).
Tiempo de entrenamiento por corrida: C y C ancho 2–3 min; F, L, N y D-P ≈ 2,4–2,6 h (1 hilo).

Por la regla (§10), estos números NO cambian nada: ni hiperparámetros, ni modelos, ni umbrales. Lo que decide es el
examen en C (DCASE 2023), con 10 semillas y 2 sorteos.

## Examen: puntajes cerrados (11 dic 2026), ANTES de leer etiquetas
sha256 de `puntajes19.json`: `cb616250ae37ab6eaeaf799d03db09b4b3736a4f49392248e36ed8b88523e169`
(ver `puntajes19-sha256.md`). La evaluación se corre después de este commit, una sola vez.
