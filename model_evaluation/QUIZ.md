# Quiz: Model Evaluation and Pipelines

Six questions with one correct answer each. Think about it first, and then open the answer. If you are not sure, the link goes to the example that explains it.

## Question 1

**One test gives 0.81 to a model and 0.79 to another one. Is the first model better?**

- **A.** Yes, 0.81 is more than 0.79.
- **B.** No, the second one is better.
- **C.** We cannot say it. It can be luck.

<details>
<summary>Answer</summary>

**C.** Another test could give the opposite result. Cross-validation repeats the test several times and shows how much the score moves. See [Cross-validation](01_cross_validation.ipynb).

</details>

## Question 2

**Only 1% of the payments are frauds, and a model has 99% accuracy. What do we know about it?**

- **A.** Almost nothing. A model that always says "normal" has the same accuracy.
- **B.** It is an excellent model.
- **C.** It finds 99% of the frauds.

<details>
<summary>Answer</summary>

**A.** Look at how many frauds it catches (recall) and how many of its alarms are true (precision). See [Very uneven classes](09_uneven_classes.ipynb).

</details>

## Question 3

**When do you fill the gaps and scale the columns?**

- **A.** Before anything else, with all the data.
- **B.** Inside a pipeline, so that each fold learns only from its training data.
- **C.** After training the model.

<details>
<summary>Answer</summary>

**B.** If the preparation sees the test data, the test is not new any more. This is called data leakage. See [Pipelines with mixed columns](05_pipelines_mixed_columns.ipynb).

</details>

## Question 4

**The training score and the validation score are both low, and almost equal. What do you try?**

- **A.** Get much more data of the same kind.
- **B.** A more flexible model, or better features.
- **C.** A stronger penalty.

<details>
<summary>Answer</summary>

**B.** The model is too simple, so more examples would not help it. More data helps when there is a big gap between the two scores. See [Learning and validation curves](03_learning_validation_curves.ipynb).

</details>

## Question 5

**A model gives a probability of 80% to 100 patients, and 50 of them are really ill. What is the problem?**

- **A.** There is no problem.
- **B.** The accuracy is too high.
- **C.** The probabilities are not honest, and we need to calibrate them.

<details>
<summary>Answer</summary>

**C.** If the model were calibrated, about 80 would be ill. See [Probability calibration](07_probability_calibration.ipynb).

</details>

## Question 6

**Why do we open the test set only once, at the end?**

- **A.** Because each time that we use it to decide something, its score becomes a bit less honest.
- **B.** Because it is slow.
- **C.** Because scikit-learn does not allow it twice.

<details>
<summary>Answer</summary>

**A.** If we try fifty models and keep the best one with the test, we are choosing the luckiest one. See [Hyperparameter search](06_hyperparameter_search.ipynb) and the [complete project](../complete_project/01_customer_churn.ipynb).

</details>
