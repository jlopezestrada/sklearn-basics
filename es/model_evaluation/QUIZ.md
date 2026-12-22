# Cuestionario: Evaluación de modelos y pipelines

Seis preguntas, con una sola respuesta correcta cada una. Piénsalo primero, y después abre la respuesta. Si tienes dudas, el enlace lleva al ejemplo que lo explica.

## Pregunta 1

**Una prueba le da 0.81 a un modelo y 0.79 a otro. ¿Es mejor el primero?**

- **A.** Sí, 0.81 es más que 0.79.
- **B.** No, es mejor el segundo.
- **C.** No podemos decirlo. Puede ser suerte.

<details>
<summary>Respuesta</summary>

**C.** Otra prueba podría dar el resultado contrario. La validación cruzada repite la prueba varias veces y muestra cuánto se mueve la puntuación. Mira [Validación cruzada](01_cross_validation.ipynb).

</details>

## Pregunta 2

**Solo el 1 % de los pagos son fraudes, y un modelo tiene un 99 % de exactitud. ¿Qué sabemos de él?**

- **A.** Casi nada. Un modelo que siempre dice «normal» tiene la misma exactitud.
- **B.** Que es un modelo excelente.
- **C.** Que encuentra el 99 % de los fraudes.

<details>
<summary>Respuesta</summary>

**A.** Fíjate en cuántos fraudes descubre (exhaustividad) y en cuántas de sus alarmas son verdaderas (precisión). Mira [Clases muy desiguales](09_uneven_classes.ipynb).

</details>

## Pregunta 3

**¿Cuándo rellenas los huecos y escalas las columnas?**

- **A.** Antes que nada, con todos los datos.
- **B.** Dentro de un pipeline, para que en cada ronda solo se aprenda de los datos de entrenamiento.
- **C.** Después de entrenar el modelo.

<details>
<summary>Respuesta</summary>

**B.** Si la preparación ve los datos de prueba, la prueba ya no es nueva. Esto se llama fuga de datos. Mira [Pipelines con columnas mezcladas](05_pipelines_mixed_columns.ipynb).

</details>

## Pregunta 4

**La puntuación de entrenamiento y la de validación son bajas las dos, y casi iguales. ¿Qué pruebas?**

- **A.** Conseguir muchos más datos del mismo tipo.
- **B.** Un modelo más flexible, o mejores características.
- **C.** Una penalización más fuerte.

<details>
<summary>Respuesta</summary>

**B.** El modelo es demasiado simple, así que tener más ejemplos no lo ayudaría. Más datos ayudan cuando hay mucha distancia entre las dos puntuaciones. Mira [Curvas de aprendizaje y de validación](03_learning_validation_curves.ipynb).

</details>

## Pregunta 5

**Un modelo da una probabilidad del 80 % a 100 pacientes, y 50 de ellos están enfermos de verdad. ¿Cuál es el problema?**

- **A.** No hay ningún problema.
- **B.** La exactitud es demasiado alta.
- **C.** Las probabilidades no son sinceras, y tenemos que calibrarlas.

<details>
<summary>Respuesta</summary>

**C.** Si el modelo estuviera calibrado, unos 80 estarían enfermos. Mira [Calibración de probabilidades](07_probability_calibration.ipynb).

</details>

## Pregunta 6

**¿Por qué abrimos el conjunto de prueba una sola vez, al final?**

- **A.** Porque cada vez que lo usamos para decidir algo, su puntuación es un poco menos sincera.
- **B.** Porque es lento.
- **C.** Porque scikit-learn no permite usarlo dos veces.

<details>
<summary>Respuesta</summary>

**A.** Si probamos cincuenta modelos y nos quedamos con el mejor en la prueba, estamos eligiendo al que tuvo más suerte. Mira [Búsqueda de hiperparámetros](06_hyperparameter_search.ipynb) y el [proyecto completo](../complete_project/01_customer_churn.ipynb).

</details>
