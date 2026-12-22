# Proyecto completo

Las otras categorías explican una idea en cada ejemplo. Aquí verás cómo trabajan juntas, desde una tabla en bruto hasta un modelo que puede usar otro programa.

![A la izquierda, la probabilidad de irse de cada cliente. A la derecha, el dinero ahorrado con cada límite, con el punto más alto en 0.2](../images/01_customer_churn.png)

*El mismo modelo ahorra mucho más dinero con un límite mejor. De [¿Qué clientes se irán?](01_customer_churn.ipynb)*

## Los pasos de un proyecto

```mermaid
flowchart LR
    A[El problema] --> B[Los datos en bruto]
    B --> C[Un conjunto de prueba para el final]
    C --> D[Un primer vistazo]
    D --> E[Comparar modelos]
    E --> F[De una probabilidad a una decisión]
    F --> G[La prueba final]
    G --> H[Guardar y usar el modelo]
    H -->|El mundo cambia| B
```

La mayor parte del trabajo está antes y después del modelo. Estos son los pasos que más se olvidan:

- **Decide qué es un buen resultado antes de abrir los datos.** Pocas veces es la exactitud. En el ejemplo, es el dinero.
- **Guarda el conjunto de prueba en un cajón** hasta haber tomado todas las decisiones, y ábrelo una sola vez.
- **Prefiere el modelo más sencillo** cuando las puntuaciones son casi iguales.
- **Guarda la preparación junto con el modelo**, en un solo pipeline. Si viajan por separado, un día no encajarán.
- **Compruébalo otra vez después de unos meses.** Los datos cambian, y los modelos envejecen.

## El ejemplo

| Ejemplo | Lo que aprenderás |
| --- | --- |
| [¿Qué clientes se irán?](01_customer_churn.ipynb) | Limpiar una tabla que parece real, comparar tres modelos, elegir un límite que ahorra dinero y guardar el modelo |

## Dónde se explica cada paso

| Paso | Ejemplo |
| --- | --- |
| Preparar números y palabras | [Pipelines con columnas mezcladas](../model_evaluation/05_pipelines_mixed_columns.ipynb) |
| Comparar modelos | [Validación cruzada](../model_evaluation/01_cross_validation.ipynb) |
| Encontrar los mejores ajustes | [Búsqueda de hiperparámetros](../model_evaluation/06_hyperparameter_search.ipynb) |
| Fiarse de las probabilidades | [Calibración de probabilidades](../model_evaluation/07_probability_calibration.ipynb) |
| Elegir un límite | [Métricas de clasificación](../model_evaluation/02_classification_metrics.ipynb) |
| Explicar el resultado | [Explicar un modelo](../model_evaluation/08_explaining_a_model.ipynb) |

## Para leer más

Estas páginas están en inglés:

- [Guardar un modelo, en la guía de scikit-learn](https://scikit-learn.org/stable/model_persistence.html)
- [Errores comunes y prácticas recomendadas](https://scikit-learn.org/stable/common_pitfalls.html)
