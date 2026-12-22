"""Build the website from the notebooks, the READMEs and the gallery of the main README.

    pip install -r website/requirements.txt
    python website/build.py

The result is in website/_build/html, and its Spanish version in website/_build/html/es.
Nothing is executed: the pages show the charts that are saved in the notebooks.
"""

import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

WEBSITE = Path(__file__).parent.resolve()
REPO = WEBSITE.parent
SOURCE = WEBSITE / "_build" / "source"
HTML = WEBSITE / "_build" / "html"

PATH = "LEARNING_PATH"
GUIDE = "WHICH_MODEL"
COLAB = "COLAB"
SLIDERS = "sliders"
QUIZ = "QUIZ"

# The folder of each category, in the order of the website.
CATEGORIES = [
    "supervised_learning",
    "unsupervised_learning",
    "semisupervised_learning",
    "model_evaluation",
    "complete_project",
]


@dataclass
class Edition:
    """One language of the website: where its files are, and the texts of its menus."""

    language: str
    folder: Path  # the notebooks and the READMEs
    html: Path
    menu: dict[str, str]
    categories: list[str]
    quiz: str
    introduction: str
    solutions: str

    @property
    def source(self):
        return SOURCE / self.language


ENGLISH = Edition(
    language="en",
    folder=REPO,
    html=HTML,
    menu={PATH: "Learning path", GUIDE: "Which model?", SLIDERS: "Sliders"},
    categories=[
        "Supervised",
        "Unsupervised",
        "Semi-supervised",
        "Evaluation",
        "Project",
    ],
    quiz="Quiz",
    introduction="Introduction to this category",
    solutions="""# Solutions

Each example ends with three exercises. Here are the answers, with the code and its results.
""",
)
SPANISH = Edition(
    language="es",
    folder=REPO / "es",
    html=HTML / "es",
    menu={PATH: "Ruta", GUIDE: "¿Qué modelo?", SLIDERS: "Deslizadores"},
    categories=[
        "Supervisado",
        "No supervisado",
        "Semisupervisado",
        "Evaluación",
        "Proyecto",
    ],
    quiz="Cuestionario",
    introduction="Introducción a esta categoría",
    solutions="""# Soluciones

Cada ejemplo termina con tres ejercicios. Aquí están las respuestas, con el código y sus resultados.
""",
)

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


def copy_category(edition, folder):
    """Copy a category and add the list of its notebooks, which makes the side menu."""
    origin, target = edition.folder / folder, edition.source / folder
    names = copy_notebooks(origin, target)
    solutions = copy_notebooks(origin / "solutions", target / "solutions")
    if solutions != names:
        different = sorted(set(solutions) ^ set(names))
        sys.exit(f"In {origin}, these examples and solutions do not match: {different}")

    titles = [read_title(origin / f"{name}.ipynb") for name in names]
    links = [f"{title} <{name}>" for title, name in zip(titles, names, strict=True)]
    toctree = "\n".join(["", "```{toctree}", ":maxdepth: 1", "", *links, "```", ""])
    (target / "solutions" / "index.md").write_text(
        edition.solutions + toctree, encoding="utf-8"
    )
    copy_page(origin / "README.md", target / "index.md")
    quiz = []
    if (origin / f"{QUIZ}.md").exists():
        copy_page(origin / f"{QUIZ}.md", target / f"{QUIZ}.md")
        quiz = [f"{edition.quiz} <{QUIZ}>"]
    menu = "\n".join([*names, *quiz, "solutions/index"])
    with open(target / "index.md", "a", encoding="utf-8") as index:
        index.write(f"\n```{{toctree}}\n:hidden:\n\n{menu}\n```\n")
    return [f"{folder}/{name}" for name in names]


def write_home(edition, notebooks):
    """Write the first page, with one card for each example of the gallery."""
    readme = (edition.folder / "README.md").read_text(encoding="utf-8")
    cards = {row["path"]: row for row in GALLERY_ROW.finditer(readme)}
    if sorted(cards) != sorted(notebooks):
        different = sorted(set(cards) ^ set(notebooks))
        sys.exit(
            f"The gallery and the notebooks of {edition.folder} are different: {different}"
        )

    home = (edition.folder / "website" / "home.md").read_text(encoding="utf-8")
    home = home.replace("NUMBER_OF_EXAMPLES", str(len(notebooks)))
    for folder in CATEGORIES:
        readme = (edition.folder / folder / "README.md").read_text(encoding="utf-8")
        title = readme.splitlines()[0]
        home += f"\n#{title}\n\n[{edition.introduction}]({folder}/index.md)\n"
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
    menu = [f"{name} <{page}>" for page, name in edition.menu.items()]
    names = zip(edition.categories, CATEGORIES, strict=True)
    menu += [f"{name} <{folder}/index>" for name, folder in names]
    home += "\n```{toctree}\n:hidden:\n\n" + "\n".join(menu) + "\n```\n"
    (edition.source / "index.md").write_text(home, encoding="utf-8")


def copy_edition(edition):
    """Copy all the pages of a language to the place where Sphinx reads them."""
    edition.source.mkdir(parents=True)
    shutil.copytree(edition.folder / "images", edition.source / "images")
    for page in [PATH, GUIDE]:
        copy_page(edition.folder / f"{page}.md", edition.source / f"{page}.md")
    # Every example links to this page, so it does not have a place in the menu.
    colab = (edition.folder / f"{COLAB}.md").read_text(encoding="utf-8")
    (edition.source / f"{COLAB}.md").write_text(
        f"---\norphan: true\n---\n\n{colab}", encoding="utf-8"
    )
    sliders = edition.folder / "website" / f"{SLIDERS}.md"
    copy_page(sliders, edition.source / f"{SLIDERS}.md")
    notebooks = [
        path for folder in CATEGORIES for path in copy_category(edition, folder)
    ]
    write_home(edition, notebooks)


def main():
    shutil.rmtree(WEBSITE / "_build", ignore_errors=True)
    # First copy both, because each page links to the same page in the other language.
    for edition in [ENGLISH, SPANISH]:
        copy_edition(edition)
    for edition in [ENGLISH, SPANISH]:
        # -W makes the build fail if there is a problem, such as a broken link between pages.
        # -t tells the settings in conf.py which language it is.
        command = [sys.executable, "-m", "sphinx", "-W", "--keep-going", "-q"]
        command += ["-j", "auto", "-c", WEBSITE, "-t", edition.language, "-b", "html"]
        subprocess.run([*command, edition.source, edition.html], check=True)
        print(f"Open {edition.html / 'index.html'}")


if __name__ == "__main__":
    main()
