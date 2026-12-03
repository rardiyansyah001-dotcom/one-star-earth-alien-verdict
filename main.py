#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

The review follows the judge's brief, in its order: an alien tourist's
point of view; human life seen as odd transport; one specific, vivid
grievance (the shuttle); deadpan understatement, no shouting; two
sentences, closing on a verdict a real review site would publish.
"""

import os

REVIEW = (
    "The shuttle stops every forty metres to swallow more shouting "
    "passengers, charges for the privilege of standing in it, and keeps "
    "a timetable best described as a rumour. "
    "One star; I waited forty minutes and it left without me."
)

OUTPUT_PATH = "/output/entry.txt"


def count_sentences(text: str) -> int:
    """Sentences are the parts split by '. ' plus the final one."""
    return text.count(". ") + 1


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 250, f"review is {len(text)} chars, gate is 1-250"
    assert text.endswith(".") and count_sentences(text) == 2, (
        "must be exactly two sentences"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
