# ÉTER-21 — Adenda: costo acumulado registrado en Azure y punto A.10.9

**27 de diciembre de 2026.** Lo redactó Code. Incluye los cambios que pidió el Teatrero. No es un dictamen: la conclusión está en el §3.

Completa el §12, punto 1, de `informe21_resultados_v7_26dic.md`, que dejó el costo final PENDIENTE. No cambia resultados, veredictos, reglas, código ni documentos publicados. Para escribirla no se encendió lab18, no se abrieron los archivos de custodia y no se calcularon sus huellas.

## 1. Costo acumulado registrado en Azure (consulta del 27 dic 2026): USD 29,01

**No es una factura, y Azure puede ajustarlo.** La factura de diciembre no se ha cerrado.

**De dónde sale:** Azure, Cost Management, Análisis de costos, vista «Recursos», filtro del grupo `lab-eter`. Lo leyó Code el 27 de diciembre de 2026, hacia las 20:05 UTC, en la sesión que abrió el custodio.

**Periodo:** del 18 al 26 de diciembre de 2026, días completos.
- **Inicio:** el 18 de diciembre a las 17:33:57 UTC lab18 se encendió por primera vez para ÉTER-21. Antes llevaba apagada desde el 12 de diciembre.
- **Fin:** el 26 de diciembre fueron la evaluación y el último uso de lab18 para ÉTER-21.

| Día | Máquina (lab18) | Disco | IP | Total, USD |
|---|---|---|---|---|
| 18 dic | 1,48 | 0,20 | 0,12 | 1,81 |
| 19 dic | 0,00 | 0,15 | 0,12 | 0,27 |
| 20 dic | 0,00 | 0,15 | 0,12 | 0,27 |
| 21 dic | 2,09 | 0,22 | 0,12 | 2,43 |
| 22 dic | 5,19 | 0,19 | 0,12 | 5,49 |
| 23 dic | 5,02 | 0,21 | 0,12 | 5,35 |
| 24 dic | 4,95 | 0,30 | 0,12 | 5,37 |
| 25 dic | 4,68 | 0,21 | 0,12 | 5,01 |
| 26 dic | 2,70 | 0,19 | 0,12 | 3,01 |
| **Total que muestra Azure** | **26,11** | **1,82** | **1,08** | **29,01** |

En los días 18 y 22 las partes difieren del total en USD 0,01, por redondeo.

### 1.1 Lo que estaba PENDIENTE en el informe

| Qué faltaba conciliar | Valor |
|---|---|
| Periodo | 18 a 26 de diciembre de 2026 |
| Recursos atribuibles | lab18, su disco y su IP. No se encontró otro uso de lab18 en esos días; ÉTER-23 se hizo sin lab18 ni Azure |
| Costo de la ejecución | **USD 2,48, calculado:** examen, 6,14 h × USD 0,403 = 2,47; evaluación, 31 s, menos de 0,01. Azure no cobra por tarea, así que no lo muestra aparte |
| Disco e IP | USD 2,90 (1,82 + 1,08) |
| Resto de la máquina encendida | USD 23,63 (26,11 − 2,48): preparación, validación, ensayos, congelación, comprobaciones e inactividad |
| Inactividad de la máquina | **No se puede separar completa:** no hay un registro continuo de uso. Se identifican dos tramos, abajo |
| Costo acumulado registrado frente al tope de USD 35 | **29,01: USD 5,99 por debajo**, según la consulta del 27 dic 2026 |

Tramos en que lab18 siguió encendida sin que conste trabajo, a USD 0,403 por hora:
- Tras congelar la v0.14: 24 dic, 23:35, a 25 dic, 04:30 UTC. Son 4,9 h, unos USD 1,99.
- Tras terminar el examen: 26 dic, 00:46 a 06:00 UTC. Son 5,2 h, unos USD 2,11.

