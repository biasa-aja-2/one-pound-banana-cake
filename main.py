"""One Pound, One Perfect Banana Cake.

Writes the recipe as one text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Pure standard library, deterministic:
the same fixed text every run, no clock, no randomness, no network.

The recipe is built to the judge's brief: one pound each of flour,
butter, sugar, eggs and very ripe bananas, every amount in pounds and
grams, ordered mixing and baking steps with times and temperatures, a
pan and doneness signs, two variation ideas and three fail-proof tips
covering a moist crumb, an even rise and a banana flavour that comes
through. Gate: 1-1000 UTF-8 characters, not whitespace-only.
"""

import os
import sys

ENTRY = """THE GOLDEN-HOUR BANANA POUND CAKE

1 lb (454g) each: plain flour, softened butter, caster sugar, eggs (about 8, beaten), very ripe bananas, mashed; plus 2 tsp baking powder, 1 tsp vanilla, a pinch of salt.

1. Cream butter and sugar 4 minutes until pale and fluffy.
2. Beat in eggs a little at a time, then vanilla and bananas.
3. Fold in flour, baking powder and salt; stop as soon as no streaks show.
4. Bake in a lined 23cm loaf tin at 170°C (325°F) for 60-70 minutes, until a skewer comes out clean and the top springs back. Cool 15 minutes in the tin.

The crumb is buttery, moist and tender, the crust golden, and the smell is pure caramelised banana: sweet, deep, unmistakable.

Variations: fold in 100g dark-chocolate chunks; or swap the vanilla for rum and add 80g toasted pecans.

Tips: use bananas freckled black and soft - pale fruit gives no flavour. Never overmix once the flour is in, or it rises unevenly and turns tough. Slice only when cool: a hot loaf crushes under the knife."""

MAX_CHARS = 1000

# Hard gate checks: every required element of the brief must be present.
REQUIRED_MARKERS = (
    "1 lb", "454g", "flour", "butter", "sugar", "eggs", "bananas",
    "170°C", "325°F", "60-70 minutes", "23cm loaf tin", "skewer",
    "Variations:", "Tips:",
)


def validate(text):
    """Enforce the gate and the brief's required elements, hard."""
    if not text or not text.strip():
        return "entry is empty or whitespace-only"
    if len(text) > MAX_CHARS:
        return "entry is %d chars, over %d" % (len(text), MAX_CHARS)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8"
    lowered = text.lower()
    for marker in REQUIRED_MARKERS:
        if marker.lower() not in lowered:
            return "missing required element: %r" % marker
    if text.count("lb (454g)") < 1:
        return "amounts must be given in pounds and grams"
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("gate failed: %s" % error, file=sys.stderr)
        return 1
    # Empty string counts as unset, so a bare `MAKEFUN_OUTPUT_DIR=`
    # falls back to the default instead of writing to a relative path.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back verification: byte-exact, valid UTF-8, no trailing newline.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != ENTRY.encode("utf-8"):
        print("verification failed: file bytes differ", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")
    error = validate(text)
    if error is not None:
        print("verification failed: %s" % error, file=sys.stderr)
        return 1
    # File mode 0644, as the harness expects.
    os.chmod(path, 0o644)
    print("wrote %s (%d chars, %d bytes)" % (path, len(text), len(raw)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
