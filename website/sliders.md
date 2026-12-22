---
myst:
  html_meta:
    description: Move a slider and see how a machine learning model changes. Overfitting, neighbours, support vector machines, trees, clusters and thresholds.
---

# Move the sliders

Most models have one or two important settings. Here you can move them and see at once what happens. No code, and nothing to install.

:::{tip}
Here we look at the test score to learn. In a real project, choose the settings with [cross-validation](model_evaluation/01_cross_validation.ipynb) and keep the test set for the end.
:::

```{raw} html
<noscript><p><strong>This page needs JavaScript.</strong></p></noscript>
```

## Polynomial regression

The model, in green, tries to find the dashed line, but it only sees the blue points. The **degree** says how much its curve can bend. Look for the degree with the lowest test error, and then go to 15.

```{raw} html
<div class="slider-demo" id="demo-polynomial" data-slider="polynomial"></div>
```

[Read the example](supervised_learning/02_polynomial_regression.ipynb)

## Nearest neighbours

Each place on the map gets the colour that most of its neighbours have. A strong colour means that almost all of them agree, and white means a draw. How many neighbours should vote? With 1, look for the islands around single points.

```{raw} html
<div class="slider-demo" id="demo-neighbours" data-slider="neighbours"></div>
```

[Read the example](supervised_learning/05_nearest_neighbours.ipynb)

## Support vector machines

Two settings work together. A large **C** does not accept mistakes, and a large **gamma** makes each point look only at what is very close. White is the border, or a place where the model has no clear answer. Can you find the pair with the highest test accuracy?

```{raw} html
<div class="slider-demo" id="demo-vectors" data-slider="vectors"></div>
```

[Read the example](supervised_learning/06_support_vector_machines.ipynb)

## Decision trees

A tree asks one question after another, and each question cuts the map in two. With **max_depth** you choose how many questions it can ask in a row. The training accuracy goes up to 1. Does the test accuracy follow it?

```{raw} html
<div class="slider-demo" id="demo-tree" data-slider="tree"></div>
```

[Read the example](supervised_learning/07_decision_trees.ipynb)

## Gradient boosting

Here each round adds a small tree that corrects the errors of the previous ones. Move the slider slowly from the left, and watch how the curve appears. If you continue for too long, it starts to follow the noise.

```{raw} html
<div class="slider-demo" id="demo-boosting" data-slider="boosting"></div>
```

[Read the example](supervised_learning/09_gradient_boosting.ipynb)

## K-means

K-means starts with four centres in a bad place, all on the left. In each step, every point joins its closest centre, and then each centre moves to the middle of its points. Move the slider and follow the crosses.

```{raw} html
<div class="slider-demo" id="demo-kmeans" data-slider="kmeans"></div>
```

[Read the example](unsupervised_learning/01_k_means.ipynb)

## DBSCAN

DBSCAN joins points that are close to each other, and **eps** says how close. The black circle shows this distance. A group grows from the points that have at least 8 points in their circle. The grey crosses are points without a group. For which values does it find the two moons?

```{raw} html
<div class="slider-demo" id="demo-dbscan" data-slider="dbscan"></div>
```

[Read the example](unsupervised_learning/03_dbscan_hdbscan.ipynb)

## The threshold of a decision

A model looks at only two measurements of each tumour and gives a probability. We decide from which probability we call it malignant. Try to find all the malignant ones, and see how many false alarms it costs.

```{raw} html
<div class="slider-demo" id="demo-threshold" data-slider="threshold"></div>
```

[Read the example](model_evaluation/02_classification_metrics.ipynb)

```{raw} html
<script src="_static/sliders-data.js"></script>
<script src="_static/sliders-text.js"></script>
<script src="_static/sliders.js"></script>
```
