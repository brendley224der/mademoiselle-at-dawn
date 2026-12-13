#!/usr/bin/env python3
"""Mademoiselle at Dawn: an original inspired-by DIY perfume recipe.

Writes the recipe to /output/entry.txt. Pure Python standard library
only; deterministic on every run (no randomness, clock, or network).
"""

import os

RECIPE = """Mademoiselle at Dawn (inspired-by, not a copy) — 10 ml, ~15% eau de parfum
Need: 10 ml spray bottle, dropper, 8 ml perfumer's alcohol (or 190-proof grain alcohol), oils below.
1. Base first, in bottle: white musk 5, vanilla 3, patchouli 2, vetiver 1 drop.
2. Heart: May rose 6, jasmine 4, lychee fragrance oil 2 drops. Swirl 10 seconds.
3. Top, my twist in two halves: sweet (Sicilian) orange 3 + FCF bergamot 2 drops; add alcohol, cap, shake gently. Rest dark 24 hours, then add orange 3 + bergamot 2 again — this second citrus lift keeps the opening bright.
4. Rest 2 more days, shaking daily. Test on paper, then skin. Too sharp? Wait 2 days. Too soft? Add 2 drops musk.
Safety: patch-test; never use oils undiluted; keep from flame/eyes; FCF bergamot avoids citrus sun sensitivity."""

assert 1 <= len(RECIPE) <= 800


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
