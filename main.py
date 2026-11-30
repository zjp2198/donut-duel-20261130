#!/usr/bin/env python3
"""Donut Duel entry: writes one complete high-protein donut recipe for
1 kg of high-protein flour to /output/entry.txt.

Deterministic: the recipe is a fixed string; every run writes the same
bytes. No input files, no network, no randomness, no clock.
"""

import os

RECIPE = """High-Protein Donuts (28)

Dough: 1000g high-protein flour, 480g warm milk (38\u00b0C), 12g instant yeast, 110g caster sugar, 2 eggs (~100g), 70g soft butter, 16g salt, 2 tsp vanilla.

1. Whisk yeast and a spoonful of sugar into warm milk; rest 10 min until foamy.
2. Mix flour, sugar, salt; add milk, eggs, vanilla. Rest 30 min so strong flour hydrates. Knead 10 min, work in butter, knead 6 min more to windowpane.
3. Proof 75 min at 26\u00b0C until doubled.
4. Roll 1.2cm thick, cut 8cm rings. Proof 35 min until puffy.
5. Fry at 175\u00b0C, 70 sec a side, deep golden. Drain on a rack.

Toppings: (a) Lemon glaze: 120g icing sugar + 3 tbsp lemon juice; dip warm. (b) Chocolate dip: 150g dark chocolate melted with 60g cream; dip, pinch of flaky salt.

Tips: 1) Hold oil at 175\u00b0C, fry 3 at a time; cool oil makes greasy donuts. 2) Poke test: springs back slowly = ready; sinks and stays = over-proofed, re-roll once. 3) Cool on a rack, not a plate, so steam escapes and donuts stay soft."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
