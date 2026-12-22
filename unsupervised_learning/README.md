# Unsupervised Learning

In unsupervised learning, the data has no answers. Nobody tells the model which flowers are of the same species or which payments are strange. The model looks for the structure by itself, and we have to decide if what it finds is useful.

![Four centres leave one corner and travel until each one is in the middle of a group](../images/01_k_means.png)

*K-means looking for four groups, step by step. From [K-means](01_k_means.ipynb).*

## Three kinds of problems

- **Clustering**: which points belong together? For example, groups of clients who buy similar things.
- **Dimensionality reduction**: how can I describe or draw data with many columns using only a few?
- **Anomaly detection**: which points look like no other?

## The examples

| Example | The idea in one sentence | Good for | Be careful with |
| --- | --- | --- | --- |
| [K-means](01_k_means.ipynb) | Move some centres until each one is in the middle of its points. | Round groups, big datasets | You choose the number of groups, and it always gives an answer |
| [Hierarchical clustering](02_hierarchical_clustering.ipynb) | Join the closest groups again and again to build a family tree. | Seeing groups inside groups | Slow with many rows |
| [DBSCAN and HDBSCAN](03_dbscan_hdbscan.ipynb) | A group is a crowd separated by empty space. | Any shape, data with noise | DBSCAN needs a good radius |
| [Gaussian mixtures](04_gaussian_mixtures.ipynb) | Cover the data with oval clouds. | Stretched groups, probabilities | You choose the number of groups |
| [Principal component analysis](05_pca.ipynb) | Keep the few directions with the most spread. | Compressing, cleaning, preparing data | Only finds straight directions |
| [t-SNE](06_t_sne.ipynb) | Neighbours in the data must be neighbours on the map. | Drawing data with many columns | Distances and sizes on the map mean little |
| [Anomaly detection](07_anomaly_detection.ipynb) | Learn what is normal and point at the rest. | Fraud, faults, typing mistakes | You decide where strange begins |
| [Image colour compression](08_colour_compression.ipynb) | Paint a photo with the centres of K-means. | A real use of clustering | |

## Which clustering should I use?

```mermaid
flowchart TD
    A[Do you know how many groups there are?] -->|Yes| B[Are they more or less round?]
    A -->|No| C[Is there noise, or are the shapes strange?]
    B -->|Yes| D[K-means]
    B -->|No, they are stretched| E[Gaussian mixtures]
    C -->|Yes| F[HDBSCAN]
    C -->|No| G[Hierarchical clustering, and look at the tree]
```

## How do I know if it is good?

There are no right answers to compare with, so there is no accuracy. Three things help:

1. **Scores without answers.** The silhouette (in [K-means](01_k_means.ipynb)) and the BIC (in [Gaussian mixtures](04_gaussian_mixtures.ipynb)) compare different numbers of groups.
2. **Stability.** Change the random seed or remove some rows. Real groups do not disappear.
3. **Meaning.** Look at some members of each group. If you can give the group a name, it is probably useful.

Most of these methods measure distances, so [scale your features](../model_evaluation/04_feature_scaling.ipynb) first when they have different units.

## In code

The methods have the same names as in supervised learning, but there is no `y`:

```python
from sklearn.cluster import KMeans
from sklearn.datasets import load_iris
from sklearn.decomposition import PCA

X = load_iris().data

groups = KMeans(n_clusters=3, n_init=10, random_state=0).fit_predict(X)
map_2d = PCA(n_components=2).fit_transform(X)
print(groups[:5], map_2d.shape)
```

## Check what you know

Answer the [quiz of this category](QUIZ.md).

## Read more

- [Unsupervised learning in the scikit-learn user guide](https://scikit-learn.org/stable/unsupervised_learning.html)
- [Comparing different clustering algorithms on toy datasets](https://scikit-learn.org/stable/auto_examples/cluster/plot_cluster_comparison.html)
