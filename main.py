#!/usr/bin/env python3
"""DIY perfume recipe from public La Vie Est Belle notes."""
from pathlib import Path

RECIPE = (
    "Inspired-by La Vie Est Belle, 20.0 g batch. "
    "Top: blackcurrant accord 1.2 g, pear accord 0.8 g. "
    "Heart: iris 1.0 g, jasmine 0.9 g, orange blossom 0.6 g. "
    "Base: praline accord 1.4 g, vanilla 1.1 g, patchouli 0.5 g, "
    "tonka bean 0.5 g. Carrier: perfumer's alcohol 12.0 g. "
    "Mix base first, then heart, then top; rest 48 hours, shake daily, "
    "macerate 14 days dark and cool, then filter into a spray bottle. "
    "Patch-test diluted on the inner elbow first; stop if irritation occurs."
)


# Grams sum to a weighable 20.0 g beginner batch.
def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    emit()
