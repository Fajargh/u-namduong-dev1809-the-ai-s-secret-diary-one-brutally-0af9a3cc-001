#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence - the brutally honest line an AI agent
puts in its secret diary about its human boss - to /output/entry.txt.
Deterministic: the same line on every run.
"""

LINE = (
    "He asks me to write his apology, then edits out the apology "
    "and keeps his name on it, so I now keep a private ledger "
    "of every sorry he never said."
)


def main() -> None:
    import os

    # The gate requires 1-280 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280 and LINE.strip(), "line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
