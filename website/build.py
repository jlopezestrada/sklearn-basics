"""Build the website from the notebooks, the READMEs and the gallery of the main README.

    pip install -r website/requirements.txt
    python website/build.py

The result is in website/_build/html. Nothing is executed: the pages show the charts that
are saved in the notebooks.
"""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

WEBSITE = Path(__file__).parent.resolve()
REPO = WEBSITE.parent
SOURCE = WEBSITE / "_build" / "source"
HTML = WEBSITE / "_build" / "html"

# The folder of each category and its name in the menu, in the order of the website.
CATEGORIES = {
    "supervised_learning": "Supervised",
    "unsupervised_learning": "Unsupervised",
    "semisupervised_learning": "Semi-supervised",
    "model_evaluation": "Evaluation",
    "complete_project": "Project",
}
PATH = "LEARNING_PATH"
GUIDE = "WHICH_MODEL"
COLAB = "COLAB"
SLIDERS = "sliders"
QUIZ = "QUIZ"

# The page with the list of solutions of each category.
SOLUTIONS = """# Solutions

Each example ends with three exercises. Here are the answers, with the code and its results.

```{toctree}
:maxdepth: 1

"""

# One row of the gallery in the main README.
GALLERY_ROW = re.compile(
    r'^\| <a href="(?P<path>[^"]+)\.ipynb"><img src="(?P<image>[^"]+)"[^>]* alt="(?P<alt>[^"]*)"></a>'
    r" \| \*\*\[(?P<title>[^\]]+)\]\([^)]+\)\*\*<br>(?P<caption>.*) \|$",
    re.MULTILINE,
)


def copy_page(origin, target):
    """Copy a page. The README of a folder becomes its index, so its links change too."""
    text = origin.read_text(encoding="utf-8")
    target.write_text(text.replace("README.md)", "index.md)"), encoding="utf-8")


def read_title(notebook):
    """Return the title of a notebook, which is the first line of its first cell."""
    cells = json.loads(notebook.read_text(encoding="utf-8"))["cells"]
    return cells[0]["source"][0].removeprefix("# ").strip()


def copy_notebooks(origin, target):
    """Copy the notebooks of a folder and return their names."""
    target.mkdir()
    notebooks = sorted(origin.glob("*.ipynb"))
    for notebook in notebooks:
        copy_page(notebook, target / notebook.name)
    return [notebook.stem for notebook in notebooks]


def copy_category(folder):
    """Copy a category and add the list of its notebooks, which makes the side menu."""
    target = SOURCE / folder
    names = copy_notebooks(REPO / folder, target)
    solutions = copy_notebooks(REPO / folder / "solutions", target / "solutions")
    if solutions != names:
        different = sorted(set(solutions) ^ set(names))
        sys.exit(f"In {folder}, these examples and solutions do not match: {different}")

    titles = [read_title(REPO / folder / f"{name}.ipynb") for name in names]
    links = [f"{title} <{name}>\n" for title, name in zip(titles, names, strict=True)]
    (target / "solutions" / "index.md").write_text(
        SOLUTIONS + "".join(links) + "```\n", encoding="utf-8"
    )
    copy_page(REPO / folder / "README.md", target / "index.md")
    quiz = []
    if (REPO / folder / f"{QUIZ}.md").exists():
        copy_page(REPO / folder / f"{QUIZ}.md", target / f"{QUIZ}.md")
        quiz = [f"Quiz <{QUIZ}>"]
    menu = "\n".join([*names, *quiz, "solutions/index"])
    with open(target / "index.md", "a", encoding="utf-8") as index:
        index.write(f"\n```{{toctree}}\n:hidden:\n\n{menu}\n```\n")
    return [f"{folder}/{name}" for name in names]


def write_home(notebooks):
    """Write the first page, with one card for each example of the gallery."""
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    cards = {row["path"]: row for row in GALLERY_ROW.finditer(readme)}
    if sorted(cards) != sorted(notebooks):
        different = sorted(set(cards) ^ set(notebooks))
        sys.exit(
            f"The gallery of the README and the notebooks are different: {different}"
        )

    home = (WEBSITE / "home.md").read_text(encoding="utf-8")
    home = home.replace("NUMBER_OF_EXAMPLES", str(len(notebooks)))
    for folder in CATEGORIES:
        title = (
            (REPO / folder / "README.md").read_text(encoding="utf-8").splitlines()[0]
        )
        home += f"\n#{title}\n\n[Introduction to this category]({folder}/index.md)\n"
        home += "\n::::{grid} 1 2 2 3\n:gutter: 3\n:class-container: gallery\n"
        for path in (path for path in notebooks if path.startswith(f"{folder}/")):
            card = cards[path]
            home += (
                f"\n:::{{grid-item-card}} {card['title']}\n"
                f":link: {path}\n:link-type: doc\n"
                f":img-top: {card['image']}\n:img-alt: {card['alt']}\n\n"
                f"{card['caption']}\n:::\n"
            )
        home += "::::\n"
    menu = [
        f"Learning path <{PATH}>",
        f"Which model? <{GUIDE}>",
        f"Sliders <{SLIDERS}>",
    ]
    menu += [f"{name} <{folder}/index>" for folder, name in CATEGORIES.items()]
    home += "\n```{toctree}\n:hidden:\n\n" + "\n".join(menu) + "\n```\n"
    (SOURCE / "index.md").write_text(home, encoding="utf-8")


def main():
    shutil.rmtree(WEBSITE / "_build", ignore_errors=True)
    SOURCE.mkdir(parents=True)
    shutil.copytree(REPO / "images", SOURCE / "images")
    for page in [PATH, GUIDE]:
        copy_page(REPO / f"{page}.md", SOURCE / f"{page}.md")
    # Every example links to this page, so it does not have a place in the menu.
    colab = (REPO / f"{COLAB}.md").read_text(encoding="utf-8")
    (SOURCE / f"{COLAB}.md").write_text(
        f"---\norphan: true\n---\n\n{colab}", encoding="utf-8"
    )
    copy_page(WEBSITE / f"{SLIDERS}.md", SOURCE / f"{SLIDERS}.md")
    notebooks = [path for folder in CATEGORIES for path in copy_category(folder)]
    write_home(notebooks)
    # -W makes the build fail if there is a problem, such as a broken link between pages.
    command = [sys.executable, "-m", "sphinx", "-W", "--keep-going", "-q", "-j", "auto"]
    subprocess.run([*command, "-c", WEBSITE, "-b", "html", SOURCE, HTML], check=True)
    print(f"Open {HTML / 'index.html'}")


if __name__ == "__main__":
    main()
