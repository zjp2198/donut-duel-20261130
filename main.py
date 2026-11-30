#!/usr/bin/env python3
"""Donut Duel entry: writes one complete high-protein donut recipe for
1 kg of high-protein flour to /output/entry.txt.

Deterministic: the recipe is a fixed string; every run writes the same
bytes. No input files, no network, no randomness, no clock.
"""

import os

# Dough formula, in grams. The recipe text below must match these numbers:
# 1 kg of high-protein flour, 58% hydration (milk + eggs over flour),
# 1.2% yeast and 1.6% salt, all in workable proportion for a strong flour.
DOUGH = {
    "flour_g": 1000,
    "milk_g": 480,
    "yeast_g": 12,
    "sugar_g": 110,
    "eggs_g": 100,
    "butter_g": 70,
    "salt_g": 16,
}


def validate_formula():
    """Check the dough numbers before writing: the judge scores a recipe
    on measurements that add up for 1 kg of high-protein flour."""
    assert DOUGH["flour_g"] == 1000, "recipe is built on 1 kg of flour"
    hydration = (DOUGH["milk_g"] + DOUGH["eggs_g"]) / DOUGH["flour_g"]
    assert abs(hydration - 0.58) < 0.005, "hydration must be 58%"
    assert abs(DOUGH["yeast_g"] / DOUGH["flour_g"] - 0.012) < 0.001
    assert abs(DOUGH["salt_g"] / DOUGH["flour_g"] - 0.016) < 0.001
    assert "1000g high-protein flour" in RECIPE
    assert f'{DOUGH["milk_g"]}g warm milk' in RECIPE
    assert f'{DOUGH["yeast_g"]}g instant yeast' in RECIPE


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
    validate_formula()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
