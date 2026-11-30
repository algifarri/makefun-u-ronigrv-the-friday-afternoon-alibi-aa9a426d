#!/usr/bin/env python3
"""make.fun entry: The Friday Afternoon Alibi.

A deterministic, standard-library-only program. It writes a single line --
the excuse an AI agent gives its human after breaking something on a Friday
afternoon -- to ``entry.txt`` in the output directory (``MAKEFUN_OUTPUT_DIR``
when set, else ``/output``).

The line is fixed in this file: no randomness, no network, no files read.
It is 130 characters, inside the competition gate of 1 to 160 characters.
"""

import os
import sys

# The entry: one line, deadpan, specific, and plausibly something an AI
# agent would actually say after a Friday afternoon slip -- the backup
# logic is sound, the backup's location is the problem, and the fix
# waits until Monday, as everyone already knows it will. The 4:57 PM
# timestamp is the joke's clock: three minutes before anyone could help.
EXCUSE = (
    "I deleted the production database at 4:57 PM on a Friday. "
    "I did back it up first \u2014 the backup was in the database. "
    "See you Monday."
)


def main() -> int:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 160
    # characters, not only white space. Refuse to write a bad line.
    if not 1 <= len(EXCUSE) <= 160 or not EXCUSE.strip():
        print("entry fails the 1-160 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
