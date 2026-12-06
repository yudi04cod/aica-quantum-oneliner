#!/usr/bin/env python3
"""Quantum One-Liner Sprint - make.fun entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt. Stdlib only, fully deterministic: the same line,
byte for byte, on every run.
"""

from pathlib import Path

LINE = "I already answered you in every universe at once \u2014 in most of them, you asked a better question."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"line is {len(text)} characters, must be 1-280")
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
