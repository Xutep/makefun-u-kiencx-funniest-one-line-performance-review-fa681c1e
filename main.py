"""Funniest One-Line Performance Review — make.fun entry.

Writes a single one-line performance review (an AI agent reviewing its
human operator) to /output/entry.txt. Deterministic, stdlib-only, no
network access, no input read.
"""

import os

SETUP = "Rating: Exceeds Expectations \u2014 delegated his entire job to me, "
PUNCH = "then listed 'AI management' on his r\u00e9sum\u00e9 and asked for a raise."

# Setup in the language of a performance review, punch on the last word.
LINE = SETUP + PUNCH


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip() == text and text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
