# Cuestionario: Aprendizaje no supervisado

Seis preguntas, con una sola respuesta correcta cada una. Piénsalo primero, y después abre la respuesta. Si tienes dudas, el enlace lleva al ejemplo que lo explica.

## Pregunta 1

**¿Qué diferencia hay entre el aprendizaje no supervisado y el supervisado?**

- **A.** Es más rápido.
- **B.** En los datos no hay respuestas correctas.
- **C.** Solo funciona con imágenes.

<details>
<summary>Respuesta</summary>

**B.** Nadie le dice al modelo qué tiene que buscar. Él encuentra una estructura, y nosotros decidimos si es útil. Mira [la introducción de esta categoría](README.md).

</details>

## Pregunta 2

**Le pides cinco grupos a K-means, pero los datos solo tienen tres. ¿Qué hace?**

- **A.** Da cinco grupos de todas formas.
- **B.** Se para con un error.
- **C.** Encuentra los tres grupos y deja dos vacíos.

<details>
<summary>Respuesta</summary>

**A.** K-means siempre obedece, así que cortará en trozos algún grupo real. La silueta te ayuda a elegir el número de grupos. Mira [K-means](01_k_means.ipynb).

</details>

## Pregunta 3

**Tus grupos tienen forma de dos lunas, y hay algunos puntos solitarios. ¿Qué pruebas?**

- **A.** K-means con dos grupos.
- **B.** Una mezcla gaussiana.
- **C.** DBSCAN o HDBSCAN.

<details>
<summary>Respuesta</summary>

**C.** Siguen cualquier forma y marcan los puntos solitarios como ruido. Los otros dos buscan grupos redondos u ovalados. Mira [DBSCAN y HDBSCAN](03_dbscan_hdbscan.ipynb).

</details>

## Pregunta 4

**En un mapa de t-SNE, dos grupos están muy lejos uno del otro. ¿Qué significa?**

- **A.** Muy poco. Solo puedes fiarte de los vecinos cercanos.
- **B.** Que son los dos grupos más distintos.
- **C.** Que uno de ellos es un error.

<details>
<summary>Respuesta</summary>

**A.** t-SNE intenta mantener juntos a los vecinos, pero las distancias entre los grupos y sus tamaños pueden cambiar cada vez que lo ejecutas. Mira [t-SNE](06_t_sne.ipynb).

</details>

## Pregunta 5

**¿Qué hace el análisis de componentes principales?**

- **A.** Quita las columnas con más errores.
- **B.** Crea unas pocas columnas nuevas que conservan la mayor dispersión posible.
- **C.** Encuentra grupos.

<details>
<summary>Respuesta</summary>

**B.** Cada columna nueva es una mezcla de las originales. Con unas pocas podemos dibujar, comprimir o limpiar los datos. Mira [Análisis de componentes principales](05_pca.ipynb).

</details>

## Pregunta 6

**¿Por qué solemos escalar las columnas antes de agrupar?**

- **A.** Porque los modelos solo aceptan números entre 0 y 1.
- **B.** Porque los gráficos quedan más bonitos.
- **C.** Porque la columna con los números más grandes lo decidiría todo.

<details>
<summary>Respuesta</summary>

**C.** La mayoría de estos métodos miden distancias. Si una columna va de 0 a 1000 y otra de 0 a 1, solo cuenta la primera. Mira [Escalado de características](../model_evaluation/04_feature_scaling.ipynb).

</details>
