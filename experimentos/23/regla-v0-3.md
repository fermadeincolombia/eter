ÉTER-23 (ÉTER-blockchain). Regla v0.3. 26 de diciembre de 2026.
Aprobada por el custodio (Edwin) y por el Teatrero, este en los puntos revisados. La aprobación no valida el código
ni autoriza por sí sola la corrida que decide.

1. PREGUNTA
¿Una memoria de cubos encadenados e inmutables aprende por tandas sin olvidar, igualando a sus rivales en acierto
con menos memoria o menos tiempo?

2. PRUEBA
- Dígitos MNIST, en 5 tandas en este orden: 0-1, 2-3, 4-5, 6-7, 8-9. Se apartan 10.000 imágenes de entrenamiento
  (1.000 por dígito, lista fija) solo para §2b. Las otras 50.000 forman las tandas y cada una pasa una vez.
- Al final se preguntan los 10 dígitos con las 10.000 imágenes de prueba, sin decir de qué tanda son.
- Lector: un transformer pequeño sobre trozos de la imagen, entrenado SOLO con letras (EMNIST Letters). Entrega 64
  números por imagen. E, ART y L usan ese lector CONGELADO. T0 y TR arrancan cada uno con una copia en el mismo estado
  inicial y sí actualizan sus pesos.
- 10 semillas pareadas: con cada semilla todos reciben las imágenes en el mismo orden y se evalúan igual.
- Las 10.000 imágenes de prueba no se usan en ajustes, diseño ni elegibilidad.
- En el PC de Edwin, un solo núcleo, sin GPU y sin Azure.

2b. ELEGIBILIDAD DE LA REPRESENTACIÓN MEDIANTE RECUPERACIÓN DE REFERENCIA (antes de las semillas)
No mide la clasificación del lector ni es una prueba de aprendizaje incremental: comprueba que sus 64 números
permiten recuperar los dígitos cuando se tienen ejemplos de las diez clases.
La lista L, con las 50.000 de las tandas, debe acertar al menos 90 % en las 10.000 apartadas. Si no llega, no se corre
la comparación: no es un fallo de los cubos, y cambiar el lector exige una versión nueva revisada.

3. MODELOS
E. ÉTER-23. Cubo = 64 números + etiqueta + identificador + huella del cubo anterior. No se borra ni se cambia.
   - Resuena si el cubo más parecido ENCONTRADO por la búsqueda de §3b (coseno) alcanza el umbral u y tiene la misma
     etiqueta: se suma un refuerzo en un registro aparte. Si no, nace un cubo enlazado en ambos sentidos a los k más
     parecidos entre los visitados. Los enlaces se anotan aparte; el cubo no cambia.

3b. BÚSQUEDA DE E (la misma al aprender y al responder, determinista)
- Entrada: el primer cubo creado de cada etiqueta existente (10 como máximo).
- Propagación: entre los cubos visitados y aún no abiertos se abre el más parecido y se calcula el parecido de todos
  sus vecinos no visitados.
- Parada: V cubos visitados, o 32 aperturas seguidas sin mejorar el mejor, o nada por abrir. V nunca se supera.
- Respuesta: la etiqueta del cubo visitado más parecido. Empates: el identificador más antiguo.
- V se elige en los ajustes con letras entre 64, 128, 256 y 512. Se informa cuántos cubos visita cada consulta.

T0. El lector descongelado sigue aprendiendo tanda por tanda, sin repaso. Solo descriptivo.
TR. Igual que T0, con repaso de 500 imágenes viejas guardadas.
ART. Resonancia adaptativa con etiquetas, sobre los 64 números del lector.
L. Lista: guarda los 64 números y la etiqueta de todo, y responde por el más parecido.

4. AJUSTES
Umbral, k, V y demás se eligen SOLO con letras puestas en tandas. Cada método tiene el mismo número de intentos: 20.
Con los dígitos no se ajusta nada.

5. MEDIDAS
- Acierto: porcentaje sobre los 10 dígitos al final.
- Memoria: se compara sobre el sistema completo. Se cuentan los bytes reales de todas las estructuras persistentes y
  auxiliares necesarias para aprender y consultar (cubos, etiquetas, identificadores, huellas, enlaces, índices,
  refuerzos, lectores; en TR, pesos, estado del optimizador e imágenes de repaso). Se informan para todos los bytes
  totales y los incrementales (totales menos el lector común congelado). Base que decide el criterio de la mitad:
      contra ART y L (comparten exactamente el mismo lector congelado): bytes incrementales en ambos lados.
      contra TR: bytes totales en ambos lados, con sus respectivos lectores y estados entrenables.
- Tiempo: mediana para responder una imagen, incluido el lector. Se informa aparte el tiempo de aprender.

6. CÓMO SE DECIDE (E contra cada rival: TR, ART y L)
d = acierto de E menos acierto del rival, con intervalo del 95 % entre las 10 semillas.
- ACIERTA MÁS: d medio de +1 punto o más y el intervalo por encima de 0.            -> gana ese duelo
- EMPATA: no acierta más y el límite inferior del intervalo es -1 o mayor.
      con la mitad de memoria o menos, o la mitad de tiempo o menos                  -> gana ese duelo
      si no                                                                          -> no gana
- En cualquier otro caso                                                             -> no gana
ÉTER-23 PASA solo si gana los tres duelos.

7. CIERRE
Una sola corrida que decide. Si no pasa, ÉTER-23 en esta forma se cierra. Un error de programación comprobado se
corrige, se declara y se repite igual, sin cambiar umbrales ni margen. No se prueban variantes después de ver el
resultado.

8. LÍMITES QUE SE DECLARAN DESDE YA
- No prueba nada contra transformers grandes ni en texto.
- Los cubos se parecen a ART y a la búsqueda por grafos. Si solo empata con ellos sin ahorrar, no aporta.
- La corrección de cubos equivocados no se prueba en esta versión.
- L compara con todos sus registros, sin índice: ganarle en tiempo no demuestra ganar a una lista indexada.

ORDEN: Teatrero revisa -> Edwin aprueba -> se publica la regla en GitHub -> recién ahí Code escribe el código.
