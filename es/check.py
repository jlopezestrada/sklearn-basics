"""Compare the Spanish edition with the English one.

    python es/check.py                  what is missing, out of date or different
    python es/check.py --done FILE...   say that the translation of these files is up to date

FILE is the path of the English file, such as README.md or
supervised_learning/05_nearest_neighbours.ipynb. The translation has the same path in es/.
"""

import argparse
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

SPANISH = Path(__file__).parent.resolve()
ENGLISH = SPANISH.parent
# For each file, a code that changes when its English text changes.
TRANSLATED = SPANISH / "translated.json"

PATTERNS = ["*.md", "*/README.md", "*/QUIZ.md", "*/*.ipynb", "*/solutions/*.ipynb"]
PATTERNS += ["website/home.md", "website/sliders.md"]
NOT_TRANSLATED = ["data/README.md"]  # it has both languages on the same page


def english_files():
    """Return the path of every file with a translation, or that needs one."""
    files = {path for pattern in PATTERNS for path in ENGLISH.glob(pattern)}
    names = {path.relative_to(ENGLISH).as_posix() for path in files}
    names = {name for name in names if not name.startswith("es/")}
    return sorted(names - set(NOT_TRANSLATED))


def read_cells(notebook, kind):
    cells = json.loads(notebook.read_text(encoding="utf-8"))["cells"]
    return ["".join(cell["source"]) for cell in cells if cell["cell_type"] == kind]


def fingerprint(path):
    """Return a short code for the text of a file, without the results of a notebook."""
    if path.suffix == ".ipynb":
        text = "\n".join(read_cells(path, "markdown") + read_cells(path, "code"))
    else:
        text = path.read_text(encoding="utf-8")
    return hashlib.sha256(text.encode()).hexdigest()[:12]


class WithoutText(ast.NodeTransformer):
    """Removes the texts of the code, which are the only part that a translation changes."""

    def visit_Constant(self, node):
        return ast.Constant("") if isinstance(node.value, str) else node

    def visit_JoinedStr(self, node):
        # The values inside an f-string can have another order in the other language.
        values = [
            value for value in node.values if isinstance(value, ast.FormattedValue)
        ]
        values = sorted((self.visit(value.value) for value in values), key=ast.dump)
        return ast.Tuple(values, ast.Load())


def read_code(notebook):
    """Return the code of each cell without its texts, comments and format."""
    cells = [
        re.sub(r"^[%!].*$", "", cell, flags=re.MULTILINE)
        for cell in read_cells(notebook, "code")
    ]
    return [ast.dump(WithoutText().visit(ast.parse(cell))) for cell in cells]


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--done", nargs="+", metavar="FILE", default=[])
    done = parser.parse_args().done
    names = english_files()
    unknown = sorted(set(done) - set(names))
    if unknown:
        sys.exit(f"These English files do not exist: {', '.join(unknown)}")

    known = {}
    if TRANSLATED.exists():
        known = json.loads(TRANSLATED.read_text(encoding="utf-8"))
    if done:
        known |= {name: fingerprint(ENGLISH / name) for name in done}
        known = {name: known[name] for name in names if name in known}
        TRANSLATED.write_text(json.dumps(known, indent=2) + "\n", encoding="utf-8")

    missing = [name for name in names if not (SPANISH / name).exists()]
    there = [name for name in names if name not in missing]
    old = [name for name in there if known.get(name) != fingerprint(ENGLISH / name)]
    different = [
        name
        for name in there
        if name.endswith(".ipynb")
        and read_code(ENGLISH / name) != read_code(SPANISH / name)
    ]
    for title, files in [
        ("Without a translation", missing),
        ("The English text changed after the translation", old),
        ("The code is not the same in both languages", different),
    ]:
        if files:
            print(f"{title}:", *files, sep="\n  ")
    print(
        f"{len(names) - len({*missing, *old, *different})} of {len(names)} files are fine"
    )
    # An old text can wait, but different code means that one of the two may not work.
    sys.exit(1 if different else 0)


if __name__ == "__main__":
    main()
