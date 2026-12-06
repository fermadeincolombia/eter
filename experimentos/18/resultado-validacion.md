# ÉTER-18 — resultado de la VALIDACIÓN (semillas 0 y 1, solo conjunto A), 6 dic 2026

Corrido en Azure (Standard D8s_v6), 15:45–16:37 UTC. El examen (301–305) NO se abrió.

## Datos
- MIMII: 16 máquinas a 6 dB, 60 sanos + 60 fallas cada una.
- DCASE 2021 (conjunto B, no se miró en la validación): gearbox (sec 00: 1.001 train, 195 sanos y 105 fallas en
  source_test; sec 01: 1.008/108/108; sec 02: 1.008/108/138) y ToyTrain (1.000/100/100 por sección). Se toman 30 + 30 + 60.

## Sistemas (promedio de 16 máquinas; semilla 0 / semilla 1), AUC
- C 82,8 / 80,8 · C_ancho 82,1 / 81,4
- **R18 85,8 / 84,5** · R18_placebo 81,9 / 81,1 · R18_congelado 85,7 / 84,3 · R18_sin_puerta 85,3 / 84,3
- Máquinas fáciles (6, todos ≥ 95): R18 − C = 0,0 · difíciles (10): **+5,4**
- valve_id_00: C 55,1 → R18 91,5 · valve_id_04: 76,1 → 92,6 · valve_id_06: 52,6 → 69,2 · **valve_id_02: 63,4 → 55,1**

## Reglas
1. R18 − C = 3,4 [IC −1,0; 7,7] → FALLA (con 2 semillas el IC es ancho)
2. R18 − C_ancho = 3,4 [IC −0,8; 7,7] → FALLA
3. R18 − placebo = 3,7 → PASA
4. Peor máquina: valve_id_02 −8,3 (límite −5) → FALLA
5. Costo por clip R18/C máximo 1,24 (límite 2) → PASA (en el ÉTER-17 había sido 2,34)
7. R18 − congelado = 0,1 → FALLA (aprender los osciladores no importa)
8. La puerta no protege valve_id_02 (R18 −8,3; sin puerta −7,0).

**Veredicto de validación: NINGUNO (reglas 1, 2 y 4).** Según la regla, el diseño no se cambia: se congela el código y se
corre el examen una sola vez, en A y en B (máquinas nunca vistas).