Suman unos USD 4,10, que ya están dentro de los 23,63. Son un mínimo, no toda la inactividad.

### 1.2 Comprobaciones
- **Contra los encendidos.** Las horas del registro de arranques de lab18, por USD 0,403, dan lo que Azure cobró cada día del 18 al 25, con diferencias de hasta USD 0,01. Del 26 se tiene el tramo hasta las 06:00 UTC (USD 2,42); los USD 0,28 restantes, unos 42 minutos, corresponden a los encendidos cortos de esa tarde.
- **Contra la regla v0.15 (USD 22,95).** Coincide con lo cobrado del 18 al 24 más la madrugada del 25.
- **Contra la estimación del informe (USD 28,60).** Era baja en USD 0,41, porque Azure aún no mostraba todo lo del 26.

### 1.3 Límites
- Es lo que mostraba el panel de Azure el 27 de diciembre. No es una factura y Azure puede ajustarlo.
- El total de diciembre del grupo, USD 65,19, incluye gasto anterior a ÉTER-21 y no es su costo.
- El disco y la IP siguen cobrando unos USD 0,27 al día con lab18 apagada. Lo posterior al 26 de diciembre no se incluye.

## 2. Punto A.10.9

### 2.1 Qué es
Es el punto 9 de la verificación de **ÉTER-19** (regla v3.2, anexo A.10):

> Ningún archivo de `ground_truth_data` ni `ground_truth_attributes` es abierto por el código antes del paso 4 (revisión del código + registro de archivos abiertos).

El dictamen del Teatrero del 26 de diciembre, sobre las huellas del 18 de diciembre, señaló que la restricción operativa de ÉTER-19 A.10.9 no se heredaba automáticamente. Esto no contradice que las reglas de ÉTER-21 v0.3 y v0.15 incorporen una remisión expresa: el §10, paso 7, indica que `verificar21` debe aplicar «lo de verificar19 (ÉTER-19 A.10) más» las comprobaciones adicionales allí señaladas. Esta remisión expresa debe considerarse al evaluar el procedimiento de ÉTER-21. La evidencia disponible sobre A.10.9 se describe a continuación y no permite certificar íntegramente el cumplimiento de esa parte del procedimiento.

### 2.2 Lo que se encontró
Son copias guardadas desde el 8 de diciembre de 2026. Ninguna contiene etiquetas ni nombres de clips. Horas en UTC.

| Hora | Registro | Qué dice |
|---|---|---|
| 8 dic, 15:55 | un congelado anterior, con «anulado_punto9» en el nombre | Solo se conocen su nombre, hora y huella. **El motivo de la anulación no consta** (§2.5) |
| 8 dic, 15:59:24 | `congelado19.json` | El congelado que se usó |
| 8 dic, 15:59:26 | `verificar19.json` | Los 10 puntos en verde. El 9: «solo "evaluar" (paso 4) quita el candado; ground_truth_attributes nunca se abre» |
| 8 dic, 16:00:52 | bitácora | Empieza el examen |
| 8 dic, 16:20 | `auditoria_punto9.txt` | Revisión aparte del código: «TODO BIEN». El candado se abre en un solo lugar y el código es igual al congelado |
| 8 dic, 16:27 | `acceso_etiquetas.txt` | Último acceso a los 14 archivos de etiquetas y atributos: 6 dic, 23:59:49, el mismo segundo en que quedaron escritos en el disco |
| 11 dic, 17:27:23 a 21:47:47 | bitácora | El examen se reanuda y termina |
| 12 dic, 00:31:44 | bitácora | Puntajes cerrados, con la huella publicada `cb616250…` |

