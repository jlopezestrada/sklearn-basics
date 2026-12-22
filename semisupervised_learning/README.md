# Semi-Supervised Learning

In [supervised learning](../supervised_learning/README.md) every row has the right answer. In [unsupervised learning](../unsupervised_learning/README.md) no row has it. Semi-supervised learning is in the middle: we have a lot of data, but we know the answer for only a few rows.

This is very common, because data is often cheap and answers are expensive. A hospital has thousands of images, but a doctor has to look at each one to say what it shows.

![Two known labels travel around two circles until every point has one](../images/01_label_spreading.png)

*Two known labels are enough for 300 points. From [Label spreading](01_label_spreading.ipynb).*

## Why can data without answers help?

It does not tell us the answer, but it shows the shape of the data. If two points are in the same crowd, they probably have the same label. When this is true, one label can be enough for the whole crowd. When it is not true, the data without answers can make the model **worse**.

## The examples

| Example | The idea in one sentence |
| --- | --- |
| [Label spreading](01_label_spreading.ipynb) | Each known label passes to its neighbours, step by step. |
| [Learning from few labels](02_learning_from_few_labels.ipynb) | Recognise handwritten digits with only 20 labels, and choose which images to label. |

## The methods in scikit-learn

| Method | How it works | Good for | Be careful with |
| --- | --- | --- | --- |
| `LabelPropagation` | The labels pass from neighbour to neighbour, and the known ones never change. | Labels that you trust | One wrong label convinces its neighbours |
| `LabelSpreading` | The same idea, but a known label can change if its neighbours do not agree. | Labels with some mistakes | You choose the neighbours and how much to trust the labels |
| `SelfTrainingClassifier` | A classifier labels the rows where it is very sure, and learns again with them. | Using a classifier that you already have | If it is sure and wrong, it learns its own mistakes |

## Advice

1. **Mark the unknown labels with -1.** This is how scikit-learn knows that a label is missing.
2. **Always compare with a simple model** that uses only the rows with an answer. If the difference is small, the simple model is better.
3. **Keep some rows with an answer for the test**, and do not use them for anything else. See [Cross-validation](../model_evaluation/01_cross_validation.ipynb).
4. **Choose what you label.** Twenty different and typical rows can teach more than twenty rows chosen at random.
5. **Scale your features** when they have different units, because these methods measure distances. See [Feature scaling](../model_evaluation/04_feature_scaling.ipynb).

## In code

```python
import numpy as np
from sklearn.datasets import load_iris
from sklearn.semi_supervised import LabelSpreading

X, y = load_iris(return_X_y=True)
labels = np.full(len(y), -1)  # -1 means that we do not know the label
known = [0, 25, 50, 75, 100, 125]  # two flowers of each species
labels[known] = y[known]

model = LabelSpreading(kernel="knn", n_neighbors=10).fit(X, labels)
print(f"{(model.transduction_ == y).mean():.2f}")
```

## Check what you know

Answer the [quiz of this category](QUIZ.md).

## Read more

- [Semi-supervised learning in the scikit-learn user guide](https://scikit-learn.org/stable/modules/semi_supervised.html)
