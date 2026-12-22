# Learning Path

There are 36 examples here, and you don't need to choose where to start. Follow these six stages in order. Each one uses what you learned before.

You need to know a bit of Python. You don't need to know machine learning, and there are very few formulas.

**How to use it**

- Read one example at a time, slowly. Two in a day are enough.
- Change something in the code and run it again. If you prefer not to install anything, [use Google Colab](COLAB.md).
- Try the three exercises at the end before you look at the answers.
- When you finish a category, answer its quiz.

## 1. First steps

You will train your first models and meet the biggest enemy, overfitting.

1. [Linear regression on synthetic data](supervised_learning/01_linear_regression_basic_example.ipynb)
2. [Linear regression on California housing prices](supervised_learning/01_linear_regression_ch_example.ipynb)
3. [Polynomial regression and overfitting](supervised_learning/02_polynomial_regression.ipynb)
4. [Logistic regression](supervised_learning/04_logistic_regression.ipynb)

**Now you can** predict a number or a category, and explain why a perfect score is suspicious.

## 2. Is the model good?

Before you learn more models, learn to measure them. This is the stage that most people skip.

1. [Cross-validation](model_evaluation/01_cross_validation.ipynb)
2. [Classification metrics](model_evaluation/02_classification_metrics.ipynb)
3. [Feature scaling](model_evaluation/04_feature_scaling.ipynb)
4. [Pipelines with mixed columns](model_evaluation/05_pipelines_mixed_columns.ipynb)

**Now you can** compare two models without lying to yourself.

## 3. The most useful models

Each model has its own way to look at the data. The last example puts them side by side.

1. [Ridge, Lasso and Elastic Net](supervised_learning/03_ridge_lasso_elastic_net.ipynb)
2. [K-nearest neighbours](supervised_learning/05_nearest_neighbours.ipynb)
3. [Support vector machines](supervised_learning/06_support_vector_machines.ipynb)
4. [Decision trees](supervised_learning/07_decision_trees.ipynb)
5. [Random forests](supervised_learning/08_random_forests.ipynb)
6. [Gradient boosting](supervised_learning/09_gradient_boosting.ipynb)
7. [Naive Bayes](supervised_learning/10_naive_bayes.ipynb)
8. [Neural networks](supervised_learning/11_neural_networks.ipynb)
9. [Which classifier should I use?](supervised_learning/12_classifier_comparison.ipynb)
10. [Classifying text](supervised_learning/13_classifying_text.ipynb)
11. [Predicting over time](supervised_learning/14_predicting_over_time.ipynb)

**Check what you know:** [quiz on supervised learning](supervised_learning/QUIZ.md)

## 4. Make it better

Your model works. Now find its best settings, understand it and trust its answers.

1. [Learning and validation curves](model_evaluation/03_learning_validation_curves.ipynb)
2. [Hyperparameter search](model_evaluation/06_hyperparameter_search.ipynb)
3. [Choosing features](model_evaluation/10_choosing_features.ipynb)
4. [Very uneven classes](model_evaluation/09_uneven_classes.ipynb)
5. [Probability calibration](model_evaluation/07_probability_calibration.ipynb)
6. [Explaining a model](model_evaluation/08_explaining_a_model.ipynb)

**Check what you know:** [quiz on model evaluation](model_evaluation/QUIZ.md)

## 5. Data without answers

Sometimes nobody knows the right answer, or only for a few rows.

1. [K-means](unsupervised_learning/01_k_means.ipynb)
2. [Hierarchical clustering](unsupervised_learning/02_hierarchical_clustering.ipynb)
3. [DBSCAN and HDBSCAN](unsupervised_learning/03_dbscan_hdbscan.ipynb)
4. [Gaussian mixtures](unsupervised_learning/04_gaussian_mixtures.ipynb)
5. [Principal component analysis](unsupervised_learning/05_pca.ipynb)
6. [t-SNE](unsupervised_learning/06_t_sne.ipynb)
7. [Anomaly detection](unsupervised_learning/07_anomaly_detection.ipynb)
8. [Image colour compression](unsupervised_learning/08_colour_compression.ipynb)
9. [Label spreading](semisupervised_learning/01_label_spreading.ipynb)
10. [Learning from few labels](semisupervised_learning/02_learning_from_few_labels.ipynb)

**Check what you know:** [quiz on unsupervised learning](unsupervised_learning/QUIZ.md) and [quiz on semi-supervised learning](semisupervised_learning/QUIZ.md)

## 6. Everything together

The last example is a complete project, from a raw table to a saved model.

1. [Which customers will leave?](complete_project/01_customer_churn.ipynb)

**Now you can** start your own project. Choose a question that you really care about, and find a table that can answer it. [Which model should I use?](WHICH_MODEL.md) will help you with the first model.

## Are you in a hurry?

These seven examples give you the most important ideas:

1. [Linear regression on synthetic data](supervised_learning/01_linear_regression_basic_example.ipynb)
2. [Polynomial regression and overfitting](supervised_learning/02_polynomial_regression.ipynb)
3. [Logistic regression](supervised_learning/04_logistic_regression.ipynb)
4. [Cross-validation](model_evaluation/01_cross_validation.ipynb)
5. [Random forests](supervised_learning/08_random_forests.ipynb)
6. [K-means](unsupervised_learning/01_k_means.ipynb)
7. [Which customers will leave?](complete_project/01_customer_churn.ipynb)
