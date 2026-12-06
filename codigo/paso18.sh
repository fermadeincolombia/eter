#!/bin/bash
# ÉTER-18 — todo el camino hasta la VALIDACIÓN, en orden. Si un paso dice ALTO, se detiene ahí.
# NO congela ni abre el examen (301-305): eso va después de que Edwin y el teatrero vean la validación.
# Uso en Azure:   cd ~/lab18 && nohup bash paso18.sh > ~/paso18.log 2>&1 &
# Mirar cómo va:  tail -20 ~/paso18.log
set -e
cd ~/lab18
source ~/venv18/bin/activate
echo "=== $(date) | ÉTER-18 paso a paso ==="

echo "--- 1. ¿MIMII completo? ---"
ls -la datos/ | grep -E "mimii1[68]_(fan|pump|slider|valve)\.npz" || true
N=$(ls datos/ | grep -cE "^mimii1[68]_(fan|pump|slider|valve)\.npz$" || true)
if [ "$N" != "4" ]; then echo "ALTO: faltan npz de MIMII (hay $N de 4). Revisar ~/descarga.log"; exit 1; fi
tail -3 ~/descarga.log || true

echo "--- 2. DCASE 2021 (gearbox y ToyTrain): primero solo revisar nombres y cantidades ---"
nice -n 10 python3 descargar_dcase18.py --solo-revisar
echo "--- 3. DCASE 2021: bajar solo los clips elegidos ---"
nice -n 10 python3 descargar_dcase18.py

echo "--- 4. Pruebas obligatorias (tamaños, FFT exacta, causalidad, estabilidad) ---"
python3 correr18.py pruebas

echo "--- 5. Espectros mel y manifiestos de A y B (una sola vez) ---"
python3 mels18.py --datos ~/lab18/datos

echo "--- 6. Validación: semillas 0 y 1, SOLO conjunto A ---"
python3 correr18.py calcular --conjunto A --semillas 0 1
python3 correr18.py evaluar --semillas 0 1
python3 correr18.py pruebas_finales --semillas 0 1

echo "--- 7. Huellas (para el registro) ---"
python3 correr18.py huellas
echo "=== $(date) | VALIDACIÓN LISTA. No se congeló ni se abrió el examen. ==="
