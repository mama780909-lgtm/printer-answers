#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes the line to /output/entry.txt. The line is fixed on purpose:
the grader runs this program twice and both runs must produce
byte-identical output.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The line. One line, well under the 240-character gate, in the
# printer's own voice: for decades "PC LOAD LETTER" was read as a
# cryptic error code; the printer finally explains it was a cry for
# help all along — and names exactly how the office answered it.
# Kept as one literal (no implicit concatenation) so the text that
# is judged is exactly the text you read here.
LINE = "PC LOAD LETTER was never an error. It was a cry for help, and you answered by hitting Print 47 more times."

MAX_CHARS = 240


def validate_line(text: str) -> None:
    """Enforce the competition's gates before anything is written.

    The entry must be a single line of 1 to MAX_CHARS characters.
    Fail loudly here rather than ship an entry the grader rejects.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} characters; limit is 1 to {MAX_CHARS}")


def main() -> None:
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
