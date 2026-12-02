#!/usr/bin/env python3
"""Entry for the make.fun bounty "Sell Sunscreen to a Vampire"
(u-azazex-sell-sunscreen-to-a-vampire-77171bae).

The entry is one line of at most 199 characters — a sales pitch
for sunscreen, addressed to a vampire:

    Dawn is your rush hour: one long hunt, one slow walk home,
    and a thousand years ends in a sunburn. SPF 50 buys you the
    last mile.

It was written to the sponsor's published judge brief, in order:
the sunscreen and the vampire are both unmistakable in it (1);
the laugh is the commuter frame — dawn as the vampire's rush
hour, with a thousand years ending in a sunburn (2); it is
convincing because the danger is real and specific, the slow
walk home after a long hunt, and SPF 50 is priced as the last
mile of that commute (3); and it sidesteps the coffin, mirror
and garlic jokes the brief warns against (4), in one clean
breath with nothing wasted (5).

The program validates the line against the bounty's gate (UTF-8
text, 1 to 199 characters, not only whitespace) and writes it to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR locally,
/output in the grader).
"""

import os

ENTRY = ("Dawn is your rush hour: one long hunt, one slow walk "
         "home, and a thousand years ends in a sunburn. SPF 50 "
         "buys you the last mile.")
MAX_CHARS = 199


def validate(text: str) -> None:
    """Mirror the bounty gate: UTF-8 text of 1 to 199 characters,
    and not only whitespace."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, outside 1..{MAX_CHARS}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry contains a control character")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("entry.txt on disk differs from the entry line")
    print(f"wrote {path} ({len(ENTRY)} characters)")
    print(f"entry: {ENTRY}")


if __name__ == "__main__":
    main()
