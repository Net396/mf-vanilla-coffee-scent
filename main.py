"""Entry: luxury vanilla-coffee room scent recipe.

Short English recipe from ordinary kitchen ingredients,
written to entry.txt: exact quantities, simple steps, a
scent description. Room scent only, no skin application,
no flammable solvents.
"""
import os

# Revised: exact quantities, room-only warning at the end.
TEXT = (
    "Vanilla-coffee room scent. Simmer in a small pot: 500 ml "
    "water, 2 tablespoons whole coffee beans lightly cracked, "
    "1 teaspoon vanilla extract, 1 cinnamon stick, 2 strips of "
    "orange peel and 1 teaspoon brown sugar. Bring just to a "
    "boil, then keep on the lowest heat 20 minutes, topping up "
    "water as needed; never leave it unattended. Strain into a "
    "heatproof bowl and set it in the room to steam, or pour "
    "over 100 g baking soda in a jar for a gentler two-day scent. "
    "It smells like a quiet cafe at closing time: warm vanilla "
    "first, dark coffee under it, a whisper of orange. Room "
    "scent only; do not apply to skin."
)


def check_recipe(text):
    # Kitchen ingredients only, quantities exact, and the
    # room-only warning must never be edited away.
    for item in ("coffee beans", "vanilla", "cinnamon",
                 "orange peel", "brown sugar"):
        assert item in text, item
    assert "do not apply to skin" in text
    return text


def main():
    check_recipe(TEXT)
    assert len(TEXT) <= 1000, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
