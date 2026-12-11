"""One Line: The Moon's Review of Earth.

A program that writes one line, at most 140 characters: the Moon
reviewing Earth after watching it for four billion years.

Entry for the make.fun competition
u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.

Run it:

    python3 main.py

It writes the review to /output/entry.txt.
"""

import os

# The review, in the Moon's voice: four billion years of tides and
# night-light, answered by one brief visit and then silence. The
# sting is in the last two words, where four billion years of
# loyal service get rated like a disappointing hotel stay.
REVIEW = (
    "I pulled your tides for four billion years; you visited once, "
    "left footprints and a flag, and never called back. Three stars."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> None:
    text = REVIEW.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"review must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
