# Which Model Should I Use?

Start with the data that you have, not with the name of a model. Two questions are enough to find the right part of this repository.

```mermaid
flowchart TD
    A{Do you know the right answers for your data?}
    A -->|Yes, for all the rows| B{What do you want to predict?}
    A -->|Only for a few rows| C[Semi-supervised learning]
    A -->|No| D{What are you looking for?}
    B -->|A number| E[Regression]
    B -->|A category| F[Classification]
    D -->|Groups| G[Clustering]
    D -->|Fewer columns, or a map| H[Dimensionality reduction]
    D -->|Strange cases| I[Anomaly detection]
```

## Then choose a first model

Begin with the model in the middle column. Move to the last column only if the first model is not good enough, and compare both with the same data.

| Your problem | Start here | Then try |
| --- | --- | --- |
| **Regression**: predict a number | [Linear regression](supervised_learning/01_linear_regression_basic_example.ipynb), or [Ridge](supervised_learning/03_ridge_lasso_elastic_net.ipynb) if there are many columns | [Gradient boosting](supervised_learning/09_gradient_boosting.ipynb) |
| **Classification**: predict a category | [Logistic regression](supervised_learning/04_logistic_regression.ipynb) | [Random forest](supervised_learning/08_random_forests.ipynb) or [gradient boosting](supervised_learning/09_gradient_boosting.ipynb) |
| **Few answers**: most rows have no label | [Logistic regression](supervised_learning/04_logistic_regression.ipynb) with only the rows that have one | [Label spreading](semisupervised_learning/01_label_spreading.ipynb) |
| **Clustering**: find groups | [K-means](unsupervised_learning/01_k_means.ipynb) | [HDBSCAN](unsupervised_learning/03_dbscan_hdbscan.ipynb) for strange shapes and noise, [Gaussian mixtures](unsupervised_learning/04_gaussian_mixtures.ipynb) for stretched groups |
| **Fewer columns**: compress the data | [Principal component analysis](unsupervised_learning/05_pca.ipynb) | |
| **A map**: draw data with many columns | [Principal component analysis](unsupervised_learning/05_pca.ipynb) | [t-SNE](unsupervised_learning/06_t_sne.ipynb) |
| **Anomaly detection**: find strange cases | [Isolation Forest](unsupervised_learning/07_anomaly_detection.ipynb) | [Local Outlier Factor](unsupervised_learning/07_anomaly_detection.ipynb) if some groups are denser than others |

## When something else matters more

| You need | Try | Why |
| --- | --- | --- |
| To explain every decision | [Decision tree](supervised_learning/07_decision_trees.ipynb) | You can read it as a list of questions |
| Probabilities that you can trust | [Probability calibration](model_evaluation/07_probability_calibration.ipynb) | Many models are too sure, or not sure enough |
| To know which columns matter | [Explaining a model](model_evaluation/08_explaining_a_model.ipynb) | It works with any model |
| Curved borders with few rows | [Support vector machines](supervised_learning/06_support_vector_machines.ipynb) or [nearest neighbours](supervised_learning/05_nearest_neighbours.ipynb) | They adapt to the shape, but you must scale the columns |
| Very fast answers, or word counts | [Naive Bayes](supervised_learning/10_naive_bayes.ipynb) | It only needs a few numbers for each class |
| To classify messages or other short texts | [Word counts with logistic regression](supervised_learning/13_classifying_text.ipynb) | It is fast, and you can read the words that it learned |
| To predict the next days or months | [Ridge with the last days as columns](supervised_learning/14_predicting_over_time.ipynb) | It can continue a line that grows, and trees cannot |
| To find very rare cases, such as fraud | [Any classifier with class weights](model_evaluation/09_uneven_classes.ipynb) | It makes the rare cases more important |
| To work with images, sound or long texts | [Neural networks](supervised_learning/11_neural_networks.ipynb), to learn the idea | For big problems, use a specialised library such as PyTorch |

To see eight classifiers side by side, open [Which classifier should I use?](supervised_learning/12_classifier_comparison.ipynb)

## Before you trust the result

1. **Compare with something very simple**, such as always predicting the average or the most common category.
2. **Use [cross-validation](model_evaluation/01_cross_validation.ipynb)**, because one test can be lucky.
3. **Choose the right measure.** With rare cases, accuracy says very little. See [Classification metrics](model_evaluation/02_classification_metrics.ipynb) and [Very uneven classes](model_evaluation/09_uneven_classes.ipynb).
4. **Put the preparation and the model in a [pipeline](model_evaluation/05_pipelines_mixed_columns.ipynb)**, so that nothing from the test data reaches the training.
5. **Tune at the end**, with a [hyperparameter search](model_evaluation/06_hyperparameter_search.ipynb). First check with [learning curves](model_evaluation/03_learning_validation_curves.ipynb) if you need more data or a different model.

The data has the last word. If two models are almost equal, keep the simpler one. The [complete project](complete_project/01_customer_churn.ipynb) shows all these steps with one problem.
