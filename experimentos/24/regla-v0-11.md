ÉTER-24. Regla v0.11. 29 de diciembre de 2026.
Aprobada para congelar por el Teatrero y por el custodio (Edwin). Congelar autoriza programar y hacer las comprobaciones
técnicas previstas. No autoriza la corrida experimental, que requiere un permiso aparte.
Nota: después del dictamen se corrigió un solo dato descriptivo de §3-bis (Mamba se instaló con paquetes ya compilados, no
se compiló en la máquina). No cambia nada del protocolo.

ÉTER-24: RECORDAR DATOS EN SECUENCIAS LARGAS

1. PREGUNTA
¿Un transformer de ventana 64 con un banco de osciladores puede recuperar datos que la ventana no ve, qué cuesta y
aporta algo frente a un transformer completo y a un modelo de estados bien definido?

2. GENERADOR
- Alfabetos separados: 64 símbolos de relleno, 32 claves, 16 valores y 1 marca de pregunta (113 en total).
- Cada secuencia de largo L: relleno uniforme independiente; 8 pares contiguos (clave, valor); al final la marca y una
  de las 8 claves. L cuenta todos los símbolos.
- 8 claves distintas; 8 valores uniformes e independientes (pueden repetirse). Cada clave aparece una vez antes de la
  pregunta.
- Posiciones: los 8 pares se ubican sin solaparse, uniformes entre todas las colocaciones posibles; los pares se
  asignan a las posiciones en orden aleatorio. La clave preguntada se elige uniforme entre las 8, sin mirar posiciones.
- Respuesta: clasificación de 16 clases en la última posición. Azar 6,25 %.
- Entrenamiento: L = 128 y 512, mitad y mitad. Examen decisivo: 2.048. Secundario: 8.192. Misma distribución, solo
  cambia L.
- Flujos de semillas independientes: entrenamiento 10000 + s, examen 50000 + s, validación 900. Las secuencias de
  examen de cada semilla son las mismas para los cuatro modelos y no se usan para entrenar ni ajustar.

3. MODELOS (d = 64; presupuesto 75.000 parámetros ±10 %; el programa imprime el conteo y se detiene si no cumple)
Comunes: embedding de 113 x 64 compartido; norma final; salida lineal 64 -> 16.
T : 2 capas causales, 4 cabezas, red interna 128, posición rotatoria (RoPE), atención a todo lo anterior.
M : 2 bloques Mamba de la librería oficial mamba-ssm, versión fijada (d_model 64, d_state 16, d_conv 4, expand 2). Si
    no se puede instalar, se detiene y se declara; no se sustituye en silencio.
R : como T pero la atención solo ve las últimas 64 posiciones y red interna 96, más el banco (4). La ficha es
    h1[t] + g ⊙ LayerNorm(proy(s[t])), que entra a la segunda capa; h1 es la salida de la primera capa y g son 64
    valores que arrancan en 0.
R0: como R (misma ventana y red interna 96), pero el banco se reemplaza por una rama local sin estado (3-bis).
Se declara: con dos capas de ventana 64, R0 puede recibir información de hasta unas 126 posiciones atrás; que R lo
supere lejos de ahí solo prueba que el banco transporta información, no que sea mejor que otros.

3-bis. FICHA ARQUITECTÓNICA
T, R y R0:
- Bloque pre-norm: x = x + Atención(LN(x)); x = x + FF(LN(x)). Norma final LN.
- LN = LayerNorm de PyTorch, con escala y sesgo, eps 1e-5.
- Atención: 4 cabezas de 16; Q, K, V y salida lineales con sesgo. FF: lineal, GELU exacta, lineal, con sesgo.
- RoPE base 10.000, sobre pares consecutivos de las 16 dimensiones de Q y K, con la posición absoluta desde 0.
- Ventana 64 (R y R0): la posición t atiende de t-63 a t.
- Dropout 0.
- Inicio: pesos lineales y embeddings normal(0; 0,02); sesgos 0; LN con escala 1 y sesgo 0. En el banco, E y proy
  normal(0; 0,02), sesgo de proy 0; E sin sesgo, proy con sesgo.
