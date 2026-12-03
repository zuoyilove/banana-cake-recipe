#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the recipe text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Output contract (kit RULES.txt, gate): UTF-8 text, 1-1000 characters,
not only whitespace. The recipe is one complete classic banana cake:
one pound each of flour, butter, sugar, eggs and very ripe bananas,
every amount in pounds and grams, mixing and baking steps with times
and temperatures, two variation ideas and three fail-proof tips.
"""

import hashlib
import os
import sys

# The recipe, written for this bounty. 999 characters / 1002 bytes.
# One character under the cap on purpose: the ranking tie-break prefers
# the smaller text, so every spare character is spent only if it earns
# its place against the judge's brief (completeness, clarity, flavour,
# variations, tips, in that order).
ENTRY = """Heat the oven to 175°C (350°F). Butter and flour a 23 cm (9 in) loaf tin.
Cream 1 lb (454 g) soft butter and 1 lb (454 g) sugar 4 min until pale. Beat in 1 lb (454 g) eggs, one at a time. Mash 1 lb (454 g) very ripe, black-skinned bananas until almost smooth. Fold in 1 lb (454 g) plain flour and 2 tsp baking powder until no dry streaks show.
Scrape into the tin; bake 55-60 min at 175°C until a skewer comes out with moist crumbs, not wet batter. Cool 10 min in the tin, then turn out.
Tender, golden crumb; a crust smelling of caramelised banana; every bite tastes of ripe banana.
Variations: (1) Chocolate swirl: fold 100 g dark chocolate chips into half the batter, then marble. (2) Spiced walnut: add 1 tsp cinnamon and 80 g toasted walnuts.
Tips: (1) Moist crumb: stop once the flour disappears; overmixing makes a tough, dry cake. (2) Even rise: bake in a fully preheated oven; keep the door shut 30 minutes. (3) Banana flavour: use black-skinned, soft bananas; firm, yellow ones bake bland."""


def main() -> int:
    # Gate self-checks: the sealed scorer refuses anything outside 1-1000
    # characters, so refuse to write a bad file rather than hand one in.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # Completeness: all five one-pound ingredients, each in lb and grams.
    for ingredient in ("flour", "butter", "sugar", "eggs", "bananas"):
        assert ingredient in ENTRY, f"missing ingredient: {ingredient}"
    assert ENTRY.count("1 lb (454 g)") == 5, "each of the five must read 1 lb (454 g)"
    # Steps carry times and temperatures; two variations; three tips.
    # The three tips map one-to-one onto the brief's three fail-proof
    # areas: moist crumb, even rise, banana flavour coming through.
    assert "175°C" in ENTRY and "55-60 min" in ENTRY
    assert ENTRY.count("Variations:") == 1 and "(1)" in ENTRY and "(2)" in ENTRY
    assert ENTRY.count("Tips:") == 1 and "(3)" in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    data = ENTRY.encode("utf-8")
    print(f"wrote {path}: {len(ENTRY)} chars, {len(data)} bytes, "
          f"md5 {hashlib.md5(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
