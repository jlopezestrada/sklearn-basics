# Contributing

Thank you for your interest! You can help in many ways, and small ones count too.

- **Something is wrong or hard to understand?** [Open an issue](https://github.com/jlopezestrada/sklearn-basics/issues/new). Say which notebook it is and what confused you. You can write in English or in Spanish.
- **You want to correct something?** Open a pull request.
- **You have an idea for a new example?** Open an issue first, so that we can agree on it before you write it.

## Prepare your computer

You need Python 3.12 or newer. Make your own copy of the repository with the **Fork** button, and then:

```bash
git clone https://github.com/YOUR-USER/sklearn-basics.git
cd sklearn-basics
pip install -r requirements-dev.txt
jupyter lab
```

## How each notebook is organised

[Linear regression on synthetic data](supervised_learning/01_linear_regression_basic_example.ipynb) is the model for new notebooks:

1. The idea in a few sentences, and what you will see
2. The data
3. The model
4. The result, in one main picture
5. How good it is
6. What happens when you change the main setting
7. Three exercises to try yourself

Some rules keep the notebooks similar:

- **Simple English and short sentences.** Many readers are not native speakers.
- **One idea in each notebook.** If you need a second idea, write a second notebook.
- **Pictures first.** Use the shared style, `plt.style.use("../style.mplstyle")`. Do not use only colour to tell groups apart.
- **The same result every time.** Give a `random_state` to everything random.
- **Data that everybody can get.** Use the datasets of scikit-learn, create the data, or add a small file to [`data/`](data/README.md) with its source and its licence.
- **Text and results agree.** If the text says a number, the reader can find it in a result or in a chart.

## Add an example

- [ ] The notebook, in the folder of its category, saved with its results
- [ ] Its answers in `solutions/`, in a notebook with the same name
- [ ] Its main chart in `images/`
- [ ] A row in the gallery and a line in the list of categories of the [README](README.md)
- [ ] A line in the README of its category, and its place in the [learning path](LEARNING_PATH.md)
- [ ] If it is a new model, a place for it in [Which model should I use?](WHICH_MODEL.md)

## The Spanish edition

The folder `es/` has the same files with the same names. In the notebooks the code is the same, and only the texts and the comments change. If you don't speak Spanish, change only the English files, and say so in your pull request. Somebody can translate them later. This program tells what is missing or out of date:

```bash
python es/check.py
```

After you translate a file, write it down like this:

```bash
python es/check.py --done supervised_learning/01_linear_regression_basic_example.ipynb
```

## Before you open a pull request

Check the code, and run your notebook from top to bottom:

```bash
ruff check .
ruff format .
jupyter nbconvert --to notebook --execute --inplace path/to/notebook.ipynb
```

The workflow **Notebooks** runs all the English notebooks on Python 3.12 and 3.14, and checks that the Spanish ones have the same code. It does not start by itself, to save minutes of GitHub Actions. The owner of the repository starts it in the **Actions** tab with **Run workflow**.

## The website

The folder `website/` turns the notebooks, the READMEs and the gallery into [the website](https://jlopezestrada.github.io/sklearn-basics/), in both languages. It shows the charts saved in the notebooks, so it does not run them. To see it on your computer, with Python 3.13 or newer:

```bash
pip install -r website/requirements.txt
python website/build.py
```

Then open `website/_build/html/index.html`. The Spanish version is in `website/_build/html/es/index.html`. The build stops if an example has no row in the gallery or no solutions, or if a link between two pages is broken.

The page with sliders cannot train models. For this reason, `python website/sliders.py` trains them before and saves the results in `website/_static/sliders-data.js`. Run it again only if you change a slider. The texts of the sliders are in `website/_static/sliders-text.js`.

The website changes only when the owner starts the workflow **Website** in the **Actions** tab.
