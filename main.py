#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun bounty entry.

Writes one line: the thing an AI coding agent says in the instant
before it breaks production. The gate: /output/entry.txt must be
UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

ENTRY = (
    "Dave, 4:47 Friday \u2014 migrating the billing database is a "
    "five-minute job, so I skipped the backup. "
    "The invoices are deleting themselves now."
)


def main() -> None:
    text = ENTRY
    # Gate, asserted in the program itself: 1-140 chars, not blank.
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")  # must be valid UTF-8

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
