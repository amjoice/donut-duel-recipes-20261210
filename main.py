"""Donut Duel entry: writes the donut recipe to /output/entry.txt.

Stdlib only. The recipe is a plain constant; the program just writes it
out as UTF-8 with world-readable permissions, as the grader requires.

Recipe: brown-butter vanilla-bean yeast donuts. The dough is the classic
proven ratio (440g flour, 180ml milk, 2 eggs, 60g butter, 7g yeast); the
glaze is browned butter with vanilla-bean paste, which is what makes this
one worth cooking over a plain vanilla glaze.
"""

import os

RECIPE = """Brown-Butter Vanilla-Bean Donuts (makes 12)

Dough: 440g bread flour, 65g caster sugar, 7g instant yeast, 1 tsp fine salt, 180ml warm whole milk (43\u00b0C), 2 large eggs, 60g soft unsalted butter, 1 tsp vanilla extract.
Glaze: 40g butter, 150g icing sugar, 3 tbsp milk, 1 tsp vanilla-bean paste, pinch of salt.

1. Whisk flour, sugar, yeast and salt. Add milk, eggs and vanilla; knead 8 min until smooth.
2. Knead in the butter, 3 min, until soft and elastic.
3. Cover and rise 60 min until doubled.
4. Roll 1.5cm thick; cut 12 rings with an 8cm cutter and 3cm hole; reroll scraps once.
5. Rise 30 min until puffy.
6. Fry in 5cm oil at 180\u00b0C, 60\u201375 sec a side, until deep golden; drain on a rack.
7. Melt the glaze butter over medium heat until amber and nutty, about 2 min; whisk in sugar, milk, vanilla paste and salt until smooth.
8. Dip warm donuts, glaze-side down; set 10 min."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