Rama local de R0:
- s[t] = w ⊙ (E h1[t]) + b, con w y b de 64 valores (inicio w = 1, b = 0); luego h1[t] + g ⊙ LN(proy(s[t])), igual que R.
- E, proy, LN y g tienen la misma forma e inicio que en R. Los 128 parámetros θ y φ del banco se cambian por w y b.
- Comprobación, ya programado y antes de la prueba de rendimiento y del ajuste: al alterar h1 en cualquier otra
  posición, la salida de la rama en t no cambia (diferencia exactamente 0). Si no cumple, se detiene.
M:
- mamba-ssm 2.3.2.post1. Cada bloque: x = x + Mamba(LN(x)). Norma final LN. Mismo embedding y salida.
- d_model 64, d_state 16, d_conv 4, expand 2, dt_rank "auto", dt_min 0,001, dt_max 0,1, dt_init "random",
  dt_scale 1,0, dt_init_floor 1e-4, conv_bias True, bias False, use_fast_path True. Inicialización de la librería
  dentro del bloque; fuera, la misma de T.
Ejecución:
- Entrenamiento: float32, sin precisión mixta.
- Inferencia símbolo por símbolo: float32. T, R y R0 con operaciones de PyTorch y cachés; M con su step() oficial.
  Se registra si M usa los kernels causal_conv1d_update y selective_state_update o la ruta en PyTorch. El tiempo
  compara estas implementaciones y así se declara.
- Parámetros esperados: T 75.344; R 75.664; R0 75.664; M 73.936. El programa los comprueba.
- Versiones, antes de programar, en este orden:
  1) Prueba de instalación en la máquina elegida, sin código de los modelos ni datos del experimento.
  2) Se anotan Python, PyTorch, CUDA, mamba-ssm, causal-conv1d, GPU y controlador.
  3) Se comprueba que la ruta step() de Mamba está disponible.
  4) Se documentan los kernels usados o la ruta alternativa.
  5) Se completa esta ficha.
  6) Solo entonces se congela la regla y se autoriza programar. Una vez programados los modelos, y antes de la prueba
     de rendimiento y de cualquier ajuste, se ejecutan las tres comprobaciones técnicas definidas en esta regla:
     independencia temporal de la rama R0 (§3-bis), equivalencia del banco calculado por FFT y paso a paso (§4), y
     equivalencia entre evaluación por lotes y símbolo por símbolo (§5). Se realizan con datos ajenos al examen. Si
     cualquiera no cumple su condición, se detiene el procedimiento; no se inicia la prueba de rendimiento ni el
     ajuste.
  Si mamba-ssm no se instala, se detiene la prueba; no se cambia por una implementación propia.
- Resultado de la prueba de instalación (29 dic 2026, sin código de los modelos ni datos del experimento):
  Máquina: AWS g4dn.xlarge, us-east-1, imagen ami-0d77033af734e2eac, Amazon Linux 2023.
  GPU Tesla T4, 15.360 MiB; controlador 595.112.13. Python 3.13.18; PyTorch 2.10.0+cu130; CUDA 13.0; cuDNN 91501.
  mamba-ssm 2.3.2.post1 y causal-conv1d 1.7.0, instalados sin errores con los paquetes ya compilados que publican sus
  autores (cu12, torch 2.10, cp313), que funcionaron con PyTorch cu130; triton 3.6.0; einops 0.8.2; transformers 5.27.1.
  Ruta paso a paso de Mamba: disponible. Usó los kernels causal_conv1d_update y selective_state_update, no la ruta en
  PyTorch, sin valores no finitos en float32. Se probó un bloque suelto con d_model 256 y entradas al azar; con el
  d_model 64 de esta regla se vuelve a comprobar al programar.
  La corrida usa esta misma imagen y estas mismas versiones. Si alguna cambia, se detiene y se declara.

