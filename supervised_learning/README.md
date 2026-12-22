# Supervised Learning

In supervised learning, the model learns from examples that already have the right answer. We show it many flowers with the name of their species, or many houses with their price. Then we ask it about a flower or a house it has never seen.

![Eight classifiers on three problems. Each one draws a different border between the same points](../images/12_classifier_comparison.png)

*Eight models, the same data, and eight different ways to separate it. The picture comes from [Which classifier should I use?](12_classifier_comparison.ipynb)*

## The basic words

| Word | Meaning | Example |
| --- | --- | --- |
| **Features** (`X`) | What we know about each case. One column per feature. | Length and width of a petal |
| **Target** (`y`) | What we want to predict. | The species of the flower |
| **Training data** | The examples that the model learns from. | 70% of the flowers |
| **Test data** | Examples that we keep aside to check the model. It never sees them during the training. | The other 30% |

## Two kinds of problems

- **Regression**: the target is a number, such as a price or a temperature.
- **Classification**: the target is a category, such as a species or a digit from 0 to 9.

Many models can do both. For example, there is a `RandomForestRegressor` and a `RandomForestClassifier`.

## The steps are always the same

```mermaid
flowchart LR
    A[Data with answers] --> B[Training data]
    A --> C[Test data]
    B --> D["model.fit(X_train, y_train)"]
    D --> E["model.predict(X_test)"]
    C --> E
    E --> F[Compare with the real answers]
```

In scikit-learn, every model has the same methods, so this code works with any of them:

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

To try another model, change only the line that creates it.

## The big enemy: overfitting

A model can fail in two ways:

- **Underfitting**: it is too simple and misses the pattern. It is bad on the training data and on the test data.
- **Overfitting**: it is too flexible and learns the noise by heart. It is excellent on the training data and bad on the test data.

Almost every model has a setting that controls this balance, and each notebook shows what happens when you move it. [Polynomial regression](02_polynomial_regression.ipynb) is the best place to see it for the first time.

![Three curves fitted to the same points: a straight line, a smooth wave and a wild curve](../images/02_polynomial_regression.png)

## The models

Follow the notebooks in order, or jump to the one you need.

| Model | The idea in one sentence | Good for | Be careful with | Main setting |
| --- | --- | --- | --- | --- |
| [Linear regression](01_linear_regression_basic_example.ipynb) | Find the line closest to the points. | A first model for any number | Relations that are not straight | |
| [Polynomial regression](02_polynomial_regression.ipynb) | Let the line bend. | Smooth curves with few features | High degrees overfit quickly | `degree` |
| [Ridge, Lasso and Elastic Net](03_ridge_lasso_elastic_net.ipynb) | A line with a penalty for big coefficients. | Many features and few rows | Features need the same scale | `alpha` |
| [Logistic regression](04_logistic_regression.ipynb) | Turn a line into a probability. | A first model for any category | Borders that are not straight | `alpha` |
| [K-nearest neighbours](05_nearest_neighbours.ipynb) | Ask the closest examples to vote. | Small datasets with curved borders | Features need the same scale | `n_neighbors` |
| [Support vector machines](06_support_vector_machines.ipynb) | Leave the widest possible street between the classes. | Small and medium datasets | Slow with many rows, needs scaling | `C`, `gamma` |
| [Decision trees](07_decision_trees.ipynb) | Ask a series of yes or no questions. | Explaining each decision | Overfits and changes a lot with the data | `max_depth` |
| [Random forests](08_random_forests.ipynb) | Many different trees vote. | Tables, almost without tuning | Hard to explain | `n_estimators` |
| [Gradient boosting](09_gradient_boosting.ipynb) | Each tree corrects the errors of the previous ones. | The best accuracy in tables | Too many rounds overfit | `learning_rate`, rounds |
| [Naive Bayes](10_naive_bayes.ipynb) | Which class makes these values most likely? | Very fast answers, text | Related features, extreme probabilities | `var_smoothing` |
| [Neural networks](11_neural_networks.ipynb) | Layers of small units that learn together. | Images, sound and text | Needs scaling, more data and more tuning | `hidden_layer_sizes`, `learning_rate_init` |

There is also a [linear regression with real data](01_linear_regression_ch_example.ipynb), the prices of houses in California.

Two examples use the same models with a special kind of data:

- [Classifying text](13_classifying_text.ipynb): how to turn words into columns.
- [Predicting over time](14_predicting_over_time.ipynb): how to use the past to predict the future, without cheating.

Not sure where to start? [Which classifier should I use?](12_classifier_comparison.ipynb) compares eight of them and ends with a short guide.

## Check what you know

Answer the [quiz of this category](QUIZ.md).

## Read more

- [Supervised learning in the scikit-learn user guide](https://scikit-learn.org/stable/supervised_learning.html)
- [Choosing the right estimator, a map by scikit-learn](https://scikit-learn.org/stable/machine_learning_map.html)
