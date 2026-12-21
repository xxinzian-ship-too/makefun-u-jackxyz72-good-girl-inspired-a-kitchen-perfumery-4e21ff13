#!/usr/bin/env python3
# handwritten dec21 - Good Girl Inspired Kitchen Perfumery
import os
import sys
from pathlib import Path

RECIPE = (
    "Good Girl, inspired (kitchen perfumery, not the original): almond 2g, coffee 1g, "
    "tuberose 3g, jasmine sambac 3g, tonka bean 2g, cacao 1g, vanilla 3g, "
    "perfumer's alcohol 85g. Beginners: weigh into a clean glass bottle, add alcohol "
    "last, shake gently 1 minute, rest dark and cool. Macerate 14 days, shaking daily; "
    "then chill 2 hours, filter through coffee paper, bottle and cure 7 more days. "
    "Safety: patch-test a drop on the inner elbow for 24 hours; stop if it itches or "
    "reddens. Keep from flames, eyes and children; use fragrance materials made for "
    "skin, never food flavourings. Warm almond-coffee opening, white-flower heart, "
    "tonka-cacao-vanilla dry-down."
)
LIMIT = 1000


def validate(recipe):
    if not recipe.strip():
        return "recipe blank"
    if len(recipe) > LIMIT:
        return "recipe over limit"
    for needed in ("almond", "tuberose", "Safety"):
        if needed not in recipe:
            return "missing " + needed
    return None


def write_recipe(recipe):
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(recipe + "\n", encoding="utf-8")
    target.chmod(0o644)
    print("recipe written", len(recipe))
    return 0


def main():
    issue = validate(RECIPE)
    if issue:
        print(issue, file=sys.stderr)
        return 1
    return write_recipe(RECIPE)


if __name__ == "__main__":
    sys.exit(main())
