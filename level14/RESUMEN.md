# El caso de 73 personas

Imagina una reunión de 73 personas. Nos interesan los grupos de al menos dos personas en los que todos se conocen y a los que ya no se puede añadir a nadie que conozca a todo el grupo. Queremos elegir representantes de manera que en cada grupo quede al menos uno. La misma persona puede representar a varios grupos.

Erdős, Gallai y Tuza preguntan si, para cada número de asistentes, hay una reunión de las más difíciles de representar en la que nunca se conocen tres personas entre sí.

**La [demostración](README.md) da una respuesta afirmativa para exactamente 73 asistentes.** El resultado [anterior](../threshold/RESUMEN.md) cubría todos los tamaños hasta 66. Los tamaños intermedios que queden por encima o en el umbral de Ramsey $R(3,14)$ siguen pendientes en este trabajo. La prueba tampoco calcula el número exacto de representantes que requiere el peor caso para 73.

## Cómo se llega al resultado

A partir de 73 asistentes, si resulta imposible dejar sin elegir a catorce, la prueba permite borrar algunas relaciones hasta que desaparecen todos los triángulos. Queda al menos una relación en cada uno de los grupos originales. Por tanto, elegir representantes para cubrir las relaciones que quedan sirve también para todos esos grupos.

En el caso de 73, si ya es posible dejar fuera a catorce personas, basta un ejemplo conocido. [Kolodyazhny](https://www.ramseygraphs.org/graph/3-15-73-1) construyó una red sin triángulos de 73 personas en la que se pueden dejar fuera catorce y es imposible dejar fuera quince. El [programa de comprobación](order73.py) vuelve a contar las 246.029 maneras de dejar fuera a catorce en ese ejemplo.

La parte nueva de la prueba trata las redes con triángulos. Una de sus ideas se puede imaginar con cuatro personas fijas y nueve parejas, todas distintas. Supongamos que, cualquiera que sea la elección de una persona por pareja, podemos dejar fuera a las trece personas resultantes. Si los integrantes de cada pareja se conocen y nadie más conoce a ambos, podemos adaptar las nueve elecciones para que no conozcan a una persona concreta de las 51 restantes. Eso obliga a cada una de esas 51 personas a conocer al menos a una de las cuatro fijas, pues de lo contrario podríamos dejarla fuera también. El resto del argumento estudia cuándo hay suficientes relaciones para que esto pueda suceder.

El caso sin grupos de cuatro personas que se conozcan entre sí ya está tratado desde 71 por [Carlos Ibáñez Sánchez](https://github.com/Ovidio1988/Erdos-151-Clique-Transversals/blob/f6841df87e0164976f0af35ddb85b86f208aa580/Erdos151.md). Aquí se permiten también esos grupos. El resultado depende de un [lema local con verificación por ordenador](../threshold/CHECKS.md). La revisión adversarial de esta ampliación es interna.
