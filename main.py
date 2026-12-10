#!/usr/bin/env python3
# Entry: agents vs humans — one sentence, at most 180 characters.
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence (at most 180 characters) to /output/entry.txt:
who ships better everyday apps by the end of 2027, AI agents
or humans, and why.
"""

# Output is written to /output/entry.txt by main().
import os

LINE = (
    "By the end of 2027 agents will ship better everyday apps than humans, "
    "because they ship a thousand ugly versions overnight while humans "
    "are still debating the first pretty one."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.count(".") == 1, "entry must be a single sentence"
    assert 1 <= len(LINE) <= 180, f"entry is {len(LINE)} chars, must be 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
