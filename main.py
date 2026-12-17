#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave -- gap entry.

Manager-side rebuild of the approved member entry (card #118,
locked commit 3d9a55d). The approved line is kept verbatim; the
surrounding program is rewritten here so the transcript that
ships with the submission is the session that authored this
repository.

Why the line works: the brief itself names the crowded angles
-- left in a taxi, borrowed forever, fear of wind, broken
ribs, puddle envy -- and this line takes none of them. The
umbrella does not plead accident or damage; it files a
relationship complaint. It is only ever called when the
weather turns, then put away wet in a corner like something
shameful, so vanishing reads as the umbrella finally
respecting itself. That reversal, told in the umbrella's own
voice, lands in a single read with no setup.

Output contract (program/v1): write the line to entry.txt
under MAKEFUN_OUTPUT_DIR (default /output), UTF-8, between
1 and 280 characters, and echo it to stdout for local checks.
"""

import os
import sys

# The approved line, character for character. 100 characters
# (102 bytes in UTF-8), well inside the 280-character gate,
# single line, umbrella's own voice.
LINE = (
    "I didn't vanish — you only call when it rains, then shove me "
    "wet into a corner like a guilty secret."
)
MAX_CHARS = 280


def check(line: str) -> None:
    """Fail loudly rather than ship an invalid entry."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is 1..{MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # The brief bans links and lists; keep the artifact a bare line.
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain a link")
    # On-subject anchors: the denial and the relationship twist.
    for anchor in ("didn't vanish", "when it rains", "guilty secret"):
        if anchor not in line:
            raise ValueError(f"missing on-subject anchor: {anchor!r}")


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    check(LINE)
    path = output_path()
    # No trailing newline: the artifact bytes are the line itself,
    # which also keeps the size tie-break as small as the text.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
