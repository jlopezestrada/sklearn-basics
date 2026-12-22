# Complete Project

The other categories explain one idea in each example. Here you will see how they work together, from a raw table to a model that another program can use.

![On the left, the probability of leaving for each customer. On the right, the money saved with each limit, with the highest point at 0.2](../images/01_customer_churn.png)

*The same model saves much more money with a better limit. From [Which customers will leave?](01_customer_churn.ipynb)*

## The steps of a project

```mermaid
flowchart LR
    A[The problem] --> B[The raw data]
    B --> C[A test set for the end]
    C --> D[A first look]
    D --> E[Compare models]
    E --> F[From a probability to a decision]
    F --> G[The final test]
    G --> H[Save and use the model]
    H -->|The world changes| B
```

Most of the work happens before and after the model. These are the steps that people forget the most:

- **Decide what a good result is before opening the data.** It is seldom the accuracy. In the example, it is money.
- **Keep the test set in a drawer** until all the decisions are made, and open it only once.
- **Prefer the simplest model** when the scores are almost equal.
- **Save the preparation together with the model**, in one pipeline. If they travel separately, one day they will not match.
- **Check it again after some months.** Data changes, and models get old.

## The example

| Example | What you will learn |
| --- | --- |
| [Which customers will leave?](01_customer_churn.ipynb) | Clean a real-looking table, compare three models, choose a limit that saves money, and save the model |

## Where each step is explained

| Step | Example |
| --- | --- |
| Prepare numbers and words | [Pipelines with mixed columns](../model_evaluation/05_pipelines_mixed_columns.ipynb) |
| Compare models | [Cross-validation](../model_evaluation/01_cross_validation.ipynb) |
| Find the best settings | [Hyperparameter search](../model_evaluation/06_hyperparameter_search.ipynb) |
| Trust the probabilities | [Probability calibration](../model_evaluation/07_probability_calibration.ipynb) |
| Choose a limit | [Classification metrics](../model_evaluation/02_classification_metrics.ipynb) |
| Explain the result | [Explaining a model](../model_evaluation/08_explaining_a_model.ipynb) |

## Read more

- [Saving a model, in the scikit-learn user guide](https://scikit-learn.org/stable/model_persistence.html)
- [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
