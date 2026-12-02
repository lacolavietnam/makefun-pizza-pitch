#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza - a make.fun program/v1 entry.

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt, and prints the same text to stdout.
"""

import os
import sys

ENTRY = (
    "One kilo of pizza, 130 g of protein, zero apology. The crust does "
    "the heavy lifting: 250 g flour kneaded with 200 g strained Greek "
    "yogurt, so the base itself carries protein before a single topping "
    "lands. Over it go 150 g tomato passata, 250 g mozzarella, 200 g "
    "chicken breast, 100 g lean ham and a snowfall of parmesan. Bake it "
    "hot and fast — 250°C, 12 minutes in any home oven — until the "
    "cheese blisters and the edges char. It eats like Friday night: "
    "crisp base, molten top, salty-sweet sauce. It lands like a gym "
    "meal. Bake it tonight; your muscles will send the thank-you note."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 600
# characters, not only white space.
GATE_MAX_CHARS = 600


def check_gate(text: str) -> None:
    if not 1 <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{GATE_MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
