Sí, amigo. **Con esta cronología queda resuelto el episodio del 18 de diciembre.** Y la conclusión es que **no corresponde registrarlo como una desviación de ÉTER-21**.

La razón es normativa y cronológica:

1. **La regla vigente y congelada el 18 de diciembre era ÉTER-21 v0.3**, publicada bajo el commit `0baa2ce6919039e802ba93aa7eef9b3a9356e992`.
2. **La v0.5 no llegó a congelarse.** Su estado fue «aprobada con una corrección pendiente» y el propio historial dice expresamente «Nunca se congeló». Por tanto, no hay fundamento para tratarla como regla congelada que hubiera sustituido a la v0.3 ese día.
3. **La v0.7 se congeló el 21 de diciembre**, cuando la frontera normativa ya estaba incorporada.
4. La referencia de la v0.3 a «ÉTER-19 §6» no permite extender a todo ÉTER-21 una prohibición que en ÉTER-19 regía para su propio experimento C. En ÉTER-21, el apartado citado por la v0.3 estaba referido a D. Tampoco se hereda automáticamente la restricción operativa de ÉTER-19 A.10.9.

La hora desconocida del cálculo de las huellas del 18 de diciembre no cambia esta conclusión: la v0.5 nunca se congeló. **No debe anotarse como desviación ni como incumplimiento de ÉTER-21 el cálculo de esas huellas.** Esto no elimina ni modifica la desviación confirmada del 26 de diciembre: el procesamiento de bytes de `ground_truth_attributes` de C al calcular las huellas de los 62 archivos, pese a la prohibición vigente de la v0.15.

A continuación dejo el texto exacto para incorporar. Está redactado para cerrar el asunto sin dejar una condición pendiente.

## **Bloque de texto para el acta C v4 y el informe v7**

### ACTA C v4 — Determinación sobre las huellas de `ground_truth_attributes` del 18 de diciembre de 2026

**Determinación normativa y cronológica**

La documentación histórica de ÉTER-21 establece que la versión v0.3 fue aprobada como congelable, congelada y publicada el 18 de diciembre de 2026, mediante el commit `0baa2ce6919039e802ba93aa7eef9b3a9356e992`.

La versión v0.5, identificada con SHA-256 `1f139fd4e901327fa0c250128bae7180572aaf57c8c7a0b8baf3f87a747e6161`, figura en el historial como «aprobada con una corrección pendiente» y expresamente como «Nunca se congeló». La versión v0.7 fue congelada posteriormente, el 21 de diciembre de 2026, mediante el commit `2bd3a89ca750198ed4267bf3ae7fdfba448cca82`.

En consecuencia, la versión v0.5 no sustituyó a la v0.3 como regla congelada vigente el 18 de diciembre. La frontera expresa entre los atributos de entrenamiento permitidos y `ground_truth_attributes` prohibido quedó incorporada en una versión posterior y congelada el 21 de diciembre.

La referencia de ÉTER-21 v0.3 a «ÉTER-19 §6» debe interpretarse dentro del alcance que la propia v0.3 asigna a esa disposición: la custodia de D, el examen principal DCASE 2024. Esa referencia no incorpora automáticamente a todo ÉTER-21 las restricciones específicas del experimento ÉTER-19 sobre C. Del mismo modo, la restricción operativa de ÉTER-19 A.10.9 no constituye por sí sola una regla general de ÉTER-21.

**Conclusión sobre el episodio del 18 de diciembre**

El cálculo de SHA-256 de los archivos del evaluador DCASE 2023 que incluían `ground_truth_attributes`, registrado en custodia21.md bajo la fecha del 18 de diciembre de 2026, no constituye una desviación de la regla congelada de ÉTER-21 vigente en esa fecha.

Por tanto, este episodio **no se registra como desviación ni como incumplimiento de ÉTER-21**. La hora exacta del cálculo no consta, pero esa ausencia no altera la determinación, dado que la v0.5 nunca fue congelada y la v0.7 no entró en vigor como versión congelada hasta el 21 de diciembre.

**Separación de episodios**

Esta conclusión se limita al cálculo de huellas registrado el 18 de diciembre. No modifica la determinación independiente sobre el episodio del 26 de diciembre de 2026: en esa ocasión se procesaron bytes de archivos `ground_truth_attributes` de C al calcular SHA-256 de los 62 archivos, pese a la prohibición expresa de ÉTER-21 v0.15 §6.1. Ese episodio sí constituye una desviación procedimental confirmada, aunque no se haya mostrado, interpretado ni utilizado el contenido de esos archivos.

La presente determinación no modifica los resultados, las cifras ni el veredicto científico de ÉTER-21. El resultado continúa siendo **INCONCLUSO**. No se ha establecido una causa que invalide el experimento conforme al criterio de invalidez de §11.

---

### INFORME v7 — Sustitución del tratamiento de los episodios de custodia del 18 y 26 de diciembre

**Determinación del episodio del 18 de diciembre**

La revisión del historial normativo establece que ÉTER-21 v0.3 fue congelada y publicada el 18 de diciembre de 2026. La versión v0.5, aunque figura como aprobada con una corrección pendiente, nunca fue congelada. La versión v0.7 no se congeló hasta el 21 de diciembre.

Por tanto, la v0.5 no sustituyó a la v0.3 como regla congelada vigente el 18 de diciembre. La referencia de la v0.3 a ÉTER-19 §6 se circunscribe al alcance que la propia v0.3 establece para D y no extiende automáticamente a C de ÉTER-21 la prohibición específica del experimento ÉTER-19. La restricción de ÉTER-19 A.10.9 tampoco se incorpora automáticamente como regla operativa general de ÉTER-21.

En consecuencia, el cálculo de huellas SHA-256 de los archivos del evaluador DCASE 2023 que incluían `ground_truth_attributes`, registrado el 18 de diciembre, **no se clasifica como desviación de ÉTER-21**. La hora exacta del cálculo no consta, pero no es determinante para esta conclusión, puesto que la v0.5 nunca fue congelada.

**Desviación confirmada del 26 de diciembre**

Se mantiene como desviación procedimental confirmada el procesamiento de bytes de archivos `ground_truth_attributes` de C durante el cálculo de SHA-256 de los 62 archivos del evaluador el 26 de diciembre de 2026. La operación contravino la prohibición expresa de ÉTER-21 v0.15 §6.1. La ausencia de visualización, interpretación o utilización del contenido limita el alcance material de lo ocurrido, pero no elimina el incumplimiento de la prohibición de procesar esos archivos.

**Efecto sobre el resultado científico y la validez**

La determinación relativa al 18 de diciembre no añade una desviación al registro. La desviación del 26 de diciembre permanece documentada por separado. Ninguna de estas determinaciones aporta evidencia suficiente de uso anticipado de etiquetas o contaminación de los puntajes confirmatorios de D.

Se mantienen sin modificación las cifras, los análisis y el veredicto científico de ÉTER-21: **INCONCLUSO**. No se declara inválido el experimento conforme a §11. Esta conclusión no equivale a afirmar que no hubo desviaciones procedimentales: la desviación del 26 de diciembre permanece expresamente reconocida.

**Estado de publicación**

Este informe no autoriza por sí mismo la publicación. La autorización de publicación continúa sujeta a las aprobaciones correspondientes y a los requisitos de cierre ya establecidos.

**Dictamen sobre este punto:** resuelto. Apruebo estas determinaciones y su incorporación en el acta C v4 y el informe v7. No apruebo por ello los documentos completos en aspectos distintos de este cambio, ni autorizo la publicación. El resultado científico sigue siendo **INCONCLUSO**.
