# ÉTER-18 — resultado del examen (semillas 301–305, conjuntos A y B) — 6 dic 2026

Corrido una sola vez en Azure (lab18, D8s_v6, solo CPU), con el código congelado. 110 de 110 corridas
(semilla × unidad) terminadas, **sin interrupciones**. 77 minutos de reloj; 7,4 h de proceso en A y 2,7 h en B.

- Congelado: `congelado18.json` sha256 553e9037294f242bbfd10034792c65fd389844f42f2e03004cbab613c5ae0e8e
- Huellas del código al correr el examen (iguales a las publicadas en ESTADO.md antes del examen):
  eter16.py c6c9eedba7506b52 · eter18.py fdd8072e2d7cbc29 · mels18.py b0a95d2c064c3054 ·
  correr18.py 167d3e1dd2ab5910 · descargar_dcase18.py 15592273f83f7da2
- Salida completa, sin tocar: `examen18.log` (sha256 8d55a6be5bd30f749415d464a109cc59031873812cfb5f07d51ea5152eb27243)
  y `salida18_examen.json` (sha256 2a05600dbef49f5827632f85e2402bc8ec6cbe1f88f0e8a26582078805b4764d).

## Veredicto oficial (el que da la regla)

**"Memoria resonante rápida que escucha mejor (en MIMII)"** — reglas 1, 2, 3, 4 y 5 PASAN.
**No** alcanza "…y se sostiene en máquinas nuevas": **la regla 6 FALLÓ.** Tampoco "…y aprender los osciladores
importa": la regla 7 FALLÓ.

La regla dice que el veredicto que vale para contarlo afuera es el que incluye la 6. **No lo logramos.** Se publica así.

## Reglas

| # | Regla | Resultado | ¿Pasa? |
|---|---|---|---|
| 1 | A: R18 − C ≥ +2, IC sin tocar 0 | +3,0 [2,4 ; 3,5] | PASA |
| 2 | A: R18 − C ancho ≥ +1,5, IC sin tocar 0 | +3,2 [2,4 ; 4,0] | PASA |
| 3 | A: R18 − placebo ≥ +2 | +4,0 [3,3 ; 4,7] | PASA |
| 4 | A: ninguna máquina más de 5 puntos debajo de C | peor −4,3 (valve_id_02) | PASA |
| 5 | Costo por clip ≤ 2 × C (máximo visto) | 1,17 × | PASA |
| 6 | B (máquinas nunca vistas): R18 − C ≥ +1, IC sin tocar 0 | +1,1 [−0,1 ; 2,2] | **FALLA** (el IC toca el 0) |
| 7 | A: R18 − R18 congelado ≥ +1 | +0,2 [−0,2 ; 0,5] | **FALLA** |
| 8 | ¿La puerta protege? peor máquina | R18 −4,3 · sin puerta −5,6 (ambas valve_id_02) | (explicación) |

Las reglas 3 y 7 no exigen IC: su evidencia es más débil que la de 1, 2 y 6.

## Lo que aprendimos (sin adornos)

1. **En MIMII la memoria resonante ayuda de verdad, y ahora sin dañar ni costar de más.** El 17 había dado +2,8 pero
   tumbaba valve_id_02 (−5,9) y costaba 2,34×. El 18 da +3,0, la peor máquina queda en −4,3 y cuesta 1,17×.
   La ganancia está en las máquinas difíciles (+5,2); en las fáciles es 0,1. Las válvulas id_00, 04 y 06 suben
   entre 12 y 28 puntos.
2. **En máquinas que nunca vio (DCASE gearbox y ToyTrain) la ventaja casi desaparece (+1,1, IC −0,1 a 2,2).**
   Esa era la prueba independiente. Recordatorio escrito antes: A no es independiente (mismos clips barajados y el
   diseño del 18 nació del 17).
3. **Aprender los osciladores no importa:** con frecuencias y amortiguamientos al azar y congelados se obtiene lo mismo
   (85,4 contra 85,6 en el promedio de A de las 5 semillas). Lo que ayuda es tener una memoria resonante, no afinarla.
4. **La puerta protege un poco:** sin puerta, valve_id_02 cae a −5,6 (habría fallado la regla 4); con puerta, −4,3.
5. Ruido de DCASE: en B todos los modelos quedan entre 60 y 64 de AUC promedio; ToyTrain sección 00 queda cerca de 40
   para todos (peor que el azar). Es un conjunto difícil para este tipo de puntaje (error de predicción del cuadro mel).

## Qué NO se puede decir
- No se puede decir que ÉTER-18 "funciona en máquinas nuevas".
- No se puede decir que los osciladores aprendidos sean mejores que unos al azar.
- Lo que sí se puede decir: en MIMII, con examen reservado, controles de tamaño y placebo, una memoria resonante pequeña
  dentro de un Transformer del mismo tamaño mejora la detección de fallas (+3,0 AUC), sin dañar ninguna máquina más de 5
  puntos y a 1,17× el costo.

No se cambia ningún número de la regla ni se agregan excepciones. Cualquier idea nueva (por ejemplo, por qué falla en
DCASE) va en un ÉTER-19 con regla propia, escrita antes.
