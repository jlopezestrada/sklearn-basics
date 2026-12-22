# Cuestionario: Aprendizaje semisupervisado

Cinco preguntas, con una sola respuesta correcta cada una. Piénsalo primero, y después abre la respuesta. Si tienes dudas, el enlace lleva al ejemplo que lo explica.

## Pregunta 1

**¿Cuándo es útil el aprendizaje semisupervisado?**

- **A.** Cuando tenemos muchos datos, pero solo sabemos la respuesta de unas pocas filas.
- **B.** Cuando tenemos muy pocas filas.
- **C.** Cuando sabemos todas las respuestas.

<details>
<summary>Respuesta</summary>

**A.** Los datos suelen ser baratos y las respuestas caras, porque una persona tiene que mirar cada fila. Mira [la introducción de esta categoría](README.md).

</details>

## Pregunta 2

**¿Cómo le dices a scikit-learn que no sabes la etiqueta de una fila?**

- **A.** Con un texto vacío.
- **B.** Con el número -1.
- **C.** Tienes que borrar la fila.

<details>
<summary>Respuesta</summary>

**B.** Si borras la fila, el modelo no puede usar su posición, y esa es justo la información que queremos. Mira [Propagación de etiquetas](01_label_spreading.ipynb).

</details>

## Pregunta 3

**¿Por qué pueden ayudar las filas sin etiqueta?**

- **A.** Porque el modelo inventa filas nuevas con ellas.
- **B.** Nunca ayudan.
- **C.** Porque muestran la forma de los datos, y los puntos cercanos suelen tener la misma etiqueta.

<details>
<summary>Respuesta</summary>

**C.** Si esto no es verdad en tus datos, también pueden hacer que el modelo sea peor. Mira [la introducción de esta categoría](README.md).

</details>

## Pregunta 4

**Solo puedes pagar a una persona para que etiquete 20 imágenes. ¿Cuáles eliges?**

- **A.** Las 20 primeras.
- **B.** Veinte imágenes típicas y distintas, por ejemplo una de cada grupo de K-means.
- **C.** Las 20 imágenes más raras.

<details>
<summary>Respuesta</summary>

**B.** Cada etiqueta debería hablar por muchas imágenes. Las raras solo se representan a sí mismas. Mira [Aprender con pocas etiquetas](02_learning_from_few_labels.ipynb).

</details>

## Pregunta 5

**¿Con qué tienes que comparar siempre tu modelo semisupervisado?**

- **A.** Con un modelo sencillo que use solo las filas con etiqueta.
- **B.** Con una red neuronal.
- **C.** Con nada, porque no hay respuestas.

<details>
<summary>Respuesta</summary>

**A.** Si el modelo sencillo es igual de bueno, el resto del trabajo no merece la pena. Mira [Aprender con pocas etiquetas](02_learning_from_few_labels.ipynb).

</details>
