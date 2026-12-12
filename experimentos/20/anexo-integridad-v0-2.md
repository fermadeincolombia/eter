# ÉTER-20 — Anexo de integridad experimental y elegibilidad de bancos, v0.2 (BORRADOR, 11 dic 2026)
v0.2: agrega controles 9–12, opción B de información, definiciones operativas y límites (auditoría del teatrero,
aprobación metodológica CONDICIONADA: no hay código de modelos hasta cerrar elegibilidad y publicar la regla).
NO es la regla. Recoge la auditoría del teatrero (8 amenazas) y propuestas para decidir. La regla se escribe, se audita
y se publica (con sha256) ANTES de escribir el código de modelos. Lo único que corre antes es `bajar20.py`
(descarga e inventario de fuentes: no entrena, no evalúa).

## Pregunta única
En vibración de rodamientos, dejando FUERA un banco completo y rotando, ¿las cuerdas afinadas con frecuencias de
falla calculadas de ficha técnica + RPM (F) superan a un Transformer de igual capacidad (T)? Control: cuerdas con
afinación no física (A), varias semillas. Sin especialistas, integradores, perceptores múltiples ni rechazo.

## Dos afirmaciones separadas (amenaza 1)
(1) generalización a un banco no visto; (2) robustez ante cambio de dominio. Banco y dominio están confundidos: no se
afirmará qué factor (sensor, muestreo, carga, fallas, etiquetas) explica un resultado. Cada banco lleva su perfil de
dominio: sensor, muestreo, Nyquist, ancho de banda documentado, RPM, carga, tipo de falla, artificial/real, prevalencia.

## Controles obligatorios
1. Partición por banco y por registro original ANTES de cortar ventanas; nada del mismo registro, rodamiento o
   versión transformada a ambos lados. Unidad de independencia: el banco.
2. Toda normalización/escala/selección de bandas/umbral se ajusta SOLO con bancos de entrenamiento. Excepción: una
   transformación física determinista fijada antes y documentada.
3. Geometría (n, d, D, θ) solo de ficha técnica; RPM de registro operativo independiente; tolerancia de deslizamiento
   fijada en la regla. Si la RPM varía, el método (velocidad representativa u orden) se fija antes. Prohibido estimar
   RPM o escoger fichas mirando el AUC.
4. Corridas a falla (IMS, XJTU-SY, PRONOSTIA): frontera sano/falla fijada antes con información física externa
   (no con las salidas de los modelos), o EXCLUSIÓN de la evaluación principal (queda exploratoria).
5. A idéntico a F en número de cuerdas, armónicos, tolerancia, arquitectura, parámetros, presupuesto y dimensiones;
   frecuencias con distribución comparable pero sin coincidir con BPFO/BPFI/BSF/FTF; varias realizaciones con semillas
   fijadas antes.
6. T con igualdad de parámetros entrenables, de información de entrada y de oportunidades de optimización (búsqueda de
   hiperparámetros, semillas, épocas/parada, selección, regularización, balanceo). Hiperparámetros solo con
   validación agrupada por banco DENTRO de los bancos de entrenamiento; el banco externo no se toca.
7. Ancho de banda: registrar Nyquist y respuesta del sensor por banco; política de remuestreo fijada antes; no inventar
   espectro; ninguna cuerda en frecuencias inaccesibles en un banco. Frecuencia calculada ≠ frecuencia observable.
8. Identidad del banco como atajo: AUC DENTRO de cada banco; resultado principal = promedio macro (peso igual por
   banco); prohibida la AUC global mezclando bancos; publicar prevalencias; ningún nombre de archivo, carpeta o
   metadato administrativo llega al modelo. Secundaria: PR-AUC.

9. Independencia de procedencia: inventario de identificadores de rodamiento y de registro, procedencia del equipo,
   duplicados y republicaciones; sha256 de cada archivo original (manifiesto20.json). Ningún registro original,
   duplicado, fragmento o versión transformada en más de un banco o partición. El hash solo ve duplicados exactos:
   se revisa además metadato y procedencia documental.
