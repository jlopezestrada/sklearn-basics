"""Settings of the website. Build it with: python website/build.py"""

import re
from pathlib import Path

# build.py runs these settings once for each language, and says which one with a tag.
SPANISH = tags.has("es")  # noqa: F821
language, other_language = ("es", "en") if SPANISH else ("en", "es")
SOURCE = Path(__file__).parent / "_build" / "source"

# Which example has a slider: the page of the example, and its place in the page of sliders.
SLIDERS = re.compile(
    r'id="(?P<place>demo-\w+)".*?\((?P<example>\w+/\w+)\.ipynb\)', re.DOTALL
)
sliders_page = (SOURCE / language / "sliders.md").read_text(encoding="utf-8")
other_pages = [
    path.relative_to(SOURCE / other_language).with_suffix("").as_posix()
    for path in (SOURCE / other_language).rglob("*")
    if path.suffix in {".md", ".ipynb"}
]

project = "scikit-learn básico" if SPANISH else "scikit-learn basics"
author = "José Ángel López"
copyright = f"2024-%Y, {author}"

extensions = [
    "myst_nb",
    "sphinx_design",
    "sphinx_copybutton",
    "sphinxcontrib.mermaid",
]

# The notebooks already have their charts saved, so there is nothing to run.
nb_execution_mode = "off"
nb_merge_streams = True

myst_enable_extensions = ["colon_fence", "dollarmath"]
myst_fence_as_directive = ["mermaid"]
mermaid_height = "auto"
myst_heading_anchors = 3
# Prices such as $73,000 are not formulas.
myst_dmath_allow_space = False
myst_dmath_allow_digits = False

templates_path = ["_templates"]
html_static_path = ["_static"]
html_css_files = ["style.css"]
html_theme = "pydata_sphinx_theme"
html_title = project
html_favicon = "_static/logo.svg"
WEBSITE = "https://jlopezestrada.github.io/sklearn-basics/"
html_baseurl = WEBSITE + "es/" if SPANISH else WEBSITE
html_copy_source = False
html_context = {
    "repository": "https://github.com/jlopezestrada/sklearn-basics",
    "sliders": {m["example"]: m["place"] for m in SLIDERS.finditer(sliders_page)},
    "website": WEBSITE,
    "other_pages": other_pages,
}
PAGES = ["LEARNING_PATH", "WHICH_MODEL", "COLAB", "sliders"]  # without a side menu
html_sidebars = {
    "**": ["sidebar-collapse", "category-menu"],
    **{page: [] for page in ["index", "search", "genindex", *PAGES]},
}
html_theme_options = {
    "logo": {
        "text": project,
        "image_light": "_static/logo.svg",
        "image_dark": "_static/logo.svg",
    },
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/jlopezestrada/sklearn-basics",
            "icon": "fa-brands fa-github",
        }
    ],
    "navbar_align": "left",
    "navbar_end": ["language-switch", "theme-switcher", "navbar-icon-links"],
    "header_dropdown_text": "Más" if SPANISH else "More",
    "article_header_end": ["language-switch"],
    "secondary_sidebar_items": {
        "index": [],
        **{page: ["page-toc"] for page in PAGES},
        "*/*": ["page-toc", "notebook-links"],
        "*/solutions/*": ["page-toc", "notebook-links"],
    },
    "footer_start": ["copyright"],
    "footer_end": [],
}
