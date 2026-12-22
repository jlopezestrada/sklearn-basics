# Aprendizaje semisupervisado

En el [aprendizaje supervisado](../supervised_learning/README.md), todas las filas tienen la respuesta correcta. En el [aprendizaje no supervisado](../unsupervised_learning/README.md), no la tiene ninguna. El aprendizaje semisupervisado está en medio: tenemos muchos datos, pero solo sabemos la respuesta de unas pocas filas.

Es muy común, porque los datos suelen ser baratos y las respuestas son caras. Un hospital tiene miles de imágenes, pero un médico tiene que mirar cada una para decir lo que muestra.

![Dos etiquetas conocidas recorren dos círculos hasta que todos los puntos tienen una](../images/01_label_spreading.png)

*Dos etiquetas conocidas bastan para 300 puntos. De [Propagación de etiquetas](01_label_spreading.ipynb).*

## ¿Por qué pueden ayudar los datos sin respuestas?

No nos dicen la respuesta, pero muestran la forma de los datos. Si dos puntos están en la misma multitud, probablemente tienen la misma etiqueta. Cuando esto es verdad, una etiqueta puede bastar para toda la multitud. Cuando no lo es, los datos sin respuestas pueden hacer que el modelo sea **peor**.

## Los ejemplos

| Ejemplo | La idea en una frase |
| --- | --- |
| [Propagación de etiquetas](01_label_spreading.ipynb) | Cada etiqueta conocida pasa a sus vecinos, paso a paso. |
| [Aprender con pocas etiquetas](02_learning_from_few_labels.ipynb) | Reconocer dígitos escritos a mano con solo 20 etiquetas, y elegir qué imágenes etiquetar. |

## Los métodos de scikit-learn

| Método | Cómo funciona | Bueno para | Cuidado con |
| --- | --- | --- | --- |
| `LabelPropagation` | Las etiquetas pasan de vecino a vecino, y las conocidas nunca cambian. | Etiquetas de las que te fías | Una etiqueta equivocada convence a sus vecinos |
| `LabelSpreading` | La misma idea, pero una etiqueta conocida puede cambiar si sus vecinos no están de acuerdo. | Etiquetas con algunos errores | Tú eliges los vecinos y cuánto fiarte de las etiquetas |
| `SelfTrainingClassifier` | Un clasificador etiqueta las filas en las que está muy seguro, y vuelve a aprender con ellas. | Usar un clasificador que ya tienes | Si está seguro y se equivoca, aprende sus propios errores |

## Consejos

1. **Marca las etiquetas desconocidas con -1.** Así sabe scikit-learn que falta una etiqueta.
2. **Compara siempre con un modelo sencillo** que use solo las filas con respuesta. Si la diferencia es pequeña, el modelo sencillo es mejor.
3. **Guarda algunas filas con respuesta para la prueba**, y no las uses para nada más. Mira [Validación cruzada](../model_evaluation/01_cross_validation.ipynb).
4. **Elige lo que etiquetas.** Veinte filas distintas y típicas pueden enseñar más que veinte filas elegidas al azar.
5. **Escala tus características** cuando tengan unidades distintas, porque estos métodos miden distancias. Mira [Escalado de características](../model_evaluation/04_feature_scaling.ipynb).

## En código

```python
import numpy as np
from sklearn.datasets import load_iris
from sklearn.semi_supervised import LabelSpreading

X, y = load_iris(return_X_y=True)
labels = np.full(len(y), -1)  # -1 significa que no conocemos la etiqueta
known = [0, 25, 50, 75, 100, 125]  # dos flores de cada especie
labels[known] = y[known]

model = LabelSpreading(kernel="knn", n_neighbors=10).fit(X, labels)
print(f"{(model.transduction_ == y).mean():.2f}")
```

## Comprueba lo que sabes

Responde al [cuestionario de esta categoría](QUIZ.md).

## Para leer más

Esta página está en inglés:

- [El aprendizaje semisupervisado en la guía de scikit-learn](https://scikit-learn.org/stable/modules/semi_supervised.html)
