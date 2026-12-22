# Quiz: Unsupervised Learning

Six questions with one correct answer each. Think about it first, and then open the answer. If you are not sure, the link goes to the example that explains it.

## Question 1

**What is the difference between unsupervised and supervised learning?**

- **A.** It is faster.
- **B.** There are no right answers in the data.
- **C.** It only works with images.

<details>
<summary>Answer</summary>

**B.** Nobody tells the model what to look for. It finds a structure, and we decide if it is useful. See [the introduction to this category](README.md).

</details>

## Question 2

**You ask K-means for five groups, but the data has only three. What does it do?**

- **A.** It gives five groups anyway.
- **B.** It stops with an error.
- **C.** It finds the three groups and leaves two empty.

<details>
<summary>Answer</summary>

**A.** K-means always obeys, so some real group will be cut in pieces. The silhouette helps you to choose the number of groups. See [K-means](01_k_means.ipynb).

</details>

## Question 3

**Your groups have the shape of two moons, and there are some lonely points. What do you try?**

- **A.** K-means with two groups.
- **B.** A Gaussian mixture.
- **C.** DBSCAN or HDBSCAN.

<details>
<summary>Answer</summary>

**C.** They follow any shape and mark the lonely points as noise. The other two look for round or oval groups. See [DBSCAN and HDBSCAN](03_dbscan_hdbscan.ipynb).

</details>

## Question 4

**On a t-SNE map, two groups are very far from each other. What does it mean?**

- **A.** Very little. Only the close neighbours are reliable.
- **B.** They are the two most different groups.
- **C.** One of them is an error.

<details>
<summary>Answer</summary>

**A.** t-SNE tries to keep the neighbours together, but the distances between groups and their sizes can change from one run to another. See [t-SNE](06_t_sne.ipynb).

</details>

## Question 5

**What does principal component analysis do?**

- **A.** It removes the columns with the most errors.
- **B.** It creates a few new columns that keep as much of the spread as possible.
- **C.** It finds groups.

<details>
<summary>Answer</summary>

**B.** Each new column is a mixture of the original ones. With a few of them we can draw, compress or clean the data. See [Principal component analysis](05_pca.ipynb).

</details>

## Question 6

**Why do we usually scale the columns before clustering?**

- **A.** Because the models only accept numbers between 0 and 1.
- **B.** Because it makes the charts prettier.
- **C.** Because the column with the biggest numbers would decide everything.

<details>
<summary>Answer</summary>

**C.** Most of these methods measure distances. If one column goes from 0 to 1000 and another from 0 to 1, only the first one counts. See [Feature scaling](../model_evaluation/04_feature_scaling.ipynb).

</details>