4. EL BANCO (64 osciladores independientes)
s_j[t] = a_j s_j[t-1] + b_j s_j[t-2] + u_j[t];  a_j = 2 q_j cos f_j;  b_j = -q_j^2;  u[t] = raiz(1 - q) ⊙ (E h1[t])
E: matriz 64 x 64 aprendida.
q_j = 0,9999 · sigmoide(θ_j), aprendido, uno por oscilador; 0,9999 es el techo.
f_j = 0,05 + (π - 0,10) · sigmoide(φ_j), aprendido.
Inicio, por oscilador: H_j log-uniforme entre 10 y 5.000; q_j = 1 - 1/H_j; θ_j = logit(q_j / 0,9999). Aparte e
independiente: f_j uniforme en [0,05; π - 0,05]; φ_j = logit((f_j - 0,05) / (π - 0,10)). La semilla de inicio es la del
modelo (s). Se guardan H_j, q_j y f_j iniciales y sus semillas.
Estabilidad: q < 1 siempre; en el rango de f, 1/sen f no pasa de 21. El banco va entre las dos capas para recibir clave y valor ya unidos por la primera. Si aparece un valor no finito, es falla técnica.
En entrenamiento se calcula por convolución (FFT); en examen, paso a paso. Ya programado y antes de la prueba de rendimiento y del ajuste, se comprueba que ambos
coinciden en L = 8.192 con 100 secuencias fijas (semilla 901): diferencia máxima relativa
máx |a - b| / máx(1, máx |b|) <= 0,0001 en float64 y <= 0,001 en float32, que es la precisión usada de verdad. Se
registran ambas diferencias y se comprueba que no hay valores no finitos. Si no cumple, se detiene.
Cambios frente a ÉTER-18, declarados: techo de q (antes 0,98), 64 osciladores (antes 32) y entrada escalada por
raiz(1 - q). Además, el banco recibe h1 y no el símbolo suelto.

5. MEDIDAS
- El acierto se mide por lotes. Ya programado y antes de la prueba de rendimiento y del ajuste, se
  comprueba, con secuencias ajenas al examen, que por lotes y símbolo por símbolo dan las mismas respuestas. Si no
  cumple, se detiene.
- Memoria de inferencia: se informan dos medidas durante una respuesta.
  a) Máximo asignado por PyTorch (torch.cuda.max_memory_allocated): tensores del asignador; no es la memoria total.
  b) Máximo de memoria del proceso según el monitor de GPU, incluyendo asignaciones externas y de kernels que el
  instrumento pueda atribuir al proceso. Esta medida solo decide si el monitor permite aislar el proceso, tiene
  resolución de 16 KiB o mejor y produce resultados reproducibles al repetir la medición en las mismas condiciones. Si no
  se cumplen las tres condiciones, se declara la limitación y decide a), denominada exclusivamente «memoria de tensores
  de PyTorch». Esta cifra no se presenta como memoria total del proceso ni como memoria total del modelo. Se informa
  también la medida b) cuando esté disponible, aunque no tenga resolución suficiente para decidir. Que b) marque cero o
  lo mismo para todos por resolución gruesa no significa que consuman igual.
  Resultado de la prueba (29 dic 2026): el monitor (nvidia-smi) sí separa la memoria por proceso, pero informa en MiB
  enteros y mostró saltos de 2 a 20 MiB. No cumple la resolución de 16 KiB, y con una condición incumplida basta. Por
  tanto decide a), «memoria de tensores de PyTorch». La reproducibilidad de b) no se probó. b) se informa sin decidir.
  Cada modelo se mide en un proceso nuevo, para que el anterior esté liberado de verdad. Cachés de R limitadas a 64.
- Tiempo (decide): desde el primer símbolo hasta la respuesta, símbolo por símbolo, lote 1, mismo equipo, en 100
  secuencias fijas por largo (semilla 901), después de calentamiento, sincronizando la GPU antes y después de cada
  medición, con la misma precisión y entradas. Se publican los tiempos individuales y la mediana.
