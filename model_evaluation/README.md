# Model Evaluation and Pipelines

Training a model takes one line. The difficult part is to know if it is good, to make it better, and to be sure that the result is real. This category is about that part, and it works with any model.

![Five rounds of cross-validation, each one with a different fold as the test, and the score of each round](../images/01_cross_validation.png)

## The questions

Every example answers one question. Follow them in order, or go to the one you have now.

| Question | Example | The tool |
| --- | --- | --- |
| Can I trust this score? | [Cross-validation](01_cross_validation.ipynb) | `cross_val_score` |
| What kind of mistakes does the model make? | [Classification metrics](02_classification_metrics.ipynb) | `ConfusionMatrixDisplay`, `RocCurveDisplay` |
| Do I need more data or another model? | [Learning and validation curves](03_learning_validation_curves.ipynb) | `learning_curve`, `validation_curve` |
| Do my columns need the same scale? | [Feature scaling](04_feature_scaling.ipynb) | `StandardScaler` |
| How do I prepare numbers, words and gaps together? | [Pipelines with mixed columns](05_pipelines_mixed_columns.ipynb) | `make_pipeline`, `make_column_transformer` |
| Which settings are the best? | [Hyperparameter search](06_hyperparameter_search.ipynb) | `GridSearchCV`, `RandomizedSearchCV` |
| When the model says 70%, is it true? | [Probability calibration](07_probability_calibration.ipynb) | `CalibratedClassifierCV` |
| Why does the model say that? | [Explaining a model](08_explaining_a_model.ipynb) | `permutation_importance`, `PartialDependenceDisplay` |
| What if the cases that I look for are very rare? | [Very uneven classes](09_uneven_classes.ipynb) | `class_weight`, `average_precision_score` |
| Which columns should I keep? | [Choosing features](10_choosing_features.ipynb) | `SelectKBest`, `SelectFromModel` |

## A complete recipe

To see these steps with a realistic problem, open the [complete project](../complete_project/01_customer_churn.ipynb).

1. **Keep a test set aside** and do not touch it until the end.
2. **Build a pipeline** with the preparation and the model.
3. **Compare models and settings** with cross-validation, using only the training data.
4. **Test the winner once** with the test set. That is the number to share.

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

## Three mistakes to avoid

- **Testing with the training data.** A model that remembers everything looks perfect. See the full tree in [Learning and validation curves](03_learning_validation_curves.ipynb).
- **Data leakage.** If you scale, fill gaps or choose features before splitting the data, the test is not new any more. With pure noise, this mistake gives 85% accuracy in [Pipelines with mixed columns](05_pipelines_mixed_columns.ipynb).
- **Looking only at the accuracy.** When one class is rare, a useless model can have 99% accuracy. See [Very uneven classes](09_uneven_classes.ipynb).

## Check what you know

Answer the [quiz of this category](QUIZ.md).

## Read more

- [Model selection and evaluation in the scikit-learn user guide](https://scikit-learn.org/stable/model_selection.html)
- [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
