# Tres tamaños más para el problema de los representantes

Imagina una reunión donde queremos escoger representantes. Cuenta como grupo cada conjunto de dos o más personas que se conocen todas entre sí y al que nadie más puede incorporarse conociendo a todas. Una persona puede pertenecer a varios grupos. Cada grupo necesita al menos un representante.

[La pregunta de Erdős](https://erdosproblemaday.com/problem/151) es si, para cada tamaño de reunión, entre los casos que más representantes exigen siempre hay alguno donde no se conocen tres personas entre sí.

## Qué añade este trabajo

La prueba propuesta da una respuesta afirmativa para **71, 72 y 73 personas**. El resultado previo de [Carlos Ibáñez Sánchez](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md) ya trataba esos tamaños bajo la condición de que nunca se conocieran cuatro personas entre sí. Aquí admitimos cualquier red de conocidos.

La idea es conservar algunas relaciones de la red. Queremos que cada grupo original conserve al menos una relación entre dos de sus miembros y que no sobreviva ningún triángulo. Ahora basta elegir representantes que cubran las relaciones conservadas. Al hacerlo queda cubierto cada grupo original.

Demostramos que esa selección de relaciones es posible a partir de 71 personas siempre que, para cubrir los grupos, podamos dejar fuera como máximo a trece personas. Si ya podemos dejar fuera a catorce, en los tres tamaños indicados basta comparar con [un ejemplo conocido](../level14/README.md).

## Por qué importa una sola plaza

Para 72, el argumento consigue reservar 41 plazas para una elección final de diez personas. Al pasar a 71 corríamos el riesgo de quedarnos con 40. Para recuperar esa plaza usamos dos candidatos alternativos. Si las dos elecciones crean a la vez el mismo obstáculo, una conexión con la persona descartada demuestra que el grupo que parecía bloquear la elección todavía puede ampliarse. Entonces ya no cuenta como grupo que haya que cubrir por separado y desaparece el obstáculo.

La [demostración](SEVENTY_ONE.md) incluye los programas y sus recuentos. La última comprobación descarta los 39 tipos de configuración local que quedaban. Es un resultado parcial revisado internamente. Falta un dictamen externo sobre esta ampliación. El problema general sigue abierto.
