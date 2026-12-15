#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by La Vie Est Belle — original make.fun entry (467 chars, gate <= 800)."""
import os

ENTRY = "Inspired-by La Vie Est Belle, 20.0 g batch. Top: blackcurrant accord 1.2 g, pear accord 0.8 g. Heart: iris 1.0 g, jasmine 0.9 g, orange blossom 0.6 g. Base: praline accord 1.4 g, vanilla 1.1 g, patchouli 0.5 g, tonka bean 0.5 g. Carrier: perfumer's alcohol 12.0 g. Mix base first, then heart, then top; rest 48 hours, shake daily, macerate 14 days dark and cool, then filter into a spray bottle. Patch-test diluted on the inner elbow first; stop if irritation occurs."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
