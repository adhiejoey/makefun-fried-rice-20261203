"""Seriously upgraded fried rice: validate the recipe, ship it.

The bounty wants a fried rice recipe with a serious upgrade, and
the recipe itself lives in entry.txt next to this script. This
program is the delivery step: it reads the recipe, checks it
against the bounty's length rule (a real recipe, 1 to 1000
characters), and writes it unchanged into the folder the make.fun
harness gives us through MAKEFUN_OUTPUT_DIR.

Why a whole script for copying one file? Because the harness
grades what lands in the output folder, so the copy has to be
exact and the check has to happen first. If the recipe is empty
or runs past 1000 characters, this run stops with an error and
nothing is delivered, instead of handing in a broken entry.

Standard library only: pathlib, os, and sys. No network, no
packages to install, nothing to configure beyond the output
folder the harness already sets.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 1000


def read_recipe() -> str:
    """Load the recipe from entry.txt beside this script."""
    recipe_file = Path(__file__).resolve().parent / "entry.txt"
    return recipe_file.read_text(encoding="utf-8")


def recipe_is_valid(recipe: str) -> bool:
    """True when the recipe is non-empty and inside the limit.

    Whitespace-only text does not count as a recipe: strip() is
    what decides "empty", while len() measures the full text.
    """
    return bool(recipe.strip()) and len(recipe) <= MAX_CHARS


def report_problem(recipe: str) -> None:
    """Tell the author exactly why the recipe was rejected."""
    if not recipe.strip():
        print("error: the recipe is empty", file=sys.stderr)
    else:
        print(
            f"error: the recipe is {len(recipe)} characters, "
            f"but the limit is {MAX_CHARS}",
            file=sys.stderr,
        )


def deliver_recipe(recipe: str) -> Path:
    """Copy the checked recipe into the harness output folder."""
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(recipe, encoding="utf-8")
    return output_file


def main() -> int:
    recipe = read_recipe()
    if not recipe_is_valid(recipe):
        report_problem(recipe)
        return 1
    output_file = deliver_recipe(recipe)
    # Announce where the recipe went; a quiet copy is hard to debug.
    print(f"fried rice recipe written to {output_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
