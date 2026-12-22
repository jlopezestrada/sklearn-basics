# Aprendizaje supervisado

En el aprendizaje supervisado, el modelo aprende de ejemplos que ya tienen la respuesta correcta. Le enseñamos muchas flores con el nombre de su especie, o muchas casas con su precio. Después le preguntamos por una flor o una casa que nunca ha visto.

![Ocho clasificadores en tres problemas. Cada uno dibuja una frontera distinta entre los mismos puntos](../images/12_classifier_comparison.png)

*Ocho modelos, los mismos datos, y ocho formas distintas de separarlos. La imagen es de [¿Qué clasificador uso?](12_classifier_comparison.ipynb)*

## Las palabras básicas

| Palabra | Significado | Ejemplo |
| --- | --- | --- |
| **Características** (`X`), en inglés *features* | Lo que sabemos de cada caso. Una columna por característica. | Largo y ancho de un pétalo |
| **Objetivo** (`y`), en inglés *target* | Lo que queremos predecir. | La especie de la flor |
| **Datos de entrenamiento** | Los ejemplos de los que aprende el modelo. | El 70 % de las flores |
| **Datos de prueba** | Ejemplos que apartamos para comprobar el modelo. Nunca los ve durante el entrenamiento. | El otro 30 % |

## Dos tipos de problemas

- **Regresión**: el objetivo es un número, como un precio o una temperatura.
- **Clasificación**: el objetivo es una categoría, como una especie o un dígito del 0 al 9.

Muchos modelos pueden hacer las dos cosas. Por ejemplo, hay un `RandomForestRegressor` y un `RandomForestClassifier`.

## Los pasos son siempre los mismos

```mermaid
flowchart LR
    A[Datos con respuestas] --> B[Datos de entrenamiento]
    A --> C[Datos de prueba]
    B --> D["model.fit(X_train, y_train)"]
    D --> E["model.predict(X_test)"]
    C --> E
    E --> F[Comparar con las respuestas reales]
```

En scikit-learn todos los modelos tienen los mismos métodos, así que este código funciona con cualquiera:

```python
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
print(model.score(X_test, y_test))
```

Para probar otro modelo, cambia solo la línea que lo crea.

## El gran enemigo: el sobreajuste

Un modelo puede fallar de dos maneras:

- **Infraajuste** (*underfitting*): es demasiado simple y se le escapa el patrón. Es malo con los datos de entrenamiento y con los de prueba.
- **Sobreajuste** (*overfitting*): es demasiado flexible y aprende el ruido de memoria. Es excelente con los datos de entrenamiento y malo con los de prueba.

Casi todos los modelos tienen un ajuste que controla este equilibrio, y cada notebook muestra qué pasa cuando lo mueves. La [regresión polinómica](02_polynomial_regression.ipynb) es el mejor sitio para verlo por primera vez.

![Tres curvas ajustadas a los mismos puntos: una recta, una onda suave y una curva salvaje](../images/02_polynomial_regression.png)

## Los modelos

Sigue los notebooks en orden, o salta al que necesites.

| Modelo | La idea en una frase | Bueno para | Cuidado con | Ajuste principal |
| --- | --- | --- | --- | --- |
| [Regresión lineal](01_linear_regression_basic_example.ipynb) | Encontrar la recta más cercana a los puntos. | Un primer modelo para cualquier número | Relaciones que no son rectas | |
| [Regresión polinómica](02_polynomial_regression.ipynb) | Dejar que la recta se doble. | Curvas suaves con pocas características | Los grados altos sobreajustan enseguida | `degree` |
| [Ridge, Lasso y Elastic Net](03_ridge_lasso_elastic_net.ipynb) | Una recta con una penalización para los coeficientes grandes. | Muchas características y pocas filas | Las características necesitan la misma escala | `alpha` |
| [Regresión logística](04_logistic_regression.ipynb) | Convertir una recta en una probabilidad. | Un primer modelo para cualquier categoría | Fronteras que no son rectas | `alpha` |
| [K vecinos más cercanos](05_nearest_neighbours.ipynb) | Pedir a los ejemplos más cercanos que voten. | Conjuntos de datos pequeños con fronteras curvas | Las características necesitan la misma escala | `n_neighbors` |
| [Máquinas de vectores de soporte](06_support_vector_machines.ipynb) | Dejar la calle más ancha posible entre las clases. | Conjuntos de datos pequeños y medianos | Lentas con muchas filas, necesitan escalado | `C`, `gamma` |
| [Árboles de decisión](07_decision_trees.ipynb) | Hacer una serie de preguntas de sí o no. | Explicar cada decisión | Sobreajustan y cambian mucho con los datos | `max_depth` |
| [Bosques aleatorios](08_random_forests.ipynb) | Votan muchos árboles distintos. | Tablas, casi sin tocar nada | Difíciles de explicar | `n_estimators` |
| [Gradient boosting](09_gradient_boosting.ipynb) | Cada árbol corrige los errores de los anteriores. | La mejor exactitud en tablas | Con demasiadas rondas sobreajusta | `learning_rate`, rondas |
| [Naive Bayes](10_naive_bayes.ipynb) | ¿Con qué clase son más probables estos valores? | Respuestas muy rápidas, texto | Características relacionadas, probabilidades extremas | `var_smoothing` |
| [Redes neuronales](11_neural_networks.ipynb) | Capas de unidades pequeñas que aprenden juntas. | Imágenes, sonido y texto | Necesitan escalado, más datos y más ajustes | `hidden_layer_sizes`, `learning_rate_init` |

También hay una [regresión lineal con datos reales](01_linear_regression_ch_example.ipynb), los precios de las casas de California.

Dos ejemplos usan los mismos modelos con un tipo especial de datos:

- [Clasificar textos](13_classifying_text.ipynb): cómo convertir palabras en columnas.
- [Predecir en el tiempo](14_predicting_over_time.ipynb): cómo usar el pasado para predecir el futuro, sin hacer trampas.

¿No sabes por dónde empezar? [¿Qué clasificador uso?](12_classifier_comparison.ipynb) compara ocho de ellos y termina con una guía corta.

## Comprueba lo que sabes

Responde al [cuestionario de esta categoría](QUIZ.md).

## Para leer más

Estas páginas están en inglés:

- [El aprendizaje supervisado en la guía de scikit-learn](https://scikit-learn.org/stable/supervised_learning.html)
- [Cómo elegir el modelo adecuado, un mapa de scikit-learn](https://scikit-learn.org/stable/machine_learning_map.html)
