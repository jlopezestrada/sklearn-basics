# Evaluación de modelos y pipelines

Entrenar un modelo ocupa una línea. Lo difícil es saber si es bueno, mejorarlo, y estar seguro de que el resultado es real. Esta categoría trata de esa parte, y sirve para cualquier modelo.

![Cinco rondas de validación cruzada, cada una con una parte distinta como prueba, y la puntuación de cada ronda](../images/01_cross_validation.png)

## Las preguntas

Cada ejemplo responde a una pregunta. Síguelos en orden, o ve a la que tengas ahora.

| Pregunta | Ejemplo | La herramienta |
| --- | --- | --- |
| ¿Puedo fiarme de esta puntuación? | [Validación cruzada](01_cross_validation.ipynb) | `cross_val_score` |
| ¿Qué tipo de errores comete el modelo? | [Métricas de clasificación](02_classification_metrics.ipynb) | `ConfusionMatrixDisplay`, `RocCurveDisplay` |
| ¿Necesito más datos u otro modelo? | [Curvas de aprendizaje y de validación](03_learning_validation_curves.ipynb) | `learning_curve`, `validation_curve` |
| ¿Mis columnas necesitan la misma escala? | [Escalado de características](04_feature_scaling.ipynb) | `StandardScaler` |
| ¿Cómo preparo juntos números, palabras y huecos? | [Pipelines con columnas mezcladas](05_pipelines_mixed_columns.ipynb) | `make_pipeline`, `make_column_transformer` |
| ¿Qué ajustes son los mejores? | [Búsqueda de hiperparámetros](06_hyperparameter_search.ipynb) | `GridSearchCV`, `RandomizedSearchCV` |
| Cuando el modelo dice 70 %, ¿es verdad? | [Calibración de probabilidades](07_probability_calibration.ipynb) | `CalibratedClassifierCV` |
| ¿Por qué dice eso el modelo? | [Explicar un modelo](08_explaining_a_model.ipynb) | `permutation_importance`, `PartialDependenceDisplay` |
| ¿Y si los casos que busco son muy raros? | [Clases muy desiguales](09_uneven_classes.ipynb) | `class_weight`, `average_precision_score` |
| ¿Con qué columnas me quedo? | [Elegir características](10_choosing_features.ipynb) | `SelectKBest`, `SelectFromModel` |

## Una receta completa

Para ver estos pasos con un problema realista, abre el [proyecto completo](../complete_project/01_customer_churn.ipynb).

1. **Aparta un conjunto de prueba** y no lo toques hasta el final.
2. **Construye un pipeline** con la preparación y el modelo.
3. **Compara modelos y ajustes** con validación cruzada, usando solo los datos de entrenamiento.
4. **Prueba una sola vez al ganador** con el conjunto de prueba. Ese es el número que debes dar.

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=0, stratify=y
)

pipeline = make_pipeline(StandardScaler(), SVC())
settings = {"svc__C": [0.1, 1, 10], "svc__gamma": [0.01, 0.1, 1]}
search = GridSearchCV(pipeline, settings, cv=5).fit(X_train, y_train)

print(search.best_params_)
print(search.score(X_test, y_test))
```

## Tres errores que debes evitar

- **Probar con los datos de entrenamiento.** Un modelo que lo recuerda todo parece perfecto. Mira el árbol completo en [Curvas de aprendizaje y de validación](03_learning_validation_curves.ipynb).
- **La fuga de datos** (*data leakage*). Si escalas, rellenas huecos o eliges características antes de dividir los datos, la prueba deja de ser nueva. Con puro ruido, este error da un 85 % de exactitud en [Pipelines con columnas mezcladas](05_pipelines_mixed_columns.ipynb).
- **Mirar solo la exactitud.** Cuando una clase es rara, un modelo inútil puede tener un 99 % de exactitud. Mira [Clases muy desiguales](09_uneven_classes.ipynb).

## Comprueba lo que sabes

Responde al [cuestionario de esta categoría](QUIZ.md).

## Para leer más

Estas páginas están en inglés:

- [Selección y evaluación de modelos en la guía de scikit-learn](https://scikit-learn.org/stable/model_selection.html)
- [Errores comunes y prácticas recomendadas](https://scikit-learn.org/stable/common_pitfalls.html)