- Memoria de entrenamiento y tiempo de entrenamiento: se publican aparte.
- Se informan (no deciden): acierto por largo, por distancia y por posición del par.
- Distancia de recuperación: posición de la clave de consulta final menos posición del valor del par consultado.
  Intervalos [1, 65), [65, 127), [127, 257), [257, 1.025) y [1.025, en adelante). Cada secuencia va al intervalo de su
  único par consultado.

6. AJUSTE Y ENTRENAMIENTO (igual para los cuatro)
10 intentos: tasa {0,0003; 0,0006; 0,001; 0,002; 0,003} x decaimiento de pesos {0; 0,1}. AdamW, lote 64, 20.000 pasos,
calentamiento 500 y descenso coseno. Semilla de ajuste 1. Validación: 4.000 secuencias de L = 512, semilla 900.
Gana el mayor acierto; si quedan a 0,5 puntos o menos, la tasa menor y luego el decaimiento menor. No se usa 2.048
para ajustar. Se publican los 40 intentos.

7. DECISIÓN
Semillas 2401-2410; cada una entrena un modelo nuevo de cada tipo (40 entrenamientos, más los 40 de ajuste). 4.000 secuencias por largo y por semilla, las mismas para los cuatro. Se decide en L = 2.048.
Estadística: por cada semilla, una diferencia pareada de acierto entre dos modelos con exactamente las mismas
secuencias. La unidad es la semilla, no la secuencia. IC 95 % sobre las diez diferencias con t de Student, 9 grados de
libertad. Las razones de memoria y tiempo se calculan sobre los promedios de las diez semillas, con la misma definición
para ambos modelos (tiempo de una semilla = la mediana de sus 100 secuencias).
Elegibilidad previa: T y M deben pasar 90 % en L = 128 y en L = 512; si no, no se decide nada. Una caída de T o M en
2.048 puede venir del cambio de largo y no de la memoria; se declara.
Contra T y contra M, R gana si:
  a) acierta al menos 1 punto más y el IC 95 % pareado queda sobre 0; o
  b) el límite inferior del IC es >= -1 y usa la mitad o menos de memoria o de tiempo.
Contra R0: diferencia media de al menos 1 punto e IC 95 % sobre 0. No se sustituye por memoria ni tiempo.
ÉTER-24 PASA solo si gana a T, a M y a R0. Una sola corrida. Sin variantes después.
Se declara: ganarle a T en memoria es esperable por construcción; el banco es un modelo de estados lineal diagonal,
pariente de S4D y Mamba; frente a M casi no habrá ventaja de memoria (R puede usar incluso más), así que contra M
se espera decidir por acierto o tiempo, y si M pasa de 99 % ya no se le puede ganar por acierto; es una tarea sintética y no dice nada sobre texto real.

8. TOPES (los confirma Edwin)
2 días de trabajo. Nube: una máquina g4dn.xlarge de AWS en us-east-1 (la de la prueba). Si por necesidad operativa se
utilizan varias instancias, todas deberán ser g4dn.xlarge en us-east-1 y se aplicarán conjuntamente los límites de
tiempo y costo, sumando las horas y los costos de todas. Tope total USD 25, con terminación automática y verificada.
La corrida no tiene límite de 8 horas.
El presupuesto de USD 25 comprende el costo total atribuible a la ejecución en AWS: instancia, almacenamiento, dirección
IP pública y cualquier otro recurso necesario para ejecutar y conservar los resultados. Antes de congelar se documentan el
tamaño y tipo del volumen, la tarifa aplicable y el costo máximo estimado de todos esos recursos. El límite de 44 horas no
sustituye el límite económico.
Costo máximo estimado a 44 horas (tarifas de us-east-1, que se vuelven a leer en AWS antes de congelar):
- Instancia g4dn.xlarge, USD 0,526 por hora: 23,14.
- Dirección IP pública, USD 0,005 por hora: 0,22.
- Volumen gp3 de 40 GB, USD 0,08 por GB al mes: 0,19.
- Almacenamiento externo S3 para resultados, hasta 5 GB durante un mes, USD 0,023 por GB: 0,12.
- Copias de la máquina a S3 en la misma región: sin cargo de transferencia.
- Total: unos USD 23,70.
Forma de pago: créditos de AWS Activate de la cuenta de Edwin. Leídos en la consola el 29 dic 2026: USD 9.920,23
disponibles, vigentes hasta 2028; ya cubren EC2, disco y red en esa cuenta. Justo antes de correr se vuelve a leer el
saldo. Si los créditos no cubren el costo completo, no se corre. No se usa la tarjeta.
La alerta de presupuesto de USD 25 ya existe, pero solo avisa; no detiene el gasto.
Tiempo ESTIMADO, no medido:
- 80 entrenamientos de 20.000 pasos, suponiendo 10 a 20 milésimas de segundo por paso: 4 a 9 horas.
- Tiempo símbolo por símbolo: 100 secuencias en los cuatro largos (128, 512, 2.048 y 8.192) son 1.088.000 símbolos por
  modelo; por 40 modelos y suponiendo 1 a 2,5 milésimas por símbolo: 12 a 30 horas. El 8.192 pesa las tres cuartas
  partes.
