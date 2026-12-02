#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

make.fun program/v1 entry: writes one complete classic banana cake
recipe to /output/entry.txt. The recipe is built on one pound each of
flour, butter, sugar, eggs and very ripe bananas, with every amount
repeated in grams, mixing and baking steps with times and
temperatures, two variation ideas and three fail-proof tips.

Standard library only. Deterministic output: no network, no random
numbers, no files read, no environment secrets.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000

RECIPE = """One-Pound Banana Cake
Flour 1 lb (454 g); butter 1 lb (454 g), soft; sugar 1 lb (454 g); eggs 1 lb (454 g, about 9); very ripe bananas 1 lb (454 g peeled, about 4), mashed; 1 tsp baking soda; 1 tsp salt; 1 tsp vanilla.
Heat oven 325°F (165°C). Grease a 9x13 in pan, line with parchment.
1 Beat butter and sugar 4 min until pale and fluffy.
2 Add eggs one at a time, then vanilla.
3 Stir soda into bananas; fold in.
4 Fold in flour and salt just until no streaks, about 30 sec.
5 Bake 55-60 min until a skewer comes out clean and the top springs back.
Cool 15 min in the pan, then on a rack. Serve warm: golden, moist crumb, deep banana aroma.
Variations: Brown-butter pecan: brown the butter, add 100 g toasted pecans. Chocolate swirl: cocoa (60 g) in half the batter, marble it.
Tips: Moist crumb: weigh the bananas; ripe fruit keeps it moist. Even rise: stop as soon as the flour vanishes. Banana flavour: black-spotted bananas, mashed by fork, never blended."""


def build_recipe() -> str:
    """Return the recipe text with exactly one trailing newline."""
    return RECIPE.strip() + "\n"


def main() -> int:
    text = build_recipe()
    if not 1 <= len(text) <= MAX_CHARS:
        print(
            f"recipe is {len(text)} chars, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
