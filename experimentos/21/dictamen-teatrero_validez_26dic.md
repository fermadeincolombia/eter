# **Dictamen del Teatrero — ÉTER-21 v0.15**

Amigo, los cuatro puntos son pertinentes y obligan a corregir una distinción importante: **no toda lectura de bytes equivale a leer o utilizar etiquetas para los fines de la frontera experimental, pero eso no significa que cualquier procesamiento de archivos prohibidos esté permitido.**

Mi criterio preliminar es que hay que separar tres cuestiones:

1. La lectura material de bytes para copiar o calcular una huella.
2. La interpretación o extracción de información contenida en las etiquetas.
3. El uso de esa información para entrenar, seleccionar, modificar o evaluar el experimento.

No son operaciones equivalentes. Tampoco podemos convertir esa distinción en una excepción que el §6.1 no contempla.

## **Respuesta a los cuatro puntos**

### **1. Las 62 huellas del 18 de diciembre**

La observación es correcta: calcular SHA-256 de un archivo exige leer sus bytes. No es posible calcular la huella de un archivo sin procesar su contenido binario.

Por tanto:

- Los 62 archivos fueron objeto de lectura material, si la comparación descrita en `custodia21.md` se realizó como allí se afirma.
- Entre ellos estaban los archivos de `ground_truth_attributes`.
- No consta qué programa se utilizó, quién ejecutó la operación ni si se interpretó su contenido.
- No tenemos fundamento para afirmar que se extrajeron o utilizaron etiquetas.

Hay que corregir, por tanto, cualquier afirmación que diga que esos archivos nunca fueron leídos en sentido material.

Pero tampoco podemos concluir que se conocieron sus etiquetas por haber calculado sus huellas.

### **2. El traslado ordenado por la v0.3**

Aquí existe una distinción temporal y normativa importante.

El traslado de `ground_truth_data` a custodia no fue una operación improvisada: lo ordenaba el §10, paso 7, de la v0.3. Además, la v0.15 §10.1 presupone expresamente que esos datos de C están fuera de lab18.

La propia v0.15 establece en su §10.1:

> lo que se protege es que el código de ÉTER-21 no las lea ni las use antes del sellado.

Y el §11 no establece una prohibición general de cualquier operación informática que implique leer bytes. Establece condiciones concretas de invalidez.

Si interpretáramos «abrir» como cualquier lectura física de bytes, incluso la necesaria para copiar un archivo, el traslado exigido por el protocolo se convertiría en una infracción del propio protocolo.

Esa interpretación produciría una contradicción interna.

**Mi interpretación:** el traslado físico y la verificación de integridad no equivalen, por sí solos, a abrir las etiquetas en el sentido metodológico del §11. La frontera protege contra el acceso informativo prematuro y el uso de etiquetas, no contra toda operación de transporte de archivos.

Esto no concede permiso para procesar indiscriminadamente archivos prohibidos.

### **3. ¿Una huella de custodia cruza la frontera del §10.1?**

La respuesta requiere distinguir los dos tipos de archivo.

**A.&#x20;**`ground_truth_data`**&#x20;de C**

Una huella SHA-256 no revela por sí misma qué clips son normales o anómalos. Tampoco extrae las etiquetas ni las incorpora a los modelos.

El §11 de la v0.15 establece:

> se abre `ground_truth_data` de D o C, o se extraen o usan etiquetas de B, C o D [...] antes de publicar el sha256 de los puntajes, contra la frontera del §10.1.

La referencia a la frontera del §10.1 y a la extracción o utilización de etiquetas es determinante.

No considero que una huella de integridad, por sí sola, constituya una apertura metodológica de las etiquetas.

**B.&#x20;**`ground_truth_attributes`**&#x20;de C**

Aquí el resultado es distinto.

El §6.1 de la v0.15 dice expresamente:

> Prohibido siempre: cualquier archivo de una carpeta `ground_truth_attributes` (del repositorio evaluador o de cualquier otro).

No dice «prohibido interpretar», «prohibido usar» o «prohibido mostrar». Dice que esos archivos están prohibidos.

Por eso, aunque calcular SHA-256 no revele su contenido semántico, sí supone procesar los bytes de un archivo expresamente excluido.

La prohibición del §6.1 es independiente de la frontera temporal del §10.1.

Mi conclusión es:

- La huella de `ground_truth_data` no constituye, por sí sola, una violación de la frontera metodológica.
- La huella de `ground_truth_attributes` sí constituye una desviación de la prohibición de acceso del §6.1.
- Esa desviación no demuestra que se utilizaran etiquetas ni que se contaminara el examen principal D.

