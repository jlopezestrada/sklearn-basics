"""Build the website from the notebooks, the READMEs and the gallery of the main README.

    pip install -r website/requirements.txt
    python website/build.py

The result is in website/_build/html. Nothing is executed: the pages show the charts that
are saved in the notebooks.
"""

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
    "model_evaluation": "Model evaluation",
}
GUIDE = "WHICH_MODEL"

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


def copy_category(folder):
    """Copy a category and add the list of its notebooks, which makes the side menu."""
    target = SOURCE / folder
    target.mkdir()
    notebooks = sorted((REPO / folder).glob("*.ipynb"))
    for notebook in notebooks:
        copy_page(notebook, target / notebook.name)
    copy_page(REPO / folder / "README.md", target / "index.md")
    with open(target / "index.md", "a", encoding="utf-8") as index:
        names = "\n".join(notebook.stem for notebook in notebooks)
        index.write(f"\n```{{toctree}}\n:hidden:\n\n{names}\n```\n")
    return [f"{folder}/{notebook.stem}" for notebook in notebooks]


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
    menu = [f"Which model? <{GUIDE}>"]
    menu += [f"{name} <{folder}/index>" for folder, name in CATEGORIES.items()]
    home += "\n```{toctree}\n:hidden:\n\n" + "\n".join(menu) + "\n```\n"
    (SOURCE / "index.md").write_text(home, encoding="utf-8")


def main():
    shutil.rmtree(WEBSITE / "_build", ignore_errors=True)
    SOURCE.mkdir(parents=True)
    shutil.copytree(REPO / "images", SOURCE / "images")
    copy_page(REPO / f"{GUIDE}.md", SOURCE / f"{GUIDE}.md")
    notebooks = [path for folder in CATEGORIES for path in copy_category(folder)]
    write_home(notebooks)
    # -W makes the build fail if there is a problem, such as a broken link between pages.
    command = [sys.executable, "-m", "sphinx", "-W", "--keep-going", "-q", "-j", "auto"]
    subprocess.run([*command, "-c", WEBSITE, "-b", "html", SOURCE, HTML], check=True)
    print(f"Open {HTML / 'index.html'}")


if __name__ == "__main__":
    main()
