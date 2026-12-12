# ÉTER-19 — puntajes del examen CERRADOS (A.9 paso 3)

- Archivo: `puntajes19.json` (100 entrenamientos: semillas 401–410 × sorteos 1–2; conjuntos A, B y C)
- sha256: `cb616250ae37ab6eaeaf799d03db09b4b3736a4f49392248e36ed8b88523e169`
- Cerrado el 11 dic 2026 (examen calculado en 260 min tras reanudar; ningún entrenamiento falló).

Este commit se hace ANTES de correr `python3 examen19.py evaluar`. Hasta este momento no se ha abierto
`ground_truth_data` ni `ground_truth_attributes` de C (candado en open(), A.10 punto 9). Las etiquetas se leen
por primera vez en el paso 4 (evaluar), que se corre una sola vez. Si el sha256 de `puntajes19.json` que se
publique con el resultado no es este, el resultado no vale.
