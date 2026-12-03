#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Entrypoint for make.fun bounty
u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.

Writes one short one-star review, in the voice of a house cat, about
its owner's work-from-home setup, to /output/entry.txt.

The review is fully deterministic: the text is hard-coded, there is no
randomness, no clock, no network and no input. Pure Python 3.13 stdlib.
"""

import os

# The chosen review (126 characters, 24 words).
# Grievance: the cat's sunny windowsill spot was taken for a second
# monitor, and the cat gets shushed mid-call.
# Punchline: the formal complaint is filed with the claws.
ENTRY = (
    "One star. He moved my sunny windowsill spot for a second monitor, "
    "then shushed me mid-call. I filed a complaint. With my claws."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 130 characters,
# not only white space.
MAX_CHARS = 130
# Brief: roughly 20 words. Guard the spirit of the brief without
# hard-failing on it: anything far outside 15-30 words is a bug.
MIN_WORDS = 15
MAX_WORDS = 30


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry text is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    words = len(text.split())
    if not MIN_WORDS <= words <= MAX_WORDS:
        raise ValueError(
            f"entry text is {words} words, outside the {MIN_WORDS}-{MAX_WORDS} range"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
