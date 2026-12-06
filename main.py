#!/usr/bin/env python3
"""Last Commit Before the Long Weekend — make.fun bounty
u-gabrieldo-last-commit-before-the-long-weekend-8bf66d7b.

Writes a single line — the funniest git commit message an engineer types
in the final seconds before logging off for a 3-day weekend — to
/output/entry.txt, then self-checks the sealed gate: UTF-8, 1-280
characters, not only whitespace, exactly one line.

The line. Comic engine: reversal with three beats. The engineer does not
fix the crash; they rename it a feature, close the ticket, and vanish for
three days. Concrete ticket number, flat declarative commit voice, and the
abdication itself is the punchline.
"""

import os
import sys

LINE = "rename: crash to feature, close ticket #482, log off for three days"


def main() -> int:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    # Self-check: read back exactly what was written and gate it.
    with open(out_path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1-280"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text, "entry must be exactly one line"
    assert "\r" not in text, "entry must not contain carriage returns"
    print(f"OK: {len(text)} chars -> {out_path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
