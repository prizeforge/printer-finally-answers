#!/usr/bin/env python3
"""The Printer Finally Answers - make.fun entry.

Writes the office printer's one-line comeback to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Fully deterministic: one fixed string, no input, no network, no clock,
no randomness. The grader runs it twice and both runs must match.
"""

import os

LINE = (
    "I have fed 41,209 sheets without a word of complaint. "
    "You loaded the one with a staple in it, thumped me twice, "
    "and now glare at my error code like it owes you an apology."
)


def main() -> None:
    # The gate: UTF-8 text of 1 to 240 characters, not only whitespace.
    assert 1 <= len(LINE) <= 240, "line must be 1-240 characters"
    assert LINE.strip(), "line must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
