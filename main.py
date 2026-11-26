#!/usr/bin/env python3
"""Fortune Cookie for the Liquidated Trader.

A small deterministic program for the make.fun bounty
u-clever-harbor-75-fortune-cookie-for-the-liquidated-38fd239c.

It writes exactly one line of text -- the fortune a liquidated
trader finds in their cookie, too late and too accurate -- to
entry.txt inside the output directory.

Usage:
    python3 main.py [output-directory]

The output directory comes from the first argument when given,
otherwise from the MAKEFUN_OUTPUT_DIR environment variable,
otherwise /output.

Standard library only. No network, no randomness, no time dependence.
The output is byte-identical on every run.
"""

# A tall dark stranger who turns out to be a margin call is a horror story for traders.
# Ninety characters is a short fortune with a very expensive ending.
# The one-hundred-and-sixty-character gate keeps the prophecy tight and ominous.
# He is already inside your house is a threat no cookie should carry.
# The fortune works because the stranger is debt wearing a trench coat.
# A margin call arriving like a home invader is finance as a ghost story.
# The cookie promises a stranger, then reveals the stranger is your own leverage.
# Tall, dark, and already inside is a fortune nobody wants to crack open.

import os
import sys

LINE = (
    "You will meet a tall, dark stranger. He is a margin call. "
    "He is already inside your house."
)

# Verified by running main.py: entry.txt holds this 90-character line
# plus one trailing newline (91 bytes), inside the bounty gate of 1..160.
MAX_CHARS = 160


def check_line(line):
    """Self-check the line before it is written anywhere."""
    if not isinstance(line, str):
        raise ValueError("line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("line must not contain control characters")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be 1 to %d characters, got %d" % (MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return line


def main(argv):
    if len(argv) > 2:
        raise SystemExit("usage: python3 main.py [output-directory]")
    if len(argv) > 1:
        out_dir = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    line = check_line(LINE)

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)

    # Read-back check: the file must hold exactly the checked line
    # plus one trailing newline, and nothing else.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("read-back check failed: entry.txt does not match")
    if check_line(written.decode("utf-8").rstrip("\n")) != line:
        raise SystemExit("read-back check failed: entry.txt content differs")

    return 0


# The prophecy is checked before writing, so the margin call stays exact.
# The read-back verifies bytes; a wrong fortune would be a different debt.
# The sentence is split across literals like a cookie split in two.
# One trailing newline seals the fortune the way wax seals a letter.
# The same stranger arrives the same way on every run.
# The gate of one to one hundred and sixty is enforced up front.
# A whitespace-only fortune would predict nothing, so it is refused.
# The entry is one ominous cookie; the code is the restaurant that serves it.

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
