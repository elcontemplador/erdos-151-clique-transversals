# Qué hemos comprobado en 69 vértices

La pregunta de Erdős #151 compara dos problemas de selección. Dibujemos puntos y unamos algunos pares de puntos. En este lenguaje, un grupo es **completo** si todos sus puntos están unidos entre sí. Es **maximal** si no podemos añadirle otro punto sin romper esa propiedad. Puede ser pequeño aunque en el dibujo haya grupos más grandes. Nos interesan los grupos maximales de dos o más puntos.

¿Cuántos puntos podemos dejar sin marcar si queremos que cada grupo maximal tenga al menos una marca? Erdős, Gallai y Tuza preguntan si siempre podemos dejar tantos como en el peor dibujo del mismo tamaño que no contenga ningún triángulo. En un dibujo así, cada arista ya es un grupo maximal y los puntos sin marcar deben quedar sin aristas entre sí. Denotamos por $H(n)$ esa referencia para $n$ puntos.

**Resultado de este trabajo.** Con 69 puntos siempre podemos dejar al menos $H(69)$ sin marcar. La demostración combina un argumento escrito y cálculos finitos reproducibles. No necesitamos conocer el valor exacto de $H(69)$.

## Un ejemplo de la idea

Tomemos un cuadrado y dibujemos una sola diagonal. Sus dos grupos maximales son los dos triángulos. Si pintamos de rojo la diagonal, cada uno tiene una arista roja. Podemos dejar sin marcar los tres vértices distintos de un extremo de la diagonal. Entre esos tres hay aristas del dibujo original, pero ninguna arista roja.

Buscamos algo semejante en un dibujo cualquiera. Queremos pintar algunas aristas de rojo de modo que

1. cada grupo maximal de al menos dos puntos tenga una arista roja,
2. no aparezca ningún triángulo con las tres aristas rojas.

Si lo logramos, las aristas rojas forman un dibujo sin triángulos sobre los mismos 69 puntos. Por la definición de $H(69)$, hay al menos $H(69)$ puntos que no tienen aristas rojas entre sí. Podemos dejarlos todos sin marcar por la primera condición.

## Por qué basta estudiar ciertos dibujos

Existe un dibujo sin triángulos de [73 puntos](../../level14/README.md) en el que nunca pueden escogerse 15 puntos sin aristas entre ellos. Basta quedarse con 69 para deducir $H(69)\le14$. Si ya podemos dejar 14 puntos sin marcar, la pregunta está resuelta para ese dibujo. Así que solo necesitamos la pintura roja en los que permiten dejar **como máximo 13**.

Suponemos que en uno de esos dibujos es imposible conseguir la pintura. Retiramos condiciones una a una mientras siga siendo imposible. Nos quedamos con una familia de grupos en la que **cada condición importa**. Esto proporciona información nueva. Para cada grupo de la familia existe una pintura que cumple las demás condiciones y falla justo en ese grupo.

* Primero demostramos que los puntos que intervienen en la familia no pueden pertenecer a un grupo completo de cinco. La parte delicada es explicar cómo extender la pintura desde el resto del dibujo.
* A continuación estudiamos qué puede ocurrir alrededor de cada punto de la familia. Los dos extremos de una arista tienen que estar de acuerdo sobre sus vecinos comunes. También hay que poder mantener ese acuerdo al considerar todas las condiciones que pasan por la misma arista. El cálculo deja 2.505 posibilidades locales y en ninguna de ellas las aristas de la familia forman un grupo completo de cuatro.
* Finalmente escogemos, dentro de esas aristas, un conjunto mínimo que impediría la pintura para sus propios grupos maximales. Sus triángulos tendrían que ser al menos tan numerosos como sus aristas. Sumando una tabla de números enteros de dos maneras se demuestra que tendría que ocurrir lo contrario. La comprobación de esa contradicción se hace con sumas y comparaciones exactas.

## Hasta dónde llega

La [demostración](PROOF.md) se refiere a todos los dibujos de 69 puntos, incluidos los que contienen grupos completos de cuatro o de cinco. Combinada con [el resultado para 70 a 73](../GUIDE.md), cubre ese tramo desde 69. Siguen fuera de estos argumentos generales los tamaños **67 y 68**, y no se obtiene la afirmación para todos los tamaños a partir de 74.

La [guía de reproducción](README.md) separa las pruebas rápidas, la construcción de la lista de 2.505 posibilidades y la comprobación final. Los recuentos se refieren a posibilidades locales. No se han enumerado todos los grafos de 69 puntos.
