"""Kitchen Perfumery: an inspired-by Black Opium recipe.

Writes the recipe to /output/entry.txt for the grader. Public notes
only: black coffee and vanilla at the core, jasmine and orange
blossom in the heart, pear and pink pepper on top, patchouli and
cedarwood in the base. Weighed grams sum to a 50 g batch at 20% oils.
"""

import os

TEXT = (
    "MIDNIGHT KITCHEN, INSPIRED-BY - public notes only. Makes 50 g at 20% oils. "
    "Oils 10 g: top pear 1.2 g, pink pepper 0.4 g; heart black coffee 1.8 g, "
    "jasmine 1.6 g, orange blossom 1.4 g; base vanilla 2.0 g, patchouli 1.0 g, "
    "cedarwood 0.6 g. Perfumer's alcohol 39.5 g, distilled water 0.5 g. "
    "You need a 0.1 g scale, amber bottle, coffee filter. Weigh oils base-first "
    "(vanilla, patchouli, cedarwood, coffee, jasmine, orange blossom, pear, "
    "pink pepper) so the bright top goes in last and the coffee marries the "
    "vanilla first. Rest 24 h, add alcohol and water, cap, shake 2 min. "
    "Macerate 21 days dark and cool - shorter and coffee smells like an "
    "ashtray - shake daily week one, then weekly. Chill 4 h, coffee-filter "
    "into a spray bottle, label with the date. Coffee shouting? Add 2 g "
    "alcohol, rest 3 days. Too sweet? Add 0.2 g coffee, rest a week. "
    "Safety: dab inner arm, wait 24 h before wider use; skip broken skin, "
    "keep away from eyes and flame, flammable until dry."
)

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the brief's character cap and the weighed batch sums:
    # oils 1.2+0.4+1.8+1.6+1.4+2.0+1.0+0.6 = 10.0 g, plus 39.5 g
    # alcohol and 0.5 g water = 50.0 g total at 20% oils.
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    assert abs((1.2 + 0.4 + 1.8 + 1.6 + 1.4 + 2.0 + 1.0 + 0.6) - 10.0) < 1e-9
    assert abs((10.0 + 39.5 + 0.5) - 50.0) < 1e-9
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