- Acierto por lotes, comprobaciones y arranque: 2 a 4 horas.
- Total: 18 a 43 horas.
Al cumplirse el límite de 44 horas, la instancia debe terminarse, no limitarse a detenerse, y el volumen asociado debe
eliminarse mediante una configuración verificada. Los resultados se copiarán a almacenamiento persistente externo antes de
la terminación. El costo de ese almacenamiento y de las transferencias necesarias se incluye en el presupuesto.
Cada entrenamiento y cada medición se copia apenas termina. La terminación y la eliminación del volumen se comprueban
después en AWS y se guarda la evidencia, como en la prueba de instalación. Si la instancia termina antes de completar el
protocolo, la corrida queda incompleta y no se decide nada.
Antes de congelar se identifican la máquina GPU, su configuración, el crédito disponible y el costo y tiempo
ESTIMADOS. La prueba de rendimiento previa al ajuste debe medir por separado los cuatro modelos, el tiempo de
entrenamiento por paso y la inferencia símbolo por símbolo en los cuatro largos previstos. Se utilizarán datos ajenos al
examen y se documentarán calentamiento, compilación, sincronización y reinicios de proceso. A partir de esas mediciones se
calculará una estimación conservadora del tiempo total del protocolo completo, incluidos los 40 intentos de ajuste, los 40
entrenamientos decisorios, las evaluaciones, las comprobaciones y las copias externas. El tiempo y el costo de esta prueba
también cuentan dentro de las 44 horas y de los USD 25.
La ejecución solo se autoriza si la estimación conservadora del protocolo completo, incluidos los trabajos auxiliares y las
copias de resultados, deja una reserva mínima de cuatro horas respecto del límite de terminación de 44 horas. Si no se
cumple, se suspende el procedimiento y se presenta una nueva versión de la regla para revisión. No se reducen semillas,
pasos, largos ni comparadores para hacer caber la ejecución.
Si el presupuesto no permite el protocolo completo, en cualquiera de los dos momentos, se suspende y se presenta
una versión nueva a revisión. Se podrá retirar el examen secundario de 8.192 si se justifica antes. Cualquier reducción de
semillas o cambio del largo principal de 2.048 exige un dictamen nuevo y nunca es automático. Nada se cambia después
de ver resultados. Si no gana, se cierra esta línea.
El límite de 44 horas se cuenta desde el primer arranque de la instancia hasta su terminación efectiva. La prueba de
rendimiento previa, la preparación, los trabajos auxiliares, las copias y la terminación se incluyen en ese periodo. La
estimación conservadora utilizada para autorizar la ejecución debe incluirlos expresamente y no podrá superar 40 horas.
Si se usa más de una instancia, se suman las horas y el costo de todas; ninguna queda encendida mientras se espera una
revisión. La prueba de instalación del 29 dic 2026, ya terminada, no entra en esta cuenta.
