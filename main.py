#!/usr/bin/env python3
"""Write the toddler-negotiation one-liner to entry.txt.

The joke is a toddler's counteroffer at the dinner table: three bites
of broccoli is far too many, but smelling it three times, super
hard, with the whole nose -- that is a fair deal.
"""

import os

ENTRY = (
    "Three bites is too many, Mama. How 'bout I smell the broccoli "
    "three times, super hard, with my whole nose?"
)

MAX_CHARS = 120


def check_entry(text: str) -> str:
    """Return the entry unchanged, asserting the competition limits."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must stay one line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    return text


def write_entry(text: str) -> str:
    """Write the checked entry deterministically; return its path."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(check_entry(text) + "\n")
    return path


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
