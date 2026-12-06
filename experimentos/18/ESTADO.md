# ÉTER-18 — estado (6 dic 2026)

- Regla escrita y auditada (Anexo A) el 5 dic 2026, ANTES del código: `regla.md`.
- Código escrito el 6 dic 2026: `codigo/eter18.py`, `correr18.py`, `mels18.py`, `descargar_dcase18.py`, `paso18.sh`.
- Pruebas obligatorias (en Azure, 6 dic): tamaños PASA · FFT = paso a paso, error 5,94e-8 (< 1e-4) PASA ·
  causalidad 0,0 PASA · estabilidad (1.000 bancos × 10.000 pasos) PASA.
- **Validación hecha** (semillas 0 y 1, solo conjunto A): ver `resultado-validacion.md`. Veredicto de validación: NINGUNO.
- Examen (semillas 301–305, conjuntos A y B a la vez): esta sección se publicó ANTES del examen (commit c9e5b76).
- **Examen HECHO el 6 dic 2026** con el código congelado (huellas iguales a las de abajo). Ver `resultado-examen.md`.
  Veredicto oficial: **"Memoria resonante rápida que escucha mejor (en MIMII)"** (reglas 1–5 pasan).
  **La regla 6 (máquinas nunca vistas) FALLÓ** (+1,1, IC −0,1 a 2,2) y la 7 también (+0,2).

Huellas sha256 del código que se congela:
- eter16.py c6c9eedba7506b52140878b70843f97fcdb0dbcad31bd88b80396e0e0403b652
- eter18.py fdd8072e2d7cbc292efc4477ac6b727db2b2945ee6f57af1aa5c66946aa17e62
- mels18.py b0a95d2c064c30548b1fd97766d16653c0fb8033cc0190c02541673d4b6e3be5
- correr18.py 167d3e1dd2ab5910b324b377f6893227a9eeca07f89c9d46f6abf4a9c5d40327
- descargar_dcase18.py 15592273f83f7da27ba8d74542c8b37c2d0e7521c8d85455f8732d5b97c2aed2
Manifiestos: A 5541943a7bed8529e38b0fdbdc3ea3ef5dca4691249b3a1af9228389bd092c80 · B 5f78a7f88df111457affa480ade5f5a2d74f9ee45a4dc8d977240e9be585de92
