[English](../README.md) | **Español**

# scikit-learn básico, en español

Ejemplos de scikit-learn en Python para aprender aprendizaje automático: 36 notebooks cortos, con un lenguaje sencillo y muchas imágenes.

**[Léelo como una página web](https://jlopezestrada.github.io/sklearn-basics/es/)**, con una página para cada ejemplo, un buscador y [deslizadores para jugar con los modelos](https://jlopezestrada.github.io/sklearn-basics/es/sliders.html).

**¿Empiezas en el aprendizaje automático?** Sigue la [ruta de aprendizaje](LEARNING_PATH.md), con un cuestionario corto para cada categoría.

**¿Ya tienes un problema que resolver?** Responde a dos preguntas en [¿Qué modelo uso?](WHICH_MODEL.md)

## Galería

| Ejemplo | Lo que vas a ver |
| --- | --- |
| <a href="supervised_learning/01_linear_regression_basic_example.ipynb"><img src="images/01_linear_regression.png" width="320" alt="Puntos con ruido, con la recta real y la recta aprendida casi una encima de la otra"></a> | **[Regresión lineal con datos sintéticos](supervised_learning/01_linear_regression_basic_example.ipynb)**<br>Los datos salen de una recta conocida, así que puedes comprobar cuánto se acerca el modelo. |
| <a href="supervised_learning/01_linear_regression_ch_example.ipynb"><img src="images/01_linear_regression_california_housing.png" width="320" alt="Mapa de California donde los distritos más caros siguen la costa"></a> | **[Regresión lineal con precios de viviendas en California](supervised_learning/01_linear_regression_ch_example.ipynb)**<br>Datos reales con problemas reales: dónde falla el modelo y qué características importan. |
| <a href="supervised_learning/02_polynomial_regression.ipynb"><img src="images/02_polynomial_regression.png" width="320" alt="Tres curvas ajustadas a los mismos puntos: una recta, una onda suave y una curva salvaje"></a> | **[Regresión polinómica y sobreajuste](supervised_learning/02_polynomial_regression.ipynb)**<br>Los mismos datos con un modelo demasiado simple, uno adecuado y uno demasiado flexible. |
| <a href="supervised_learning/03_ridge_lasso_elastic_net.ipynb"><img src="images/03_ridge_lasso_elastic_net.png" width="320" alt="Coeficientes que se encogen hacia cero cuando crece la penalización, un gráfico para cada modelo"></a> | **[Ridge, Lasso y Elastic Net](supervised_learning/03_ridge_lasso_elastic_net.ipynb)**<br>Cómo encoge los coeficientes una penalización, por qué Lasso quita características y cuándo salva a un modelo. |
| <a href="supervised_learning/04_logistic_regression.ipynb"><img src="images/04_logistic_regression.png" width="320" alt="Tres zonas de color, una por especie, que se vuelven pálidas cerca de las fronteras"></a> | **[Regresión logística](supervised_learning/04_logistic_regression.ipynb)**<br>¿Qué especie de flor es, y cuánto de seguro está el modelo? Tu primer clasificador. |
| <a href="supervised_learning/05_nearest_neighbours.ipynb"><img src="images/05_nearest_neighbours.png" width="320" alt="Tres mapas de los mismos puntos: islas salvajes con un vecino, una onda limpia con 15 y una frontera borrosa con 100"></a> | **[K vecinos más cercanos](supervised_learning/05_nearest_neighbours.ipynb)**<br>Los puntos más cercanos votan. Mira cómo cambia la frontera con el número de votantes, y por qué importa la escala. |
| <a href="supervised_learning/06_support_vector_machines.ipynb"><img src="images/06_support_vector_machines.png" width="320" alt="El mismo anillo de puntos separado con una recta, un círculo y una curva suave"></a> | **[Máquinas de vectores de soporte](supervised_learning/06_support_vector_machines.ipynb)**<br>La calle más ancha entre dos clases, y el truco del kernel que permite doblarla. |
| <a href="supervised_learning/07_decision_trees.ipynb"><img src="images/07_decision_trees.png" width="320" alt="Un árbol de decisión pequeño junto a las tres zonas de color que crea"></a> | **[Árboles de decisión](supervised_learning/07_decision_trees.ipynb)**<br>Dos preguntas bastan para distinguir tres especies. Mira el árbol y las zonas que recorta. |
| <a href="supervised_learning/08_random_forests.ipynb"><img src="images/08_random_forests.png" width="320" alt="Los mismos puntos con 1, 5 y 100 árboles: las cajas duras y estrechas se convierten en una frontera suave"></a> | **[Bosques aleatorios](supervised_learning/08_random_forests.ipynb)**<br>Votan muchos árboles distintos. La frontera se suaviza y el modelo sabe cuándo tiene dudas. |
| <a href="supervised_learning/09_gradient_boosting.ipynb"><img src="images/09_gradient_boosting.png" width="320" alt="La predicción después de 1, 10 y 50 rondas, y debajo los errores que quedan, que se reducen a ruido"></a> | **[Gradient boosting](supervised_learning/09_gradient_boosting.ipynb)**<br>Cada árbol corrige los errores de los anteriores. Mira cómo desaparecen los errores, y aprende cuándo parar. |
| <a href="supervised_learning/10_naive_bayes.ipynb"><img src="images/10_naive_bayes.png" width="320" alt="Una campana para cada especie sobre sus flores, y anillos ovalados alrededor de cada grupo en un mapa"></a> | **[Naive Bayes](supervised_learning/10_naive_bayes.ipynb)**<br>¿Cómo es una flor típica de cada especie? Un modelo muy rápido, y el tipo de problema que no puede resolver. |
| <a href="supervised_learning/11_neural_networks.ipynb"><img src="images/11_neural_networks.png" width="320" alt="Las dos lunas separadas con 1, 4 y 50 neuronas: una frontera recta, un zigzag y una forma detallada"></a> | **[Redes neuronales](supervised_learning/11_neural_networks.ipynb)**<br>Cada neurona añade un pliegue a la frontera. Mira cómo aprende una red, y en qué se fijan sus neuronas. |
| <a href="supervised_learning/12_classifier_comparison.ipynb"><img src="images/12_classifier_comparison.png" width="320" alt="Ocho clasificadores en tres problemas, cada uno con una frontera distinta entre los mismos puntos"></a> | **[¿Qué clasificador uso?](supervised_learning/12_classifier_comparison.ipynb)**<br>Ocho modelos uno al lado del otro con los mismos datos, y una guía corta para elegir. |
| <a href="supervised_learning/13_classifying_text.ipynb"><img src="images/13_classifying_text.png" width="320" alt="Cuatro temas con las diez palabras que el modelo aprendió de cada uno, como engine, hockey, doctor y orbit"></a> | **[Clasificar textos](supervised_learning/13_classifying_text.ipynb)**<br>De las palabras a los números: un modelo que lee mensajes y dice de qué tratan, y cómo puede hacer trampas. |
| <a href="supervised_learning/14_predicting_over_time.ipynb"><img src="images/14_predicting_over_time.png" width="320" alt="Alquileres de bicicletas reales y predichos durante seis meses, con una caída a cero el día de un huracán"></a> | **[Predecir en el tiempo](supervised_learning/14_predicting_over_time.ipynb)**<br>¿Cuántas bicicletas se alquilarán mañana? Por qué el pasado debe predecir el futuro, y nunca al revés. |
| <a href="model_evaluation/01_cross_validation.ipynb"><img src="images/01_cross_validation.png" width="320" alt="Cinco rondas de validación cruzada, cada una con una parte distinta como prueba, y la puntuación de cada ronda"></a> | **[Validación cruzada](model_evaluation/01_cross_validation.ipynb)**<br>Una sola prueba depende de la suerte. Mira cómo cinco pruebas dan una puntuación de la que te puedes fiar. |
| <a href="model_evaluation/02_classification_metrics.ipynb"><img src="images/02_classification_metrics.png" width="320" alt="Tres matrices de confusión del mismo modelo: un umbral bajo encuentra más tumores y uno alto da menos falsas alarmas"></a> | **[Métricas de clasificación](model_evaluation/02_classification_metrics.ipynb)**<br>La exactitud no basta. Dos tipos de errores, y un umbral que cambia unos por otros. |
| <a href="model_evaluation/03_learning_validation_curves.ipynb"><img src="images/03_learning_validation_curves.png" width="320" alt="Tres curvas de aprendizaje: dos líneas que se juntan abajo, dos muy separadas y dos que se juntan arriba"></a> | **[Curvas de aprendizaje y de validación](model_evaluation/03_learning_validation_curves.ipynb)**<br>¿Más datos u otro modelo? Dos gráficos que te dicen qué hacer después. |
| <a href="model_evaluation/04_feature_scaling.ipynb"><img src="images/04_feature_scaling.png" width="320" alt="Los mismos vinos antes de escalar, aplastados en una línea vertical, y después, en tres grupos"></a> | **[Escalado de características](model_evaluation/04_feature_scaling.ipynb)**<br>Lo que tu modelo ve de verdad cuando una columna tiene números grandes y otra los tiene pequeños. |
| <a href="model_evaluation/05_pipelines_mixed_columns.ipynb"><img src="images/05_pipelines_mixed_columns.png" width="320" alt="Un pipeline dibujado con cajas: los números y las categorías siguen caminos distintos y se juntan en el modelo"></a> | **[Pipelines con columnas mezcladas](model_evaluation/05_pipelines_mixed_columns.ipynb)**<br>Números, palabras y huecos en un solo objeto, y una trampa que encuentra patrones en puro ruido. |
| <a href="model_evaluation/06_hyperparameter_search.ipynb"><img src="images/06_hyperparameter_search.png" width="320" alt="Un mapa de exactitudes para dos ajustes, con una gran zona oscura de buenos valores y el mejor marcado"></a> | **[Búsqueda de hiperparámetros](model_evaluation/06_hyperparameter_search.ipynb)**<br>Encuentra los mejores ajustes automáticamente, sobre un mapa, y mide el resultado sin engañarte. |
| <a href="model_evaluation/07_probability_calibration.ipynb"><img src="images/07_probability_calibration.png" width="320" alt="Probabilidad predicha frente a la realidad en tres modelos: uno sobre la línea, uno demasiado seguro y uno demasiado tímido"></a> | **[Calibración de probabilidades](model_evaluation/07_probability_calibration.ipynb)**<br>Cuando un modelo dice 70 %, ¿pasa el 70 % de las veces? Cómo comprobarlo y cómo corregirlo. |
| <a href="model_evaluation/08_explaining_a_model.ipynb"><img src="images/08_explaining_a_model.png" width="320" alt="Tres gráficos de cómo sube la predicción con los triglicéridos, el índice de masa corporal y la tensión, con una línea fina por paciente"></a> | **[Explicar un modelo](model_evaluation/08_explaining_a_model.ipynb)**<br>¿Qué características usa el modelo, y cómo? Y por qué la respuesta habla del modelo, no del mundo. |
| <a href="model_evaluation/09_uneven_classes.ipynb"><img src="images/09_uneven_classes.png" width="320" alt="Miles de pagos normales y unos pocos fraudes, con las fronteras de un modelo normal y de uno equilibrado"></a> | **[Clases muy desiguales](model_evaluation/09_uneven_classes.ipynb)**<br>Un pago de cada cien es un fraude. Por qué un 99 % de exactitud puede ser inútil, y cómo encontrar los casos raros. |
| <a href="model_evaluation/10_choosing_features.ipynb"><img src="images/10_choosing_features.png" width="320" alt="Las puntuaciones de 53 columnas, donde solo destacan las 13 reales, y la exactitud que baja al añadir las demás"></a> | **[Elegir características](model_evaluation/10_choosing_features.ipynb)**<br>Cuarenta columnas inútiles confunden a un modelo. Encuentra las buenas, y mira cuándo falla el método sencillo. |
| <a href="unsupervised_learning/01_k_means.ipynb"><img src="images/01_k_means.png" width="320" alt="Cuatro centros salen de una esquina y viajan hasta que cada uno está en medio de un grupo"></a> | **[K-means](unsupervised_learning/01_k_means.ipynb)**<br>Mira cómo se mueven los centros hasta encontrar los grupos, y aprende cuántos grupos pedir. |
| <a href="unsupervised_learning/02_hierarchical_clustering.ipynb"><img src="images/02_hierarchical_clustering.png" width="320" alt="El árbol genealógico de 150 flores, cortado en tres ramas, junto a los tres grupos en un mapa"></a> | **[Agrupamiento jerárquico](unsupervised_learning/02_hierarchical_clustering.ipynb)**<br>Un árbol genealógico de los datos. Córtalo donde quieras para tener más o menos grupos. |
| <a href="unsupervised_learning/03_dbscan_hdbscan.ipynb"><img src="images/03_dbscan_hdbscan.png" width="320" alt="K-means corta las dos lunas por la mitad, y DBSCAN sigue las dos formas y deja fuera el ruido"></a> | **[DBSCAN y HDBSCAN](unsupervised_learning/03_dbscan_hdbscan.ipynb)**<br>Grupos de cualquier forma, encontrados buscando multitudes. Los puntos que no encajan se marcan como ruido. |
| <a href="unsupervised_learning/04_gaussian_mixtures.ipynb"><img src="images/04_gaussian_mixtures.png" width="320" alt="K-means corta una nube larga en diagonal, y una mezcla gaussiana cubre cada nube con su propio óvalo"></a> | **[Mezclas gaussianas](unsupervised_learning/04_gaussian_mixtures.ipynb)**<br>Nubes ovaladas en lugar de grupos redondos, con una probabilidad para cada punto. |
| <a href="unsupervised_learning/05_pca.ipynb"><img src="images/05_pca.png" width="320" alt="Diez dígitos escritos a mano reconstruidos con 2, 10 y 30 números, cada fila más nítida que la anterior"></a> | **[Análisis de componentes principales](unsupervised_learning/05_pca.ipynb)**<br>Dígitos reconstruidos con unos pocos números, un mapa de todos ellos y un truco para limpiar imágenes con ruido. |
| <a href="unsupervised_learning/06_t_sne.ipynb"><img src="images/06_t_sne.png" width="320" alt="Los mismos dígitos en dos mapas: mezclados con PCA y separados en islas con t-SNE"></a> | **[t-SNE](unsupervised_learning/06_t_sne.ipynb)**<br>Diez dígitos que se separan en islas, y tres cosas que estos mapas no te dicen. |
| <a href="unsupervised_learning/07_anomaly_detection.ipynb"><img src="images/07_anomaly_detection.png" width="320" alt="Dos mapas de lo raro: un método ignora los puntos cercanos a un grupo denso y el otro dibuja un anillo ajustado a su alrededor"></a> | **[Detección de anomalías](unsupervised_learning/07_anomaly_detection.ipynb)**<br>Encuentra los puntos que no se parecen a ningún otro, con dos métodos que no siempre están de acuerdo. |
| <a href="unsupervised_learning/08_colour_compression.ipynb"><img src="images/08_colour_compression.png" width="320" alt="La misma foto de una flor con todos sus colores y con 4, 16 y 64"></a> | **[Compresión de los colores de una imagen](unsupervised_learning/08_colour_compression.ipynb)**<br>Una foto pintada otra vez con solo unos pocos colores, elegidos por K-means. Foto de vultilion, CC BY 2.0. |
| <a href="semisupervised_learning/01_label_spreading.ipynb"><img src="images/01_label_spreading.png" width="320" alt="Dos etiquetas conocidas recorren dos círculos, paso a paso, hasta que todos los puntos tienen una"></a> | **[Propagación de etiquetas](semisupervised_learning/01_label_spreading.ipynb)**<br>Dos etiquetas conocidas bastan para 300 puntos, porque cada una pasa a sus vecinos. |
| <a href="semisupervised_learning/02_learning_from_few_labels.ipynb"><img src="images/02_learning_from_few_labels.png" width="320" alt="Un mapa de dígitos escritos a mano, primero con 20 etiquetas y después con un color para cada imagen"></a> | **[Aprender con pocas etiquetas](semisupervised_learning/02_learning_from_few_labels.ipynb)**<br>Reconocer dígitos escritos a mano cuando alguien ha etiquetado solo 20 imágenes. |
| <a href="complete_project/01_customer_churn.ipynb"><img src="images/01_customer_churn.png" width="320" alt="La probabilidad de irse de cada cliente, y el dinero ahorrado con cada límite, con el punto más alto en 0.2"></a> | **[Un proyecto completo: ¿qué clientes se irán?](complete_project/01_customer_churn.ipynb)**<br>De una tabla en bruto a un modelo guardado que hace predicciones y ahorra dinero. |

## Para empezar

**En el navegador:** [ejecuta los notebooks en Google Colab](COLAB.md), sin instalar nada.

**En tu ordenador:** necesitas Python 3.12 o posterior.

```bash
git clone https://github.com/jlopezestrada/sklearn-basics.git
cd sklearn-basics
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Después abre cualquier notebook de la carpeta `es/` y ejecútalo de principio a fin.

Cada notebook termina con tres ejercicios y un enlace a las respuestas. Dos ejemplos leen una tabla de la carpeta [`data/`](../data/README.md#en-español), donde puedes ver su fuente y su licencia.

El código es el mismo que en inglés, con los comentarios y los textos de los gráficos en español. Los nombres de las variables siguen en inglés, como en casi todo el código que encontrarás por ahí.

## Categorías

### 1. Aprendizaje supervisado
El modelo aprende de ejemplos que ya tienen la respuesta correcta, y después responde por sí mismo ante casos nuevos. Aquí están la regresión, que predice números, y la clasificación, que predice categorías. Empieza por la [introducción al aprendizaje supervisado](supervised_learning/README.md). Carpeta: `supervised_learning/`
- [Regresión lineal con datos sintéticos](supervised_learning/01_linear_regression_basic_example.ipynb)
- [Regresión lineal con precios de viviendas en California](supervised_learning/01_linear_regression_ch_example.ipynb) (descarga los datos la primera vez)
- [Regresión polinómica y sobreajuste](supervised_learning/02_polynomial_regression.ipynb)
- [Ridge, Lasso y Elastic Net](supervised_learning/03_ridge_lasso_elastic_net.ipynb)
- [Regresión logística](supervised_learning/04_logistic_regression.ipynb)
- [K vecinos más cercanos](supervised_learning/05_nearest_neighbours.ipynb)
- [Máquinas de vectores de soporte](supervised_learning/06_support_vector_machines.ipynb)
- [Árboles de decisión](supervised_learning/07_decision_trees.ipynb)
- [Bosques aleatorios](supervised_learning/08_random_forests.ipynb)
- [Gradient boosting](supervised_learning/09_gradient_boosting.ipynb)
- [Naive Bayes](supervised_learning/10_naive_bayes.ipynb)
- [Redes neuronales](supervised_learning/11_neural_networks.ipynb)
- [¿Qué clasificador uso?](supervised_learning/12_classifier_comparison.ipynb)
- [Clasificar textos](supervised_learning/13_classifying_text.ipynb) (descarga los datos la primera vez)
- [Predecir en el tiempo](supervised_learning/14_predicting_over_time.ipynb)

### 2. Aprendizaje no supervisado
Los datos no tienen respuestas, y el modelo busca por sí mismo los patrones y la estructura. Empieza por la [introducción al aprendizaje no supervisado](unsupervised_learning/README.md). Carpeta: `unsupervised_learning/`
- [K-means](unsupervised_learning/01_k_means.ipynb)
- [Agrupamiento jerárquico](unsupervised_learning/02_hierarchical_clustering.ipynb)
- [DBSCAN y HDBSCAN](unsupervised_learning/03_dbscan_hdbscan.ipynb)
- [Mezclas gaussianas](unsupervised_learning/04_gaussian_mixtures.ipynb)
- [Análisis de componentes principales](unsupervised_learning/05_pca.ipynb)
- [t-SNE](unsupervised_learning/06_t_sne.ipynb)
- [Detección de anomalías](unsupervised_learning/07_anomaly_detection.ipynb)
- [Compresión de los colores de una imagen](unsupervised_learning/08_colour_compression.ipynb)

### 3. Aprendizaje semisupervisado
Está entre los dos anteriores. El modelo aprende de unas pocas filas con respuesta y de muchas más que no la tienen. Empieza por la [introducción al aprendizaje semisupervisado](semisupervised_learning/README.md). Carpeta: `semisupervised_learning/`
- [Propagación de etiquetas](semisupervised_learning/01_label_spreading.ipynb)
- [Aprender con pocas etiquetas](semisupervised_learning/02_learning_from_few_labels.ipynb)

### 4. Evaluación de modelos y pipelines
Entrenar un modelo es solo la mitad del trabajo. Esta categoría explica cómo medir si un modelo es bueno, cómo comparar y ajustar modelos sin hacer trampas, y cómo unir la preparación de los datos y el modelo en un solo pipeline. Empieza por la [introducción a la evaluación de modelos](model_evaluation/README.md). Carpeta: `model_evaluation/`
- [Validación cruzada](model_evaluation/01_cross_validation.ipynb)
- [Métricas de clasificación](model_evaluation/02_classification_metrics.ipynb)
- [Curvas de aprendizaje y de validación](model_evaluation/03_learning_validation_curves.ipynb)
- [Escalado de características](model_evaluation/04_feature_scaling.ipynb)
- [Pipelines con columnas mezcladas](model_evaluation/05_pipelines_mixed_columns.ipynb)
- [Búsqueda de hiperparámetros](model_evaluation/06_hyperparameter_search.ipynb)
- [Calibración de probabilidades](model_evaluation/07_probability_calibration.ipynb)
- [Explicar un modelo](model_evaluation/08_explaining_a_model.ipynb)
- [Clases muy desiguales](model_evaluation/09_uneven_classes.ipynb)
- [Elegir características](model_evaluation/10_choosing_features.ipynb)

### 5. Proyecto completo
Un problema realista de principio a fin: decidir qué es un buen resultado, limpiar una tabla en bruto, comparar modelos, convertir una probabilidad en una decisión, y guardar el modelo para usarlo en otro programa. Empieza por la [introducción al proyecto](complete_project/README.md). Carpeta: `complete_project/`
- [Un proyecto completo: ¿qué clientes se irán?](complete_project/01_customer_churn.ipynb)

## Contribuir

¿Has encontrado un error, o tienes una idea para un ejemplo? Lee [cómo contribuir](CONTRIBUTING.md). También explica cómo se organiza cada notebook y cómo funciona la página web.
