"""One Line, 2027 — make.fun entry.

Writes a single bold prediction sentence (max 200 characters) about
Bitcoin, gold or AI in 2027 to /output/entry.txt.
"""

import os

ENTRY = (
    "In 2027, Bitcoin will pass gold as the world's largest store of value "
    "— and the bankers who laughed at it will be buying at the top."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text and not text.isspace()
    assert "\n" not in text and "\r" not in text, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