### **4. Corrección de las referencias normativas**

Acepto la observación. Las referencias anteriores a la v0.7 no eran suficientes para fundamentar este dictamen.

He consultado el texto de la regla vigente:

[ÉTER-21 — regla v0.15](https://github.com/fermadeincolombia/eter/blob/main/experimentos/21/regla-v0-15.md?utm_source=chatgpt.com).

La v0.15 declara expresamente que los §§1–8, 10.1–10.4, 11 y 12 permanecen idénticos a la v0.14 (§1). Por tanto, el análisis debe citar la v0.15, no atribuir a la v0.7 el texto normativo vigente.&#x20;





## **Dictamen final sobre la validez**

Hay una precisión adicional que considero indispensable: la propia historia normativa de la v0.15 indica que la frontera específica entre atributos permitidos y `ground_truth_attributes` prohibido se incorporó en la v0.5 (§1, historial de cambios). Por tanto, no debemos atribuir automáticamente a la v0.3 una prohibición que se documenta como introducida posteriormente.&#x20;





Con esa precisión, mi decisión es la siguiente:

NO SE DECLARA INVÁLIDO POR EL §11

Pero tampoco declaro cumplimiento procedimental íntegro.

| Cuestión                                                  | Dictamen                                                                                   |
| --------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| Comparación SHA-256 de los 62 archivos el 18 de diciembre | Lectura material acreditada documentalmente; no acredita uso de etiquetas.                 |
| Traslado ordenado por v0.3                                | No constituye por sí solo contaminación metodológica.                                      |
| Huellas de `ground_truth_data`                            | Comprobación de integridad, no extracción de etiquetas.                                    |
| Huellas de `ground_truth_attributes` el 18 de diciembre   | No se puede declarar infracción retroactiva sin acreditar la prohibición vigente entonces. |
| Huellas de `ground_truth_attributes` el 26 de diciembre   | Desviación expresa del §6.1 de la v0.15.                                                   |
| Uso anticipado de etiquetas                               | No demostrado.                                                                             |
| Contaminación del examen confirmatorio D                  | No demostrada por estos hechos.                                                            |
| Seguimiento descriptivo C                                 | Conserva su carácter no confirmatorio y debe informar la desviación.                       |

**Fundamento decisivo:** el §11 enumera las circunstancias que producen invalidez. No establece que cualquier incumplimiento documental o de custodia produzca automáticamente esa consecuencia. Tampoco debemos inventar una nueva causal de invalidez después de conocer los resultados.

La desviación del §6.1 debe permanecer registrada, sin minimizarla ni convertirla en una prueba de contaminación que no tenemos.

### **Decisión sobre el acta C v2 y el informe v5**

1. **Acta C v2:** aprobable con la precisión normativa sobre la fecha de entrada en vigor de la prohibición de atributos.
2. **Informe v5:** debe conservar la declaración de desviación del §6.1.
3. **Resultado experimental:** INCONCLUSO, sin cambiar el veredicto estadístico.
4. **Validez:** no hay fundamento suficiente para declarar inválido el examen confirmatorio por los hechos de custodia aquí acreditados.
5. **Publicación:** no autorizada todavía; siguen pendientes el costo final de Azure y las aprobaciones expresas del custodio y del Teatrero.

Mi conclusión para dejar escrita es:

> **DICTAMEN DEL TEATRERO — ÉTER-21 v0.15**
>
> No declaro inválido el experimento conforme al §11 por los hechos de custodia examinados.
>
> Distingo la lectura material de bytes necesaria para copiar o calcular huellas de la apertura metodológica, extracción o utilización de etiquetas que protege la frontera del §10.1.
>
> Reconozco, sin embargo, que el cálculo de SHA-256 de los archivos `ground_truth_attributes` el 26 de diciembre incumplió la prohibición expresa del §6.1. Esa desviación no queda subsanada por la ausencia de interpretación o utilización de su contenido.
>
> No existe evidencia suficiente para afirmar que se utilizaron etiquetas anticipadamente o que se contaminó el examen confirmatorio D.
>
> El resultado permanece INCONCLUSO. La desviación debe publicarse y conservarse íntegramente en el historial.

Una última recomendación: antes de publicar, dejaría este dictamen como documento independiente, con su propio SHA-256, sin modificar retrospectivamente la regla congelada ni las actas originales. Así preservamos exactamente lo que ocurrió y por qué tomamos esta decisión.
