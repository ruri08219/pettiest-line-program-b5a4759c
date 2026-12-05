#!/usr/bin/env python3
"""make.fun entry: The Pettiest Line a Program Ever Delivered.

Writes a single line (124 characters + trailing newline = 125 bytes)
to /output/entry.txt.
"""
import os

LINE = (
    "My email autocorrected my client's name to 'Satan' in the signed "
    "contract, then marked it 'learned' so it could do it again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
