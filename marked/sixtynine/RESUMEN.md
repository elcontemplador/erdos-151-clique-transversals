# Qué conseguimos con 69 vértices

Imagina una red de 69 personas. Un grupo cuenta si todos sus miembros se conocen, son al menos dos y nadie más puede incorporarse conociéndolos a todos. Queremos que cada uno de esos grupos tenga al menos un portavoz. Una misma persona puede representar a varios.

**La nueva condición** es que no haya cuatro personas que se conozcan todas entre sí. Para esas redes, el [argumento](PROOF.md) demuestra la predicción del problema de Erdős en el tamaño 69. El resultado previo incluía cualquier red de 70 a 73 personas. Para 69 sigue pendiente el caso general.

## La idea

Llamamos libres a las personas que podemos dejar sin elegir sin que se quede un grupo entero fuera. Si hay catorce libres, ya tenemos la garantía que buscamos. Si no las hay, queremos conservar algunas de las conexiones de modo que quede al menos una dentro de cada grupo y desaparezcan todos los triángulos. A esa red reducida la llamamos certificado.

Imagina que es imposible construirla. Entre las redes contenidas en la original que también fracasan, elige una con el menor número de conexiones. Las ecuaciones que se obtienen sumando tres valores en cada triángulo obligan a que haya **al menos tantos triángulos como conexiones**. A continuación estudiamos qué puede ver cada persona a su alrededor.

En esa segunda cuenta damos valores enteros a los lados de los triángulos según lo que ven sus extremos. La suma por triángulo siempre es cero o positiva. Cada persona tiene un presupuesto y el valor que aporta es menor que ese presupuesto. Como todos los presupuestos juntos suman cero o menos, el total tendría que ser negativo. Las dos cuentas suman exactamente los mismos enteros. Esa contradicción descarta la red que habíamos imaginado.

## Cómo se comprueba

El [programa](verify.py) reconstruye las configuraciones que podrían presentarse y revisa una [tabla de 442 números](prices.txt). El margen mínimo por persona es de 41 unidades. Si cambiamos uno de los números para que el margen baje justo a cero, el programa rechaza la prueba. La [guía](README.md) explica cómo repetir los cálculos.

Este trabajo utiliza resultados previos de otros participantes, en particular los argumentos con dos centros de Carlos Ibáñez Sánchez. Es una demostración asistida por ordenador en revisión. El problema general permanece abierto.
