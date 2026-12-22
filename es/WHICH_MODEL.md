# ¿Qué modelo uso?

Empieza por los datos que tienes, no por el nombre de un modelo. Dos preguntas bastan para encontrar la parte adecuada de este repositorio.

```mermaid
flowchart TD
    A{¿Conoces las respuestas correctas de tus datos?}
    A -->|Sí, de todas las filas| B{¿Qué quieres predecir?}
    A -->|Solo de unas pocas filas| C[Aprendizaje semisupervisado]
    A -->|No| D{¿Qué estás buscando?}
    B -->|Un número| E[Regresión]
    B -->|Una categoría| F[Clasificación]
    D -->|Grupos| G[Agrupamiento]
    D -->|Menos columnas, o un mapa| H[Reducción de dimensionalidad]
    D -->|Casos raros| I[Detección de anomalías]
```

## Después elige un primer modelo

Empieza con el modelo de la columna central. Pasa a la última columna solo si el primer modelo no es lo bastante bueno, y compara los dos con los mismos datos.

| Tu problema | Empieza aquí | Después prueba |
| --- | --- | --- |
| **Regresión**: predecir un número | [Regresión lineal](supervised_learning/01_linear_regression_basic_example.ipynb), o [Ridge](supervised_learning/03_ridge_lasso_elastic_net.ipynb) si hay muchas columnas | [Gradient boosting](supervised_learning/09_gradient_boosting.ipynb) |
| **Clasificación**: predecir una categoría | [Regresión logística](supervised_learning/04_logistic_regression.ipynb) | [Bosque aleatorio](supervised_learning/08_random_forests.ipynb) o [gradient boosting](supervised_learning/09_gradient_boosting.ipynb) |
| **Pocas respuestas**: la mayoría de las filas no tienen etiqueta | [Regresión logística](supervised_learning/04_logistic_regression.ipynb) solo con las filas que la tienen | [Propagación de etiquetas](semisupervised_learning/01_label_spreading.ipynb) |
| **Agrupamiento**: encontrar grupos | [K-means](unsupervised_learning/01_k_means.ipynb) | [HDBSCAN](unsupervised_learning/03_dbscan_hdbscan.ipynb) para formas raras y ruido, [mezclas gaussianas](unsupervised_learning/04_gaussian_mixtures.ipynb) para grupos alargados |
| **Menos columnas**: comprimir los datos | [Análisis de componentes principales](unsupervised_learning/05_pca.ipynb) | |
| **Un mapa**: dibujar datos con muchas columnas | [Análisis de componentes principales](unsupervised_learning/05_pca.ipynb) | [t-SNE](unsupervised_learning/06_t_sne.ipynb) |
| **Detección de anomalías**: encontrar casos raros | [Isolation Forest](unsupervised_learning/07_anomaly_detection.ipynb) | [Local Outlier Factor](unsupervised_learning/07_anomaly_detection.ipynb) si unos grupos son más densos que otros |

## Cuando otra cosa importa más

| Necesitas | Prueba | Por qué |
| --- | --- | --- |
| Explicar cada decisión | [Árbol de decisión](supervised_learning/07_decision_trees.ipynb) | Puedes leerlo como una lista de preguntas |
| Probabilidades de las que te puedas fiar | [Calibración de probabilidades](model_evaluation/07_probability_calibration.ipynb) | Muchos modelos están demasiado seguros, o demasiado poco |
| Saber qué columnas importan | [Explicar un modelo](model_evaluation/08_explaining_a_model.ipynb) | Funciona con cualquier modelo |
| Fronteras curvas con pocas filas | [Máquinas de vectores de soporte](supervised_learning/06_support_vector_machines.ipynb) o [vecinos más cercanos](supervised_learning/05_nearest_neighbours.ipynb) | Se adaptan a la forma, pero tienes que escalar las columnas |
| Respuestas muy rápidas, o recuentos de palabras | [Naive Bayes](supervised_learning/10_naive_bayes.ipynb) | Solo necesita unos pocos números para cada clase |
| Clasificar mensajes u otros textos cortos | [Recuento de palabras con regresión logística](supervised_learning/13_classifying_text.ipynb) | Es rápido, y puedes leer las palabras que aprendió |
| Predecir los próximos días o meses | [Ridge con los últimos días como columnas](supervised_learning/14_predicting_over_time.ipynb) | Puede prolongar una línea que crece, y los árboles no |
| Encontrar casos muy raros, como un fraude | [Cualquier clasificador con pesos para las clases](model_evaluation/09_uneven_classes.ipynb) | Da más importancia a los casos raros |
| Trabajar con imágenes, sonido o textos largos | [Redes neuronales](supervised_learning/11_neural_networks.ipynb), para aprender la idea | Para problemas grandes, usa una librería especializada como PyTorch |

Para ver ocho clasificadores juntos, abre [¿Qué clasificador uso?](supervised_learning/12_classifier_comparison.ipynb)

## Antes de fiarte del resultado

1. **Compara con algo muy sencillo**, como predecir siempre la media o la categoría más común.
2. **Usa [validación cruzada](model_evaluation/01_cross_validation.ipynb)**, porque una sola prueba puede tener suerte.
3. **Elige la medida adecuada.** Con casos raros, la exactitud dice muy poco. Mira [Métricas de clasificación](model_evaluation/02_classification_metrics.ipynb) y [Clases muy desiguales](model_evaluation/09_uneven_classes.ipynb).
4. **Pon la preparación y el modelo en un [pipeline](model_evaluation/05_pipelines_mixed_columns.ipynb)**, para que nada de los datos de prueba llegue al entrenamiento.
5. **Ajusta al final**, con una [búsqueda de hiperparámetros](model_evaluation/06_hyperparameter_search.ipynb). Antes comprueba con las [curvas de aprendizaje](model_evaluation/03_learning_validation_curves.ipynb) si necesitas más datos o un modelo distinto.

Los datos tienen la última palabra. Si dos modelos son casi iguales, quédate con el más sencillo. El [proyecto completo](complete_project/01_customer_churn.ipynb) muestra todos estos pasos con un problema.
