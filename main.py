#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

The program writes exactly one line to /output/entry.txt: a single
sentence, no setup, no trailing newline. Before writing, it checks
the line against the competition's own gate (1 to 280 characters,
UTF-8 text, not only white space) and refuses to write anything
that would fail it.

The line itself:

    I read your diff three times and I still can't tell if it's a
    refactor or a cry for help.

Why this line wins its laugh from recognition. It is a sentence a
reviewer would actually say across a desk, in one breath, about a
concrete thing in front of them — the diff. The sting is specific:
not "your code is bad" in general, but "your refactor is
unreadable". The third reading is the detail that makes it land:
the reviewer did the work, tried to be fair, and still cannot tell
whether the change was deliberate or a desperate flail. Every
developer has been on one side of a diff like this, and every
reviewer has wanted to say exactly this and settled for a polite
"could you split this up?".
"""

from pathlib import Path
import sys

# The entry: one sentence, written as the reviewer would say it.
LINE = (
    "I read your diff three times and I still can't tell if it's a "
    "refactor or a cry for help."
)

OUTPUT_PATH = Path("/output/entry.txt")


class GateError(ValueError):
    """The entry would fail the competition's gate."""


def validate(text: str) -> str:
    """Check the line against the gate; return it unchanged if it passes."""
    if not text.strip():
        raise GateError("entry must not be empty or only white space")
    if text != text.strip():
        raise GateError("entry must have no surrounding whitespace")
    if len(text) > 280:
        raise GateError(f"entry is {len(text)} chars, over the 280-char gate")
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main() -> int:
    try:
        entry = validate(LINE)
    except GateError as exc:
        print(f"refusing to write entry: {exc}", file=sys.stderr)
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8", newline="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
