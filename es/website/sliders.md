---
myst:
  html_meta:
    description: Mueve un deslizador y mira cómo cambia un modelo de aprendizaje automático. Sobreajuste, vecinos, máquinas de vectores de soporte, árboles, grupos y umbrales.
---

# Mueve los deslizadores

La mayoría de los modelos tienen uno o dos ajustes importantes. Aquí puedes moverlos y ver al momento qué pasa. Sin código y sin instalar nada.

:::{tip}
Aquí miramos la puntuación de prueba para aprender. En un proyecto real, elige los ajustes con [validación cruzada](model_evaluation/01_cross_validation.ipynb) y guarda el conjunto de prueba para el final.
:::

```{raw} html
<noscript><p><strong>Esta página necesita JavaScript.</strong></p></noscript>
```

## Regresión polinómica

El modelo, en verde, intenta encontrar la línea discontinua, pero solo ve los puntos azules. El grado (**degree**) dice cuánto se puede doblar su curva. Busca el grado con el error de prueba más bajo, y después sube hasta 15.

```{raw} html
<div class="slider-demo" id="demo-polynomial" data-slider="polynomial"></div>
```

[Lee el ejemplo](supervised_learning/02_polynomial_regression.ipynb)

## Vecinos más cercanos

Cada lugar del mapa toma el color que tienen la mayoría de sus vecinos. Un color fuerte significa que casi todos están de acuerdo, y el blanco significa un empate. ¿Cuántos vecinos deben votar? Con 1, busca las islas alrededor de puntos sueltos.

```{raw} html
<div class="slider-demo" id="demo-neighbours" data-slider="neighbours"></div>
```

[Lee el ejemplo](supervised_learning/05_nearest_neighbours.ipynb)

## Máquinas de vectores de soporte

Dos ajustes trabajan juntos. Una **C** grande no acepta errores, y una **gamma** grande hace que cada punto mire solo lo que tiene muy cerca. El blanco es la frontera, o un lugar donde el modelo no tiene una respuesta clara. ¿Puedes encontrar la pareja con la mayor exactitud de prueba?

```{raw} html
<div class="slider-demo" id="demo-vectors" data-slider="vectors"></div>
```

[Lee el ejemplo](supervised_learning/06_support_vector_machines.ipynb)

## Árboles de decisión

Un árbol hace una pregunta tras otra, y cada pregunta corta el mapa en dos. Con **max_depth** eliges cuántas preguntas seguidas puede hacer. La exactitud de entrenamiento sube hasta 1. ¿La sigue la exactitud de prueba?

```{raw} html
<div class="slider-demo" id="demo-tree" data-slider="tree"></div>
```

[Lee el ejemplo](supervised_learning/07_decision_trees.ipynb)

## Gradient boosting

Aquí cada ronda añade un árbol pequeño que corrige los errores de los anteriores. Mueve el deslizador despacio desde la izquierda y mira cómo aparece la curva. Si sigues demasiado tiempo, empieza a seguir el ruido.

```{raw} html
<div class="slider-demo" id="demo-boosting" data-slider="boosting"></div>
```

[Lee el ejemplo](supervised_learning/09_gradient_boosting.ipynb)

## K-means

K-means empieza con cuatro centros en un mal sitio, todos a la izquierda. En cada paso, cada punto se une a su centro más cercano, y después cada centro se mueve al medio de sus puntos. Mueve el deslizador y sigue las cruces.

```{raw} html
<div class="slider-demo" id="demo-kmeans" data-slider="kmeans"></div>
```

[Lee el ejemplo](unsupervised_learning/01_k_means.ipynb)

## DBSCAN

DBSCAN une los puntos que están cerca unos de otros, y **eps** dice cómo de cerca. El círculo negro muestra esta distancia. Un grupo crece a partir de los puntos que tienen al menos 8 puntos en su círculo. Las cruces grises son puntos sin grupo. ¿Con qué valores encuentra las dos lunas?

```{raw} html
<div class="slider-demo" id="demo-dbscan" data-slider="dbscan"></div>
```

[Lee el ejemplo](unsupervised_learning/03_dbscan_hdbscan.ipynb)

## El umbral de una decisión

Un modelo mira solo dos medidas de cada tumor y da una probabilidad. Nosotros decidimos a partir de qué probabilidad lo llamamos maligno. Intenta encontrar todos los malignos, y mira cuántas falsas alarmas cuesta.

```{raw} html
<div class="slider-demo" id="demo-threshold" data-slider="threshold"></div>
```

[Lee el ejemplo](model_evaluation/02_classification_metrics.ipynb)

```{raw} html
<script src="_static/sliders-data.js"></script>
<script src="_static/sliders-text.js"></script>
<script src="_static/sliders.js"></script>
```
