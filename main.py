"""Donut Duel entry: writes a complete, beginner-proof donut recipe to entry.txt.

The recipe is a single multi-line string constant. Running this script writes
it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it.
"""

import os

RECIPE = """MAPLE-BROWN BUTTER GLAZED RING DONUTS - Makes 8

INGREDIENTS
250g plain flour, 7g instant yeast, 40g caster sugar, 5g salt, 120ml warm milk (40C), 1 egg (50g), 30g soft unsalted butter, sunflower oil for frying.
GLAZE: 100g icing sugar, 30ml maple syrup, 15g brown butter, 15ml hot milk.

METHOD
1. Mix flour, yeast, sugar, salt. Add milk and egg; knead 8 min.
2. Work in butter in small pieces; knead 5 min until smooth and elastic. Cover; rise 60 min until doubled.
3. Roll 1.5cm thick. Cut 8cm rings with 3cm holes. Rest 30 min until puffy.
4. Heat oil to 175C. Fry 3 at a time, 60 sec per side, until deep golden.
5. Drain 2 min on a wire rack. Melt butter 2 min until amber and nutty; whisk with icing sugar, maple syrup and hot milk until smooth; dip tops while donuts are warm.

TIP: Oil below 170C makes greasy donuts - keep a thermometer in the oil and reheat 30 sec between batches."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
