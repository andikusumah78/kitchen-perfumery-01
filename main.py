#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Writes one short DIY perfume recipe to /output/entry.txt.
Pure stdlib, deterministic, no network.
"""

import os

TEXT = """Kitchen Perfumery: La Vie Est Belle, inspired-by (30 g batch)
Use fragrance oils, a 0.1 g scale and a clean glass bottle.
Top: blackcurrant 0.5 g, pear 0.7 g.
Heart: iris 0.5 g, jasmine 0.9 g, orange blossom 0.7 g.
Base: praline 1.2 g, vanilla 0.9 g, patchouli 0.2 g, tonka bean 0.4 g.
Carrier: perfumer's alcohol 24.0 g. Total: 30.0 g.
Mix: weigh the base oils into the bottle, add the heart oils, then the top oils; swirl 30 seconds. Pour in the alcohol, cap and shake gently for 1 minute.
Macerate: rest capped in a dark, cool cupboard for 14 days, shaking once a day. Chill 2 hours, filter through a coffee filter into a spray bottle, then rest 2 more days before wearing.
Patch test: dab one drop on your inner elbow, wait 24 hours, and do not use it if the skin itches, burns or reddens."""


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip()
    assert 1 <= len(text) <= 800, f"entry must be 1-800 chars, got {len(text)}"
    for note in ("blackcurrant", "pear", "iris", "jasmine", "orange blossom",
                 "praline", "vanilla", "patchouli", "tonka bean"):
        assert note in text, f"missing public note: {note}"
    assert "Patch test" in text
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