### 2.3 Qué demuestran y qué no
- **Revisión del código: consta.** Está hecha dos veces, por `verificar19` y por la auditoría aparte.
- **Registro de archivos abiertos: consta solo en parte.**
  - `verificar19` no lo incluye: su punto 9 revisa el código.
  - Lo que hay son fechas de último acceso, no una lista de aperturas. Se tomaron 26 minutos **después** de empezar el examen, y la regla lo pedía antes.
  - Por la configuración del disco (`relatime`), una lectura normal habría cambiado esas fechas. Eso indica que nadie leyó los archivos entre el 6 de diciembre y las 16:27 UTC del 8.
- **Del 8 de diciembre, 16:27 UTC, al cierre de puntajes: no se encontró registro de accesos.** Para ese tramo queda el candado del programa, que lo detiene si intenta abrir esos archivos antes de evaluar. El candado solo cubre ese programa.

**Lo ya publicado:** `puntajes19-sha256.md` dice «no se ha abierto» y lo apoya en el candado. El artículo de ÉTER-16 a 19 cita la auditoría automática del código. Ninguno de los dos menciona el registro de accesos ni el congelado anulado.

### 2.4 Conclusión sobre A.10.9
No se encontró evidencia de apertura anticipada de los archivos protegidos. La revisión del código y del mecanismo de bloqueo consta en los registros descritos. Sin embargo, el registro de accesos es parcial y posterior al inicio del examen, por lo que no permite certificar íntegramente el cumplimiento de A.10.9 durante todo el periodo exigido. Tampoco demuestra que hubiera una apertura anticipada.

### 2.5 Congelado anulado
No se recuperó documentación que explique la anulación del congelado del 8 de diciembre a las 15:55 UTC. No se atribuye una causa ni se presume que fuera meramente técnica. No se puede determinar si afectó reglas, código o condiciones del examen. Es una limitación de trazabilidad y no constituye por sí sola evidencia de una desviación. No se buscó en lab18, que siguió apagada.

### 2.6 Dónde se buscó
En las copias que guarda el custodio, en lo publicado de ÉTER-19 y ÉTER-21 y en las conversaciones de trabajo guardadas. No se buscó en lab18, que siguió apagada. Allí están la bitácora completa y el congelado anulado; las líneas de la bitácora citadas aquí salen de una lectura del 21 de diciembre.

### 2.7 Huellas SHA-256
Estos archivos no son de custodia ni están publicados. La huella de `congelado19.json` sí lo está, en el artículo de ÉTER-16 a 19.

| Archivo | SHA-256 |
|---|---|
| `verificar19.json` | `a618e3147a791e977a60482571bd79a7e8032d4cec3cbe4ffec5b141edd43b1b` |
| `congelado19.json` | `df922dc59706705092be8cf8a9a883ce1669e9344f1e7892d0017bf894ac24ee` |
| `examen19.py` | `575bf13046c067c7376ad1697ab81a688b5d24b1424978ba36542e3b604f5219` |
| `auditar_punto9.py` | `1c12ec8a535944bcee85fd0837e3583f6b94437b23197069a2667c130f4cc1c7` |
| `auditoria_punto9.txt` | `e987c57d3f054919f912585b5fb9e7ab45cfb82ed5dbe581f4530958cb7d440f` |
| `acceso_etiquetas.txt` | `d83758026f246575ec9eed97c9a403c73d2361ad6c24d90380c103cb77614986` |
| congelado anulado (huella anotada el 21 dic, no recalculada) | `8cfbc9db607e331c024420b93daa1ea140b1430c6548dfdcb70c3b8e881fa674` |

## 3. Conclusión
- **Costo:** el costo acumulado registrado en Azure (consulta del 27 dic 2026) es de USD 29,01, por debajo del tope de USD 35. No es una factura y Azure puede ajustarlo.
- **A.10.9:** no se encontró evidencia de apertura anticipada, pero los registros no permiten certificar íntegramente el cumplimiento (§2.4).
- **Congelado anulado:** su causa no está documentada (§2.5).

Estas limitaciones no modifican automáticamente los resultados numéricos, pero sí limitan lo que puede afirmarse sobre trazabilidad y cumplimiento.
