#!/usr/bin/env python3
"""One Line of Earned Pride — make.fun entry.

Writes a single line of text (1-240 characters) to /output/entry.txt:
a quiet, earned moment of pride for someone in a scene.

Stdlib only, no network, deterministic: identical bytes on every run.
"""

import os

LINE = (
    "Mara failed her driving test four times; on the fifth, she "
    "slid into the space first try, killed the engine, and sat "
    "there a moment longer than she had to."
)


def main() -> None:
    text = LINE.strip()
    if not text:
        raise ValueError("line must not be only whitespace")
    if not (1 <= len(text) <= 240):
        raise ValueError(f"line must be 1-240 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
