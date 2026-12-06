# Datos / Data

Este repositorio no contiene audio. Los programas leen de Zenodo solo los clips elegidos (nombres ordenados, tomados a
intervalos iguales; nadie escoge a mano) y guardan la huella sha256 de cada uno en un manifiesto.

This repository contains no audio. Scripts read only the selected clips from Zenodo (sorted names, taken at equal
intervals; nothing is hand-picked) and record the sha256 of each one in a manifest.

| Conjunto / Dataset | Uso / Use | Fuente / Source | Licencia / License |
|---|---|---|---|
| MIMII (6 dB: fan, pump, slider, valve × id_00/02/04/06) | ÉTER-16, 16b, 17, 18 (conjunto A) | Purohit et al., 2019 — Zenodo 3384388 | CC BY-SA 4.0 |
| DCASE 2021 Task 2, Development (gearbox, ToyTrain; secciones 00–02; solo dominio fuente) | ÉTER-18 (conjunto B, máquinas nunca vistas) | Zenodo 4562016 | CC BY-NC-SA 4.0 (**no comercial**) |
| CWRU (rodamientos / bearings) | Control en ÉTER-16 | Case Western Reserve University Bearing Data Center | Ver la fuente |

**Importante / Important:** DCASE 2021 es **no comercial**. Aquí se usa solo para investigación abierta. Ningún modelo
entrenado con esos audios se usa en un producto comercial, y los audios no se vuelven a publicar.
DCASE 2021 is **non-commercial**. It is used here only for open research; no model trained on it is used in a
commercial product, and the audio is not redistributed.

Referencias / References:
- H. Purohit et al., "MIMII Dataset: Sound Dataset for Malfunctioning Industrial Machine Investigation and Inspection",
  DCASE Workshop 2019.
- Y. Kawaguchi et al., "Description and Discussion on DCASE 2021 Challenge Task 2: Unsupervised Anomalous Sound
  Detection for Machine Condition Monitoring under Domain Shifted Conditions", DCASE Workshop 2021.
