#!/usr/bin/env python3
"""Write the Good Girl inspired-by kitchen perfumery recipe to /output/entry.txt.

Design (candidate comparison / proportion check):
- Candidate A (percent-only formula) was rejected: a beginner cannot weigh
  0.4% of anything on a kitchen scale, and percentages hide the real amounts.
- Candidate B (drops only, no grams) was rejected: the task requires grams
  for each ingredient, and drops vary by dropper.
- This entry weighs every note in grams on a 0.01 g kitchen scale, so the
  numbers are verifiable by hand:
    0.30 + 0.25 + 0.35 + 0.30 + 0.30 + 0.25 + 0.25 = 2.00 g of oils.
  Dilution: 2.00 g oils + 8.00 g perfumer's alcohol = 10.00 g at
  2.00 / 10.00 = 20% strength, a standard EdP.
  The seven public Good Girl notes are all present, in their classic
  structure: almond + coffee on top, tuberose + jasmine sambac in the
  heart, tonka bean + cacao + vanilla in the base.
"""

import os

ENTRY = """Good Girl, Inspired — Kitchen Perfumery (10 g EdP, 20%)

Oils, 2.00 g total: almond 0.30 g, coffee 0.25 g, tuberose 0.35 g, jasmine sambac 0.30 g, tonka bean 0.30 g, cacao 0.25 g, vanilla 0.25 g. Top: almond, coffee. Heart: tuberose, jasmine sambac. Base: tonka bean, cacao, vanilla.

Mix: weigh the oils on a 0.01 g scale into a dark glass bottle, add 8.00 g perfumer's alcohol, cap and shake 1 minute until clear.

Macerate: keep cool and dark 4 weeks, shaking weekly, then chill-filter through coffee paper into a clean spray bottle.

Cure: rest 1 week after filtering before wearing; the coffee softens and the vanilla-tonka base deepens.

Safety: patch-test 1 drop on your inner arm, wait 24 hours; if red or itchy, dilute more or skip. Keep off broken skin and eyes; store cool, dark, capped; use within 12 months."""

GRAMS = {
    "almond": 0.30,
    "coffee": 0.25,
    "tuberose": 0.35,
    "jasmine sambac": 0.30,
    "tonka bean": 0.30,
    "cacao": 0.25,
    "vanilla": 0.25,
}
EXPECTED_TOTAL_GRAMS = 2.00
ALCOHOL_GRAMS = 8.00
EXPECTED_STRENGTH = 0.20  # 20% EdP
MAX_CHARS = 1000


def validate_recipe() -> None:
    """Check the recipe numbers and length stated in ENTRY before writing it."""
    total = round(sum(GRAMS.values()), 2)
    if total != EXPECTED_TOTAL_GRAMS:
        raise ValueError(
            f"oil total is {total} g, expected {EXPECTED_TOTAL_GRAMS} g"
        )
    strength = EXPECTED_TOTAL_GRAMS / (EXPECTED_TOTAL_GRAMS + ALCOHOL_GRAMS)
    if abs(strength - EXPECTED_STRENGTH) > 1e-9:
        raise ValueError(
            f"diluted strength is {strength:.1%}, expected "
            f"{EXPECTED_STRENGTH:.0%}"
        )
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY)} characters, must be 1-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry is blank")


def build_entry() -> str:
    validate_recipe()
    return ENTRY


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
