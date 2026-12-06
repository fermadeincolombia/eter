# ÉTER — neuronas que resuenan y escuchan las máquinas antes de que fallen

*English version: [README.md](README.md)*

ÉTER es un laboratorio abierto de **Edwin Fernando López Tuberquia** (ingeniero mecánico, diez años en mantenimiento
minero, Antioquia, Colombia). La idea: en vez de neuronas que se prenden y se apagan, neuronas que **resuenan**, como
cuerdas. Una señal entra, excita el campo, el campo se mueve, y ese movimiento entrega la respuesta.

Empiezo por lo que mejor conozco: las **máquinas**. Una máquina suena distinto antes de fallar.

## Cómo trabaja este laboratorio (regla escrita antes)

1. **La regla se escribe y se publica antes del código:** pregunta, modelos, controles, semillas, umbrales y veredictos.
2. Un revisor independiente la audita (anexo) **antes** de ver cualquier resultado.
3. El código se valida con pocas semillas; se permite **una** corrección de programación registrada; ningún umbral cambia.
4. El código se **congela con huellas sha256** y solo entonces se abren, una vez, las semillas reservadas del examen.
5. El veredicto es el que dice la regla. **Lo que falla también se publica.**

## Resultados hasta hoy (datos reales: sonidos industriales MIMII, 16 máquinas)

| Experimento | Pregunta | Veredicto oficial |
|---|---|---|
| ÉTER-16 | ¿Un coordinador aprende a escoger el "oído" correcto para cada máquina? (4 máquinas) | **No ejecutable**: muy pocas máquinas para aprender. El examen no se abrió. |
| ÉTER-16b | Lo mismo con las 16 máquinas de MIMII a 6 dB | **Ninguno.** El coordinador fue peor que usar siempre el Transformer (−1,6 AUC, IC 95 % −2,1 a −1,0). |
| ÉTER-17 | 32 osciladores acoplados y aprendidos **dentro** de un Transformer del mismo tamaño | **Ninguno** (fallaron 2 de 8 reglas). Pero en el examen reservado el Transformer resonante le ganó al Transformer solo por **+2,8 AUC (IC 95 % 1,7 a 4,0)**, a un Transformer más ancho del mismo tamaño (+2,9) y a un placebo (+4,1); **+5,0 en las máquinas difíciles**. Falló porque una válvula cayó 5,9 puntos (límite 5) y costó 2,34 veces (límite 2). El acople y aprender los osciladores **no** ayudaron. |
| ÉTER-18 | Más simple y rápido: 32 osciladores **sin acople**, calculados exactos por FFT, con una puerta que arranca en 0; probado también en **máquinas nunca vistas** (DCASE 2021 gearbox y ToyTrain) | **Regla y código publicados; el examen aún no se corre.** |

Reglas y resultados completos: [`experimentos/`](experimentos/). Código: [`codigo/`](codigo/).

## Notas honestas

- Los osciladores lineales calculados por convolución se parecen a los modelos de estado (S4, LRU, LinOSS). ÉTER no dice
  inventar esa familia: prueba, con examen reservado, placebos y máquinas nuevas, si una memoria resonante física y
  pequeña ayuda a escuchar fallas.
- Son resultados preliminares en datos públicos. En MIMII las semillas nuevas barajan los mismos clips; por eso la
  prueba independiente del ÉTER-18 son las máquinas de DCASE que nunca se vieron.
- El código del ÉTER-16b (`eter16b.py`, `correr16b.py`) corrió en una máquina de la nube que ya se borró; sus huellas
  sha256 están en los resultados y los archivos se agregan cuando se recuperen.
- Los experimentos anteriores (1 a 15c: osciladores, redes de cuerdas, un taller simulado) también tuvieron regla
  escrita antes; ninguno se usa aquí como evidencia. Se agregan en `archivo/`.

## Datos

Este repositorio **no trae audio**. Los programas bajan los conjuntos públicos de Zenodo. Ver [DATOS.md](DATOS.md).

## Licencia

Código y documentos: MIT ([LICENSE](LICENSE)). Los conjuntos de datos conservan su propia licencia ([DATOS.md](DATOS.md)).
