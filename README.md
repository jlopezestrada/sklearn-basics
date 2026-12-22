![GitHub last commit](https://img.shields.io/github/last-commit/jlopezestrada/sklearn-basics)
![GitHub issues](https://img.shields.io/github/issues/jlopezestrada/sklearn-basics)

# Scikit-learn basics
**English** | [Español](es/README.md)

A repository containing examples of Scikit-learn usage in Python for machine learning applications.

<p align="center"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/0/05/Scikit_learn_logo_small.svg/2560px-Scikit_learn_logo_small.svg.png" width="300px"></p>

**[Read it as a website](https://jlopezestrada.github.io/sklearn-basics/)**, with a page for each example, a search box and [sliders to play with the models](https://jlopezestrada.github.io/sklearn-basics/sliders.html).

**New to machine learning?** Follow the [learning path](LEARNING_PATH.md), with a short quiz for each category.

**Do you already have a problem to solve?** Answer two questions in [Which model should I use?](WHICH_MODEL.md)

## Gallery

| Example | What you will see |
| --- | --- |
| <a href="supervised_learning/01_linear_regression_basic_example.ipynb"><img src="images/01_linear_regression.png" width="320" alt="Noisy points with the target line and the learned line almost on top of each other"></a> | **[Linear regression on synthetic data](supervised_learning/01_linear_regression_basic_example.ipynb)**<br>The data comes from a known line, so you can check how close the model gets to it. |
| <a href="supervised_learning/01_linear_regression_ch_example.ipynb"><img src="images/01_linear_regression_california_housing.png" width="320" alt="Map of California where the most expensive districts follow the coast"></a> | **[Linear regression on California housing prices](supervised_learning/01_linear_regression_ch_example.ipynb)**<br>Real data with real problems: where the model fails, and which features matter. |
| <a href="supervised_learning/02_polynomial_regression.ipynb"><img src="images/02_polynomial_regression.png" width="320" alt="Three curves fitted to the same points: a straight line, a smooth wave and a wild curve"></a> | **[Polynomial regression and overfitting](supervised_learning/02_polynomial_regression.ipynb)**<br>The same data fitted by a model that is too simple, one that is about right and one that is too flexible. |
| <a href="supervised_learning/03_ridge_lasso_elastic_net.ipynb"><img src="images/03_ridge_lasso_elastic_net.png" width="320" alt="Coefficients shrinking towards zero as the penalty grows, one chart for each model"></a> | **[Ridge, Lasso and Elastic Net](supervised_learning/03_ridge_lasso_elastic_net.ipynb)**<br>How a penalty shrinks the coefficients, why Lasso removes features, and when it rescues a model. |
| <a href="supervised_learning/04_logistic_regression.ipynb"><img src="images/04_logistic_regression.png" width="320" alt="Three coloured regions, one per species, that turn pale near the borders between them"></a> | **[Logistic regression](supervised_learning/04_logistic_regression.ipynb)**<br>Which species of flower is it, and how sure is the model? Your first classifier. |
| <a href="supervised_learning/05_nearest_neighbours.ipynb"><img src="images/05_nearest_neighbours.png" width="320" alt="Three maps of the same points: wild islands with one neighbour, a clean wave with 15, a blurred border with 100"></a> | **[K-nearest neighbours](supervised_learning/05_nearest_neighbours.ipynb)**<br>The closest points vote. See how the number of voters shapes the border, and why scaling matters. |
| <a href="supervised_learning/06_support_vector_machines.ipynb"><img src="images/06_support_vector_machines.png" width="320" alt="The same ring of points separated with a straight line, a circle and a smooth curve"></a> | **[Support vector machines](supervised_learning/06_support_vector_machines.ipynb)**<br>The widest street between two classes, and the kernel trick that lets it bend. |
| <a href="supervised_learning/07_decision_trees.ipynb"><img src="images/07_decision_trees.png" width="320" alt="A small decision tree beside the three coloured regions it creates"></a> | **[Decision trees](supervised_learning/07_decision_trees.ipynb)**<br>Two questions are enough to tell three species apart. See the tree and the regions it cuts. |
| <a href="supervised_learning/08_random_forests.ipynb"><img src="images/08_random_forests.png" width="320" alt="The same points with 1, 5 and 100 trees: hard thin boxes turn into a soft border"></a> | **[Random forests](supervised_learning/08_random_forests.ipynb)**<br>Many different trees vote. The border gets smoother and the model knows when it is not sure. |
| <a href="supervised_learning/09_gradient_boosting.ipynb"><img src="images/09_gradient_boosting.png" width="320" alt="The prediction after 1, 10 and 50 rounds, with the remaining errors below, which shrink to noise"></a> | **[Gradient boosting](supervised_learning/09_gradient_boosting.ipynb)**<br>Each tree corrects the errors of the ones before. Watch the errors disappear, and learn when to stop. |
| <a href="supervised_learning/10_naive_bayes.ipynb"><img src="images/10_naive_bayes.png" width="320" alt="A bell curve for each species over its flowers, and oval rings around each group on a map"></a> | **[Naive Bayes](supervised_learning/10_naive_bayes.ipynb)**<br>What does a typical flower of each species look like? A very fast model, and the kind of problem it cannot solve. |
| <a href="supervised_learning/11_neural_networks.ipynb"><img src="images/11_neural_networks.png" width="320" alt="The two moons separated with 1, 4 and 50 neurons: a straight border, a zigzag and a detailed shape"></a> | **[Neural networks](supervised_learning/11_neural_networks.ipynb)**<br>Every neuron adds a fold to the border. See how a network learns, and what its neurons look at. |
| <a href="supervised_learning/12_classifier_comparison.ipynb"><img src="images/12_classifier_comparison.png" width="320" alt="Eight classifiers on three problems, each one drawing a different border between the same points"></a> | **[Which classifier should I use?](supervised_learning/12_classifier_comparison.ipynb)**<br>Eight models side by side on the same data, and a short guide to choose one. |
| <a href="supervised_learning/13_classifying_text.ipynb"><img src="images/13_classifying_text.png" width="320" alt="Four topics with the ten words that the model learned for each one, such as engine, hockey, doctor and orbit"></a> | **[Classifying text](supervised_learning/13_classifying_text.ipynb)**<br>From words to numbers: a model that reads messages and says what they are about, and how it can cheat. |
| <a href="supervised_learning/14_predicting_over_time.ipynb"><img src="images/14_predicting_over_time.png" width="320" alt="Real and predicted bicycle rentals for six months, with a fall to zero on the day of a hurricane"></a> | **[Predicting over time](supervised_learning/14_predicting_over_time.ipynb)**<br>How many bicycles will people rent tomorrow? Why the past must predict the future, and never the other way round. |
| <a href="model_evaluation/01_cross_validation.ipynb"><img src="images/01_cross_validation.png" width="320" alt="Five rounds of cross-validation, each one with a different fold as the test, and the score of each round"></a> | **[Cross-validation](model_evaluation/01_cross_validation.ipynb)**<br>One test depends on luck. See how five tests give a score that you can trust. |
| <a href="model_evaluation/02_classification_metrics.ipynb"><img src="images/02_classification_metrics.png" width="320" alt="Three confusion matrices of the same model: a low threshold finds more tumours, a high one gives fewer false alarms"></a> | **[Classification metrics](model_evaluation/02_classification_metrics.ipynb)**<br>Accuracy is not enough. Two kinds of mistakes, and one threshold that exchanges them. |
| <a href="model_evaluation/03_learning_validation_curves.ipynb"><img src="images/03_learning_validation_curves.png" width="320" alt="Three learning curves: two lines that meet low, two lines far apart, and two lines that meet high"></a> | **[Learning and validation curves](model_evaluation/03_learning_validation_curves.ipynb)**<br>More data or another model? Two charts that tell you what to do next. |
| <a href="model_evaluation/04_feature_scaling.ipynb"><img src="images/04_feature_scaling.png" width="320" alt="The same wines before scaling, squeezed into a vertical line, and after scaling, in three groups"></a> | **[Feature scaling](model_evaluation/04_feature_scaling.ipynb)**<br>What your model really sees when one column has big numbers and another has small ones. |
| <a href="model_evaluation/05_pipelines_mixed_columns.ipynb"><img src="images/05_pipelines_mixed_columns.png" width="320" alt="A pipeline drawn as boxes: numbers and categories follow different paths and meet in the model"></a> | **[Pipelines with mixed columns](model_evaluation/05_pipelines_mixed_columns.ipynb)**<br>Numbers, words and missing values in one object, and a trap that finds patterns in pure noise. |
| <a href="model_evaluation/06_hyperparameter_search.ipynb"><img src="images/06_hyperparameter_search.png" width="320" alt="A map of accuracies for two settings, with a large dark area of good values and the best one marked"></a> | **[Hyperparameter search](model_evaluation/06_hyperparameter_search.ipynb)**<br>Find the best settings automatically, on a map, and measure the result without fooling yourself. |
| <a href="model_evaluation/07_probability_calibration.ipynb"><img src="images/07_probability_calibration.png" width="320" alt="Predicted probability against reality for three models: one on the line, one too sure and one too shy"></a> | **[Probability calibration](model_evaluation/07_probability_calibration.ipynb)**<br>When a model says 70%, does it happen 70% of the time? How to check it, and how to correct it. |
| <a href="model_evaluation/08_explaining_a_model.ipynb"><img src="images/08_explaining_a_model.png" width="320" alt="Three charts of how the prediction rises with triglycerides, body mass index and blood pressure, one thin line per patient"></a> | **[Explaining a model](model_evaluation/08_explaining_a_model.ipynb)**<br>Which features does the model use, and how? And why the answer is about the model, not the world. |
| <a href="model_evaluation/09_uneven_classes.ipynb"><img src="images/09_uneven_classes.png" width="320" alt="Thousands of normal payments and a few frauds, with the borders of a plain model and of a balanced one"></a> | **[Very uneven classes](model_evaluation/09_uneven_classes.ipynb)**<br>One payment in a hundred is a fraud. Why 99% accuracy can be useless, and how to catch the rare cases. |
| <a href="model_evaluation/10_choosing_features.ipynb"><img src="images/10_choosing_features.png" width="320" alt="The scores of 53 columns, where only the 13 real ones stand out, and the accuracy falling when the others are added"></a> | **[Choosing features](model_evaluation/10_choosing_features.ipynb)**<br>Forty useless columns confuse a model. Find the good ones, and see when the simple method fails. |
| <a href="unsupervised_learning/01_k_means.ipynb"><img src="images/01_k_means.png" width="320" alt="Four centres leave one corner and travel until each one is in the middle of a group"></a> | **[K-means](unsupervised_learning/01_k_means.ipynb)**<br>Watch the centres move until they find the groups, and learn how many groups to ask for. |
| <a href="unsupervised_learning/02_hierarchical_clustering.ipynb"><img src="images/02_hierarchical_clustering.png" width="320" alt="The family tree of 150 flowers, cut into three branches, beside the three groups on a map"></a> | **[Hierarchical clustering](unsupervised_learning/02_hierarchical_clustering.ipynb)**<br>A family tree of the data. Cut it where you want to get more or fewer groups. |
| <a href="unsupervised_learning/03_dbscan_hdbscan.ipynb"><img src="images/03_dbscan_hdbscan.png" width="320" alt="K-means cuts the two moons in half, and DBSCAN follows both shapes and leaves the noise out"></a> | **[DBSCAN and HDBSCAN](unsupervised_learning/03_dbscan_hdbscan.ipynb)**<br>Groups with any shape, found by looking for crowds. The points that fit nowhere are marked as noise. |
| <a href="unsupervised_learning/04_gaussian_mixtures.ipynb"><img src="images/04_gaussian_mixtures.png" width="320" alt="K-means cuts a long diagonal cloud, and a Gaussian mixture covers each cloud with its own oval"></a> | **[Gaussian mixtures](unsupervised_learning/04_gaussian_mixtures.ipynb)**<br>Oval clouds instead of round groups, with a probability for each point. |
| <a href="unsupervised_learning/05_pca.ipynb"><img src="images/05_pca.png" width="320" alt="Ten handwritten digits rebuilt from 2, 10 and 30 numbers, each row sharper than the one before"></a> | **[Principal component analysis](unsupervised_learning/05_pca.ipynb)**<br>Digits rebuilt from a few numbers, a map of all of them, and a trick to clean noisy images. |
| <a href="unsupervised_learning/06_t_sne.ipynb"><img src="images/06_t_sne.png" width="320" alt="The same digits on two maps: mixed with PCA, and separated into islands with t-SNE"></a> | **[t-SNE](unsupervised_learning/06_t_sne.ipynb)**<br>Ten digits that separate into islands, and three things that these maps do not tell you. |
| <a href="unsupervised_learning/07_anomaly_detection.ipynb"><img src="images/07_anomaly_detection.png" width="320" alt="Two maps of strangeness: one method ignores the points near a dense group, the other draws a tight ring around it"></a> | **[Anomaly detection](unsupervised_learning/07_anomaly_detection.ipynb)**<br>Find the points that look like no other, with two methods that do not always agree. |
| <a href="unsupervised_learning/08_colour_compression.ipynb"><img src="images/08_colour_compression.png" width="320" alt="The same photo of a flower with all its colours and with 4, 16 and 64"></a> | **[Image colour compression](unsupervised_learning/08_colour_compression.ipynb)**<br>A photo painted again with only a few colours, chosen by K-means. Photo by vultilion, CC BY 2.0. |
| <a href="semisupervised_learning/01_label_spreading.ipynb"><img src="images/01_label_spreading.png" width="320" alt="Two known labels travel around two circles, step by step, until every point has one"></a> | **[Label spreading](semisupervised_learning/01_label_spreading.ipynb)**<br>Two known labels are enough for 300 points, because each one passes to its neighbours. |
| <a href="semisupervised_learning/02_learning_from_few_labels.ipynb"><img src="images/02_learning_from_few_labels.png" width="320" alt="A map of handwritten digits, first with 20 labels and then with a colour for every image"></a> | **[Learning from few labels](semisupervised_learning/02_learning_from_few_labels.ipynb)**<br>Recognise handwritten digits when somebody has labelled only 20 images. |
| <a href="complete_project/01_customer_churn.ipynb"><img src="images/01_customer_churn.png" width="320" alt="The probability of leaving for each customer, and the money saved with each limit, highest at 0.2"></a> | **[A complete project: which customers will leave?](complete_project/01_customer_churn.ipynb)**<br>From a raw table to a saved model that makes predictions and saves money. |

## Quick start

**In the browser:** [run the notebooks in Google Colab](COLAB.md), without installing anything.

**On your computer:** you need Python 3.12 or newer.

```bash
git clone https://github.com/jlopezestrada/sklearn-basics.git
cd sklearn-basics
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Then open any notebook in the category folders and run it from top to bottom.

Each notebook ends with three exercises and a link to the answers. Two examples read a table from the folder [`data/`](data/README.md), where you can see its source and its licence.

## Categories

### 1. Supervised Learning
This category includes algorithms where the model is trained on a labeled dataset, which means that each training sample is paired with the output it should predict. Examples include regression and classification algorithms. Start with the [introduction to supervised learning](supervised_learning/README.md). Directory: `supervised_learning/`
- [Linear regression on synthetic data](supervised_learning/01_linear_regression_basic_example.ipynb)
- [Linear regression on California housing prices](supervised_learning/01_linear_regression_ch_example.ipynb) (downloads the data the first time)
- [Polynomial regression and overfitting](supervised_learning/02_polynomial_regression.ipynb)
- [Ridge, Lasso and Elastic Net](supervised_learning/03_ridge_lasso_elastic_net.ipynb)
- [Logistic regression](supervised_learning/04_logistic_regression.ipynb)
- [K-nearest neighbours](supervised_learning/05_nearest_neighbours.ipynb)
- [Support vector machines](supervised_learning/06_support_vector_machines.ipynb)
- [Decision trees](supervised_learning/07_decision_trees.ipynb)
- [Random forests](supervised_learning/08_random_forests.ipynb)
- [Gradient boosting](supervised_learning/09_gradient_boosting.ipynb)
- [Naive Bayes](supervised_learning/10_naive_bayes.ipynb)
- [Neural networks](supervised_learning/11_neural_networks.ipynb)
- [Which classifier should I use?](supervised_learning/12_classifier_comparison.ipynb)
- [Classifying text](supervised_learning/13_classifying_text.ipynb) (downloads the data the first time)
- [Predicting over time](supervised_learning/14_predicting_over_time.ipynb)

### 2. Unsupervised Learning
Unsupervised learning algorithms are used when the training data is not labeled, and the system tries to learn the patterns and the structure from the data without any explicit instructions. Start with the [introduction to unsupervised learning](unsupervised_learning/README.md). Directory: `unsupervised_learning/`
- [K-means](unsupervised_learning/01_k_means.ipynb)
- [Hierarchical clustering](unsupervised_learning/02_hierarchical_clustering.ipynb)
- [DBSCAN and HDBSCAN](unsupervised_learning/03_dbscan_hdbscan.ipynb)
- [Gaussian mixtures](unsupervised_learning/04_gaussian_mixtures.ipynb)
- [Principal component analysis](unsupervised_learning/05_pca.ipynb)
- [t-SNE](unsupervised_learning/06_t_sne.ipynb)
- [Anomaly detection](unsupervised_learning/07_anomaly_detection.ipynb)
- [Image colour compression](unsupervised_learning/08_colour_compression.ipynb)

### 3. Semi-Supervised Learning
Semi-supervised learning falls between supervised learning and unsupervised learning. In semi-supervised learning, the algorithm is trained on a small amount of labeled data supplemented by a large amount of unlabeled data. Start with the [introduction to semi-supervised learning](semisupervised_learning/README.md). Directory: `semisupervised_learning/`
- [Label spreading](semisupervised_learning/01_label_spreading.ipynb)
- [Learning from few labels](semisupervised_learning/02_learning_from_few_labels.ipynb)

### 4. Model Evaluation and Pipelines
Training a model is only half of the work. This category covers how to measure whether a model is good, how to compare and tune models fairly, and how to chain the preparation of the data and the model into a single pipeline. Start with the [introduction to model evaluation](model_evaluation/README.md). Directory: `model_evaluation/`
- [Cross-validation](model_evaluation/01_cross_validation.ipynb)
- [Classification metrics](model_evaluation/02_classification_metrics.ipynb)
- [Learning and validation curves](model_evaluation/03_learning_validation_curves.ipynb)
- [Feature scaling](model_evaluation/04_feature_scaling.ipynb)
- [Pipelines with mixed columns](model_evaluation/05_pipelines_mixed_columns.ipynb)
- [Hyperparameter search](model_evaluation/06_hyperparameter_search.ipynb)
- [Probability calibration](model_evaluation/07_probability_calibration.ipynb)
- [Explaining a model](model_evaluation/08_explaining_a_model.ipynb)
- [Very uneven classes](model_evaluation/09_uneven_classes.ipynb)
- [Choosing features](model_evaluation/10_choosing_features.ipynb)

### 5. Complete Project
One realistic problem from start to finish: decide what a good result is, clean a raw table, compare models, turn a probability into a decision, and save the model to use it in another program. Start with the [introduction to the project](complete_project/README.md). Directory: `complete_project/`
- [A complete project: which customers will leave?](complete_project/01_customer_churn.ipynb)

## Contributing

Did you find a mistake, or do you have an idea for an example? Read [how to contribute](CONTRIBUTING.md). It also explains how each notebook is organised and how the website works.

# License
![GitHub](https://img.shields.io/github/license/jlopezestrada/sklearn-basics)
