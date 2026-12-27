# ¿Cuándo podemos dejar a trece personas sin elegir?

En una reunión dibujamos una línea entre cada dos personas que se conocen. Un grupo cuenta si tiene al menos dos personas, todas se conocen entre sí y nadie de fuera conoce a cada una de ellas. Queremos que cada grupo tenga al menos una persona elegida como representante. Una misma persona puede representar a varios grupos.

El [problema 151 de Erdős](https://erdosproblemaday.com/problem/151) pregunta si, entre las redes de un mismo tamaño, siempre hay una de las más difíciles donde **nunca se conocen tres personas entre sí**.

El 27 de diciembre de 2026, [Erdős Problem a Day](https://erdosproblemaday.com/submission/jnk52w) dio el dictamen **VERIFIED**. Su revisor de IA reconstruyó el cálculo local a partir del texto y obtuvo los mismos recuentos en cada paso. Según su búsqueda, los casos de 61 y 62 personas sin restricciones parecen nuevos. La revisión usa como datos las cotas de Ramsey citadas.

## Qué se obtiene ahora

La respuesta que da esta [demostración](THIRTEEN.md) es afirmativa para todas las redes de **hasta 66 personas**. El resultado previo llegaba a 60. La pregunta general sigue abierta.

El paso clave empieza en 61. Si ya puedes dejar a trece personas sin elegir, has conseguido lo que se busca para este nivel. Si no puedes, demostramos que es posible borrar algunas conexiones, conservando a todas las personas y respetando dos condiciones.

1. No queda ningún triángulo de conocidos.
2. En cada grupo que contaba al principio queda al menos una pareja conectada.

Para representar a todos los grupos originales basta con elegir a alguien de cada pareja que ha quedado. De ahí sale la comparación con el peor caso sin triángulos.

## Por qué el número 61 tiene interés

Llamamos $R(3,13)$ al número mínimo de personas a partir del cual toda reunión tiene tres conocidos mutuos o trece personas que no se conocen entre sí. Hay un ejemplo de 60 sin ninguno de los dos. En ese ejemplo cada pareja conectada ya es un grupo completo. No podemos dejar sin elegir a trece personas porque, elijamos las que elijamos, dos se conocen y su pareja quedaría sin representación.

La prueba identifica el punto exacto a partir del cual **siempre** se puede dejar sin elegir a trece personas, incluso cuando hay grupos mucho mayores que una pareja. Es precisamente $R(3,13)$. Aún no sabemos cuánto vale ese número. Tampoco afirmamos que en toda reunión de 61 personas ya se pueda prescindir de trece. El teorema permite resolver la comparación con las redes sin triángulos sin conocer ese valor.

## Cómo se busca un error

Imagina que hay una red que no se puede simplificar. Elegimos una de las más pequeñas en número de conexiones que fallan. Tapamos las conexiones de una persona y vemos todas las maneras de conservar o borrar las de sus vecinos. Después intentamos destapar las suyas. Nos interesan las configuraciones que impedirían hacerlo.

Dos vecinos tienen que estar de acuerdo sobre las conexiones que ven ambos. Usamos esa condición para ir descartando configuraciones imposibles. Una cuenta matemática reduce el último caso a ocho vecinos y doce conexiones entre ellos. Ahí quedan 163 configuraciones. Una pasada las reduce a 87, la siguiente a 12 y la última a cero. [Dos programas](CHECKS.md) generaron los casos por caminos distintos y coincidieron en cada etapa.

Una primera versión se apoyaba en una clasificación que tiene un contraejemplo. La [observación publicada por Erdős Problem a Day](https://erdosproblemaday.com/day/151-k10-the-core-is-locally-wagner) nos permitió localizar el fallo. Se pueden construir [dos redes distintas](flags.py) de 17 y 21 personas en las que los ocho vecinos de cada persona forman exactamente el mismo dibujo. La versión actual repite el cálculo teniendo en cuenta **todos** los dibujos posibles en el último caso.

[Demostración y alcance](THIRTEEN.md) · [Antecedentes y créditos](CREDIT.md) · [Comprobaciones](CHECKS.md) · [Trabajo anterior](../RESUMEN.md)
