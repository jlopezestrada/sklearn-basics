# Quiz: Semi-Supervised Learning

Five questions with one correct answer each. Think about it first, and then open the answer. If you are not sure, the link goes to the example that explains it.

## Question 1

**When is semi-supervised learning useful?**

- **A.** When we have a lot of data, but we know the answer for only a few rows.
- **B.** When we have very few rows.
- **C.** When we know all the answers.

<details>
<summary>Answer</summary>

**A.** Data is often cheap and answers are expensive, because a person has to look at each row. See [the introduction to this category](README.md).

</details>

## Question 2

**How do you tell scikit-learn that you don't know the label of a row?**

- **A.** With an empty text.
- **B.** With the number -1.
- **C.** You must delete the row.

<details>
<summary>Answer</summary>

**B.** If you delete the row, the model cannot use its position, and that is exactly the information that we want. See [Label spreading](01_label_spreading.ipynb).

</details>

## Question 3

**Why can rows without a label help?**

- **A.** Because the model invents new rows with them.
- **B.** They never help.
- **C.** Because they show the shape of the data, and close points usually have the same label.

<details>
<summary>Answer</summary>

**C.** If this is not true in your data, they can also make the model worse. See [the introduction to this category](README.md).

</details>

## Question 4

**You can pay a person to label only 20 images. Which ones do you choose?**

- **A.** The first 20.
- **B.** Twenty typical and different images, for example one for each group of K-means.
- **C.** The 20 strangest images.

<details>
<summary>Answer</summary>

**B.** Each label should speak for many images. The strange ones represent only themselves. See [Learning from few labels](02_learning_from_few_labels.ipynb).

</details>

## Question 5

**What must you always compare your semi-supervised model with?**

- **A.** A simple model that uses only the rows with a label.
- **B.** A neural network.
- **C.** Nothing, because there are no answers.

<details>
<summary>Answer</summary>

**A.** If the simple model is as good, the rest of the work is not worth it. See [Learning from few labels](02_learning_from_few_labels.ipynb).

</details>
