# ÉTER-19 — RESULTADO DEL EXAMEN (11 dic 2026). Resultado NEGATIVO, publicado completo (A.11)

Puntajes cerrados ANTES de leer etiquetas: sha256 `cb616250ae37ab6eaeaf799d03db09b4b3736a4f49392248e36ed8b88523e169`
(commit bf29235). `python3 examen19.py evaluar` se corrió UNA vez. Salida textual completa:

```
=== ÉTER-19 EXAMEN (puntajes cb616250ae37ab6e…) ===
V = ['C|ToyDrone_s00', 'C|ToyNscale_s00', 'C|ToyTank_s00', 'C|Vacuum_s00', 'C|bandsaw_s00', 'C|grinder_s00', 'C|shaker_s00'] (n = 7)
Veredicto 1: Falla R1: no se demostró una ventaja de la resonancia frente al Transformer con un número comparable de parámetros entrenables. R2 y R3 exploratorias.
  R1: media +0.21 IC máquinas [-1.11, +1.54] IC semillas [-0.47, +0.89] a favor 4/7 -> FALLA
  R2: media -0.62 IC máquinas [-2.91, +1.66] IC semillas [-1.44, +0.20] a favor 3/7 -> FALLA
  R3: media +0.42 IC máquinas [-0.82, +1.66] IC semillas [-0.24, +1.07] a favor 4/7 -> FALLA
Veredicto 2: R4 PASA | R5 PASA (F 13.5 ms, C 12.9, C ancho 13.6) | R6 r1 FALLA r2 FALLA
R8: equivalentes (IC 90 % [-0.01, +0.62])
Medias en A: {'C': 81.2, 'C_ancho': 81.2, 'F': 85.5, 'L': 85.3, 'N': 82.7, 'DP': 81.4}
Medias en B: {'C': 56.4, 'C_ancho': 56.8, 'F': 56.9, 'L': 56.5, 'N': 56.0, 'DP': 56.7}
Medias en C: {'C': 53.6, 'C_ancho': 54.1, 'F': 54.3, 'L': 54.6, 'N': 54.9, 'DP': 53.9}
Guardado: salida19_examen.json. Todo resultado se publica completo (A.11).
```

## En palabras sencillas
- Veredicto 1 FALLA: en las 7 máquinas nunca vistas (C, DCASE 2023), el modelo con resonancia (F) no le gana de forma
  demostrable al Transformer de tamaño comparable. Las diferencias son de décimas y sus intervalos cruzan el cero.
- En máquinas nuevas (B y C) todos los modelos quedan entre 53,6 y 56,9 de AUC ×100: poco por encima del azar (50).
- En MIMII (A, máquinas conocidas) F es el mejor (85,5), como en la validación, pero A no decide.
- Veredicto 2: R4 y R5 pasan (F tarda 13,5 ms, igual que los demás); R6 falla en los dos sorteos.
- Salida completa: `salida19_examen.json` (copiada textual de lab18 el 11 dic 2026).
