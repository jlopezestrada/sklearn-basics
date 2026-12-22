# Quiz: Supervised Learning

Six questions with one correct answer each. Think about it first, and then open the answer. If you are not sure, the link goes to the example that explains it.

## Question 1

**A model has an accuracy of 1.00 with the training data and 0.72 with the test data. What is happening?**

- **A.** It is a very good model.
- **B.** It has learned the training data by heart.
- **C.** It is too simple.

<details>
<summary>Answer</summary>

**B.** This is overfitting. The model remembers the noise of the training data, and the noise is different in the new data. A model that is too simple is bad with both. See [Polynomial regression and overfitting](02_polynomial_regression.ipynb).

</details>

## Question 2

**You want to predict how many minutes a bus will be late. What kind of problem is it?**

- **A.** Regression.
- **B.** Classification.
- **C.** Clustering.

<details>
<summary>Answer</summary>

**A.** The answer is a number. It would be classification if you only wanted to know "late" or "on time". See [the introduction to this category](README.md).

</details>

## Question 3

**In K-nearest neighbours, what happens when `n_neighbors` is very large?**

- **A.** The border becomes wild, with islands around single points.
- **B.** Nothing, the result is always the same.
- **C.** The border becomes too smooth and the shape of the groups is lost.

<details>
<summary>Answer</summary>

**C.** So many neighbours vote that even the ones that are far away have an opinion. The islands appear with only one neighbour. See [K-nearest neighbours](05_nearest_neighbours.ipynb).

</details>

## Question 4

**What is the difference between a random forest and gradient boosting?**

- **A.** In a forest the trees work separately and vote. In boosting, each tree corrects the errors of the ones before.
- **B.** A forest is for numbers and boosting is for categories.
- **C.** There is no difference, they are two names for the same model.

<details>
<summary>Answer</summary>

**A.** Both use many trees, but for this reason more trees do not hurt a forest, and too many rounds can hurt boosting. See [Random forests](08_random_forests.ipynb) and [Gradient boosting](09_gradient_boosting.ipynb).

</details>

## Question 5

**A model that classifies messages has a surprising accuracy of 0.97. What do you do first?**

- **A.** Celebrate and publish it.
- **B.** Look at the words with the highest weights.
- **C.** Add more words.

<details>
<summary>Answer</summary>

**B.** A score that is too good often has a bad reason. In our example, the model had learned the names of the people who wrote the messages. See [Classifying text](13_classifying_text.ipynb).

</details>

## Question 6

**You have the sales of each day of the last three years, and you want to predict the next month. How do you test the model?**

- **A.** Mix all the days and keep 20% of them.
- **B.** Test with the same days that you used to train.
- **C.** Train with the older days and test with the most recent ones.

<details>
<summary>Answer</summary>

**C.** The test must look like real life, and in real life we don't know the days after. If you mix the days, the score looks much better than it is. See [Predicting over time](14_predicting_over_time.ipynb).

</details>
