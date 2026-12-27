# ¿Cuántas personas necesitamos para representar a todos los grupos?

Imagina una reunión. Un grupo cuenta si tiene al menos dos personas, todas se conocen entre sí y nadie más puede unirse conociendo a todos. Una misma persona puede pertenecer a varios grupos. Queremos elegir representantes de forma que cada grupo cuente con al menos uno.

El [problema 151 de Erdős](https://erdosproblemaday.com/problem/151) pregunta si, entre todas las redes de un mismo tamaño, siempre hay una de las más difíciles en la que **nunca se conocen tres personas entre sí**.

El resultado [hasta 66 personas](threshold/RESUMEN.md) cuenta con un [segundo dictamen favorable de Erdős Problem a Day](https://erdosproblemaday.com/submission/jnk52w). [Los casos de 70 a 73](marked/RESUMEN.md) están en un borrador posterior con revisión interna. Entre ambos quedan 67, 68 y 69.

## Qué aporta esta propuesta

El [trabajo anterior](https://github.com/twinkevangelism/erdos-research/blob/121f6746e03ff33d7a275348d518b4a7dfbe5a5d/problem151/order50/MIXED53.md) había dejado tres posibilidades alrededor de un grupo de cuatro personas para una reunión de 53. Proponemos una forma de descartarlas. La propuesta permite simplificar esas redes conservando todas las elecciones de representantes que funcionan en la red simplificada. Con otros resultados se obtiene la respuesta afirmativa hasta 60 personas. [21ybv ya había presentado otra demostración](https://github.com/21ybv/erdos-clique-transversals/blob/50f9ec5c3e6e93190800a8d1a999897003d31e40/proofs/151/PROOF_upto60_simple.md) que cubre ese intervalo. Su método también ofrece una simplificación más fuerte cuando se cumplen sus hipótesis. Aportamos una ruta distinta para llegar a la conclusión. El [primer dictamen](https://erdosproblemaday.com/submission/5jroao) nos señaló ese antecedente y comprobó los pasos centrales de nuestra propuesta. El resultado depende de las [cotas y teoremas citados](SOURCES.md). La pregunta para tamaños arbitrarios sigue abierta.

El argumento tiene dos ideas fáciles de ilustrar.

* **Quitar varias conexiones a la vez.** Al quitar una conexión puede desaparecer un grupo entero. Buscamos cómo quitar varias de modo que cada grupo antiguo contenga algún grupo que siga contando en la nueva red. Quien representa a todos los grupos nuevos representa también a todos los antiguos.
* **Cambiar una persona por dos en el recuento.** En el último caso, apartar a una vecina común permite incorporar a otras dos. Hacemos la cuenta desde cuatro puntos de vista y corregimos las repeticiones. La misma cantidad tendría que ser como mínimo 402 y como máximo 396. Por eso esa configuración no puede existir.

## Un ejemplo que se puede comprobar en casa

Escribe las diez parejas que se pueden formar con los números 0, 1, 2, 3 y 4. Dos parejas se conocen si comparten un número. En esta red hay quince grupos que cuentan. Escoge las cuatro parejas que empiezan por cero.

Por separado, **ninguna de las treinta conexiones** se puede borrar conservando la garantía sobre los representantes. Sin embargo, podemos borrar estas seis de una vez.

| Primera pareja | Parejas con las que deja de tener conexión |
|---|---|
| 01 | 03, 12, 14 |
| 02 | 04, 12, 23 |

El [programa del ejemplo](example.py) comprueba las 1.024 formas de elegir personas. Antes funcionaban 383 selecciones, después funcionan 234 y todas ellas funcionaban también antes. Esto ilustra la idea de la sección 7. La prueba para 53 vértices necesita además las demás secciones y los dos cálculos exhaustivos.

## Qué se ha comprobado

El 26 de diciembre de 2026, [Erdős Problem a Day](https://erdosproblemaday.com/submission/5jroao) dio el dictamen **VERIFIED** al trabajo sobre 53 vértices. Sus revisores de IA leyeron cada sección por duplicado, repitieron los cálculos y comprobaron en Lean los dos teoremas previos que usamos. Nuestra parte es una demostración escrita. La revisión se refiere a su corrección y deja fuera la ampliación a 63.

[Leer la demostración en inglés](PROOF.md) · [Ver qué se deduce](COROLLARY.md)
