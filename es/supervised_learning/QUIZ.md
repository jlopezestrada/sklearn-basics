# Cuestionario: Aprendizaje supervisado

Seis preguntas, con una sola respuesta correcta cada una. Piénsalo primero, y después abre la respuesta. Si tienes dudas, el enlace lleva al ejemplo que lo explica.

## Pregunta 1

**Un modelo tiene una exactitud de 1.00 con los datos de entrenamiento y de 0.72 con los de prueba. ¿Qué está pasando?**

- **A.** Es un modelo muy bueno.
- **B.** Se ha aprendido de memoria los datos de entrenamiento.
- **C.** Es demasiado simple.

<details>
<summary>Respuesta</summary>

**B.** Esto es sobreajuste. El modelo recuerda el ruido de los datos de entrenamiento, y el ruido es distinto en los datos nuevos. Un modelo demasiado simple es malo con los dos. Mira [Regresión polinómica y sobreajuste](02_polynomial_regression.ipynb).

</details>

## Pregunta 2

**Quieres predecir cuántos minutos llegará tarde un autobús. ¿Qué tipo de problema es?**

- **A.** Regresión.
- **B.** Clasificación.
- **C.** Agrupamiento.

<details>
<summary>Respuesta</summary>

**A.** La respuesta es un número. Sería clasificación si solo quisieras saber «tarde» o «a tiempo». Mira [la introducción de esta categoría](README.md).

</details>

## Pregunta 3

**En los K vecinos más cercanos, ¿qué pasa cuando `n_neighbors` es muy grande?**

- **A.** La frontera se vuelve salvaje, con islas alrededor de puntos sueltos.
- **B.** Nada, el resultado es siempre el mismo.
- **C.** La frontera se vuelve demasiado suave y se pierde la forma de los grupos.

<details>
<summary>Respuesta</summary>

**C.** Votan tantos vecinos que hasta los que están lejos dan su opinión. Las islas aparecen con un solo vecino. Mira [K vecinos más cercanos](05_nearest_neighbours.ipynb).

</details>

## Pregunta 4

**¿Qué diferencia hay entre un bosque aleatorio y el gradient boosting?**

- **A.** En un bosque los árboles trabajan por separado y votan. En el boosting, cada árbol corrige los errores de los anteriores.
- **B.** Un bosque es para números y el boosting es para categorías.
- **C.** Ninguna, son dos nombres del mismo modelo.

<details>
<summary>Respuesta</summary>

**A.** Los dos usan muchos árboles, pero por esta razón tener más árboles no le hace daño a un bosque, y demasiadas rondas sí pueden hacérselo al boosting. Mira [Bosques aleatorios](08_random_forests.ipynb) y [Gradient boosting](09_gradient_boosting.ipynb).

</details>

## Pregunta 5

**Un modelo que clasifica mensajes tiene una sorprendente exactitud de 0.97. ¿Qué haces primero?**

- **A.** Celebrarlo y publicarlo.
- **B.** Mirar las palabras con más peso.
- **C.** Añadir más palabras.

<details>
<summary>Respuesta</summary>

**B.** Una puntuación demasiado buena suele tener una mala razón. En nuestro ejemplo, el modelo se había aprendido los nombres de las personas que escribían los mensajes. Mira [Clasificar textos](13_classifying_text.ipynb).

</details>

## Pregunta 6

**Tienes las ventas de cada día de los últimos tres años, y quieres predecir el mes que viene. ¿Cómo pruebas el modelo?**

- **A.** Mezclando todos los días y apartando el 20 %.
- **B.** Con los mismos días que usaste para entrenar.
- **C.** Entrenando con los días más antiguos y probando con los más recientes.

<details>
<summary>Respuesta</summary>

**C.** La prueba debe parecerse a la vida real, y en la vida real no conocemos los días siguientes. Si mezclas los días, la puntuación parece mucho mejor de lo que es. Mira [Predecir en el tiempo](14_predicting_over_time.ipynb).

</details>