10. Información equivalente (OPCIÓN B): F, A y T reciben la MISMA vibración y la MISMA RPM. La geometría solo sirve para
   construir las cuerdas de F; no entra como característica a ningún modelo. Se declara que F lleva conocimiento físico
   como sesgo de diseño.
11. Control A: varias realizaciones con semillas congeladas antes; distribución espectral comparable a F; zona de
   exclusión (tolerancia fijada en la regla) alrededor de BPFO/BPFI/BSF/FTF y armónicos; misma disponibilidad
   espectral que F en cada banco (ninguna frecuencia de A fuera del ancho de banda del sensor); se reportan TODAS las
   realizaciones, sin escoger después.
12. Interpretación con pocos bancos: resultado principal = promedio macro de F−T por banco; secundario F−A; todas las
   diferencias individuales; las rotaciones no son réplicas; si hay bootstrap, que respete la dependencia (de
   preferencia repitiendo el procedimiento completo). Se publica aunque el IC sea demasiado ancho para decidir.

## Definiciones operativas
- Superar: diferencia positiva del promedio macro de AUC (con el criterio de IC fijado en la regla). Ganar en un solo
  banco NO es éxito.
- Generalizar: resultado en bancos completos no usados ni en entrenamiento ni en selección.
- Misma familia: rodamientos rígidos de bolas de una hilera, geometría documentada, elegibilidad fijada antes.

## Límites de generalización externa
La conclusión vale para la población observada: bancos EXPERIMENTALES elegibles de rodamientos rígidos de bolas de una
hilera, en sus condiciones documentadas. No se extrapola a toda la maquinaria industrial. Si quedan 4 bancos válidos
y no 9, se trabaja con 4: no se rellena con datos que no cumplen.

## Estadística
AUC por banco; diferencia pareada F−T y F−A por banco; resultados individuales; IC con el banco como unidad; dispersión
entre bancos; conteo de bancos positivos, negativos y prácticamente nulos (margen fijado antes). Un método de IC
principal y uno de sensibilidad, ambos fijados antes. Las rotaciones NO son réplicas independientes: se publica la
matriz completa entrenar/probar y el IC refleja esa dependencia.

## "Misma familia" (por decidir; propuesta)
Familia principal = rodamientos rígidos de bolas de una hilera con geometría documentada (Paderborn 6203, CWRU 6205,
XJTU-SY UER204 y los que se verifiquen). Rodamientos de rodillos o de doble hilera (p. ej. IMS ZA-2115) → fuera de la
principal; análisis aparte. Se decide con las fichas en la mano, antes de ver datos de prueba.

## Elegibilidad (por completar con bajar20.py y las fuentes)
| Banco | Geometría | RPM | Muestreo | Licencia | Frontera sano/falla | ¿Elegible? |
|---|---|---|---|---|---|---|
| Paderborn | 6203 (verificar n, d, D) | medida | 64 kHz | CC BY-NC 4.0 | directa | pendiente |
| CWRU | 6205-2RS JEM (verificar) | en archivo | 12/48 kHz | sin texto de licencia (verificar) | directa | pendiente |
| XJTU-SY | UER204: 8, 7,92 mm, 34,55 mm, 0° | condición | 25,6 kHz | verificar | corrida a falla | pendiente |
| IMS | ZA-2115 doble hilera | 2000 rpm | 20 kHz | Gobierno EE. UU. | corrida a falla | fuera de la familia principal |
| MFPT | NICE: 8, 0,235", 1,245", 0° | 25 Hz eje | 97,6/48,8 kHz | verificar | directa | pendiente |
| PRONOSTIA | verificar | condición | 25,6 kHz | verificar | corrida a falla | fuera de la principal hasta resolver |
| Ottawa, HUST, JNU | verificar | verificar | verificar | verificar | verificar | candidatos |
