# El problema de los representantes para 70, 71, 72 y 73 personas

Imagina una reunión donde queremos escoger representantes. Cuenta como grupo cada conjunto de dos o más personas que se conocen todas entre sí y al que nadie más puede incorporarse conociendo a todas. Una persona puede pertenecer a varios grupos. Cada grupo necesita al menos un representante.

[La pregunta de Erdős](https://erdosproblemaday.com/problem/151) es si, para cada tamaño de reunión, entre los casos que más representantes exigen siempre hay alguno donde no se conocen tres personas entre sí.

## Qué hemos conseguido

La [nueva demostración](SEVENTY.md) da una respuesta afirmativa para **70 personas**, incluso cuando hay grupos de cuatro o más que se conocen todos. Junto con las pruebas anteriores cubre 70, 71, 72 y 73. El otro resultado del proyecto llega [hasta 66](../threshold/RESUMEN.md). Con estos argumentos quedan pendientes los casos de 67, 68 y 69, y la pregunta general sigue abierta.

El reto era encontrar catorce personas a las que dejar fuera de una selección de representantes, o demostrar que se puede simplificar la red sin perder ningún grupo. En la nueva prueba podemos dejar fuera a dos personas que se conocen. Eso exige controlar a sus conocidos comunes. La clave es que, al elegir por separado a los vecinos que queremos conservar, a veces ya hemos descartado parte de esos conocidos comunes. Contarlo con cuidado nos permite reservar suficientes personas para el paso final.

Una vez aplicadas las reglas quedan diez configuraciones locales. El programa comprueba si lo que tendría que ocurrir en un extremo de cada relación es compatible con lo que ocurre en el otro. Las diez fallan. El [primer dictamen de Erdős Problem a Day](https://erdosproblemaday.com/submission/94iu2c) es **PARTIAL**. El revisor de IA completó cinco de las seis etapas sin encontrar errores. Quedaron pendientes el cálculo principal de caminos y parte de la demostración escrita. Hemos publicado [los registros completos y una manera de repetir el cálculo por partes](paths/REPLAY.md).

[Cómo se eligen los vecinos](paths/RESERVES.md) · [Programa final](paths/dense70.py) · [Instrucciones](SEVENTY.md#5-reproduction-and-scope)

## Una prueba más corta cuando no hay grupos de cuatro

La primera prueba para 70 personas trataba el caso en que ningún grupo de cuatro se conoce por completo. Por ejemplo, puede haber grupos de tres que compartan personas. La prueba consiste en buscar cuatro vecinos que permitan ampliar una selección sin dejar ningún grupo sin representante.

El paso decisivo fue comparar varias elecciones a la vez. Cuando una de ellas parece fallar, obliga a que ciertos grupos de cuatro vecinos compartan exactamente dos miembros. Al exigir lo mismo a las otras elecciones, dos de esos grupos tendrían que coincidir por completo. Esa contradicción permite descartar los casos más difíciles. Quedan cinco configuraciones locales al exigir la igualdad en todos los puntos de la red. El segundo cálculo descarta las cinco.

[Demostración y programas](SEVENTY_TF.md) · [Comprobación de las intersecciones](audit/venn70.py) · [Verificación alternativa de los cinco casos](audit/links70.py)

Esta variante se puede comprobar solo con Python y su biblioteca estándar.

## Qué añade el trabajo para 71, 72 y 73

La prueba propuesta da una respuesta afirmativa para **71, 72 y 73 personas**. El resultado previo de [Carlos Ibáñez Sánchez](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md) ya trataba esos tamaños bajo la condición de que nunca se conocieran cuatro personas entre sí. Aquí admitimos cualquier red de conocidos.

La idea es conservar algunas relaciones de la red. Queremos que cada grupo original conserve al menos una relación entre dos de sus miembros y que no sobreviva ningún triángulo. Ahora basta elegir representantes que cubran las relaciones conservadas. Al hacerlo queda cubierto cada grupo original.

Demostramos que esa selección de relaciones es posible a partir de 71 personas siempre que, para cubrir los grupos, podamos dejar fuera como máximo a trece personas. Si ya podemos dejar fuera a catorce, en los tres tamaños indicados basta comparar con [un ejemplo conocido](../level14/README.md).

## Por qué importa una sola plaza

Para 72, el argumento consigue reservar 41 plazas para una elección final de diez personas. Al pasar a 71 corríamos el riesgo de quedarnos con 40. Para recuperar esa plaza usamos dos candidatos alternativos. Si las dos elecciones crean a la vez el mismo obstáculo, una conexión con la persona descartada demuestra que el grupo que parecía bloquear la elección todavía puede ampliarse. Entonces ya no cuenta como grupo que haya que cubrir por separado y desaparece el obstáculo.

La [demostración](SEVENTY_ONE.md) incluye los programas y sus recuentos. La última comprobación descarta los 39 tipos de configuración local que quedaban. El dictamen anterior corresponde a la vía conjunta para 70 a 73. Esta vía separada para 71 se revisó internamente. El problema general sigue abierto.
