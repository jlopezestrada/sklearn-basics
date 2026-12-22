# Run the notebooks in Google Colab

[Google Colab](https://colab.research.google.com) runs notebooks in the browser, so you do not need to install Python. It is free, and you only need a Google account.

## 1. Open a notebook

1. Go to [colab.research.google.com](https://colab.research.google.com) and sign in.
2. Choose **File**, then **Open notebook**, and then the **GitHub** tab.
3. Write `jlopezestrada/sklearn-basics` and press Enter.
4. Choose a notebook from the list.

There is also a shorter way. Open the notebook on GitHub and change the start of its address:

| | Address |
| --- | --- |
| On GitHub | `https://github.com/jlopezestrada/sklearn-basics/blob/main/...` |
| In Colab | `https://colab.research.google.com/github/jlopezestrada/sklearn-basics/blob/main/...` |

## 2. Prepare it

Colab opens only the notebook, without the other files of this repository, and its version of scikit-learn can be older than ours. Press **+ Code** to add a cell, move it to the top of the notebook, and copy this into it:

```text
!git clone --depth 1 https://github.com/jlopezestrada/sklearn-basics.git
%cd sklearn-basics/supervised_learning
%pip install -q scikit-learn==1.10.0
```

Run it before any other cell. It takes less than a minute, and you can ignore its notes about updating or restarting. The first line downloads the repository, the second one enters a folder where the notebook can find the style of the charts, and the third one installs our version of scikit-learn.

This cell works for the examples of **all** the categories. For a notebook with solutions, write `%cd sklearn-basics/supervised_learning/solutions` in the second line.

## 3. Run it

Choose **Runtime** and then **Run all**. After that, change the code as you like and run each cell again with Shift + Enter.

## Good to know

- **Your changes are not saved in this repository.** To keep them, choose **File** and then **Save a copy in Drive**.
- **Colab forgets.** If you close the page for some time, you need to run all the cells again, also the first one.
- **If something fails**, choose **Runtime** and then **Restart session**, and run all the cells again, starting with the first one. This time it says that the folder `sklearn-basics` already exists, and that is fine.
