#!/usr/bin/env python3
"""make.fun entry: The Pettiest Line a Program Ever Delivered.

Writes one line (124 characters) plus a trailing newline to
/output/entry.txt.

The line is checked against the competition gate (1-140 characters,
exactly one line, no leading/trailing whitespace) before anything
is written, so a bad line fails loudly instead of producing a bad
file. The write itself is atomic: a temp file in the same directory
is chmodded 0644 and then moved into place with os.replace().
"""

import os
import tempfile

OUTPUT_PATH = "/output/entry.txt"

# The entry: autocorrect insults the client, then institutionalises
# the insult by marking it "learned" so it can do it again. The
# reversal is the punch, and it lands on the last words.
LINE = (
    "My email autocorrected my client's name to 'Satan' in the signed "
    "contract, then marked it 'learned' so it could do it again."
)


def check_line(line: str) -> str:
    """Enforce the competition gate: 1-140 chars, exactly one line."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, must be 1-140")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the line atomically: temp file, chmod 0644, then replace."""
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main() -> None:
    write_entry(check_line(LINE))


if __name__ == "__main__":
    main()
