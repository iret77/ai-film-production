#!/usr/bin/env python3
"""Compare two local prompt bodies against the working lines saved in B4b.

Each --keep quotes a protected passage from the source prompt. Ignore whitespace
changes only. Exit 0 for literal preservation, 1 for loss, 2 for invalid inputs.
This cannot verify meaning, references, performance or permission to render.
"""

import argparse
import difflib
from pathlib import Path
import re
import sys


def normalized(text):
    return " ".join(text.split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--keep", action="append", required=True, metavar="QUOTE",
                        help="exact source passage to retain, repeat for each")
    args = parser.parse_args()
    try:
        old, new = (p.read_text(encoding="utf-8-sig") for p in (args.source, args.candidate))
    except (OSError, UnicodeError) as error:
        parser.error(str(error))

    before, after = normalized(old), normalized(new)
    if not before or not after:
        parser.error("Both prompt bodies must be nonempty.")
    lost = False
    for passage in args.keep:
        quote = normalized(passage)
        if not quote:
            parser.error("Empty --keep passage.")
        # A partial word cannot stand in for the protected wording.
        left = r"(?<!\w)" if re.match(r"\w", quote[0]) else ""
        right = r"(?!\w)" if re.match(r"\w", quote[-1]) else ""
        pattern = re.compile(left + re.escape(quote) + right)
        count = len(pattern.findall(before))
        if not count:
            parser.error("Check the source and B4b. Missing source passage: " + quote)
        if len(pattern.findall(after)) < count:
            print("HOLD, lost or changed: " + quote, file=sys.stderr)
            lost = True

    for line in difflib.unified_diff(old.splitlines(), new.splitlines(),
                                     fromfile="source", tofile="candidate", lineterm=""):
        print(line)
    if lost:
        return 1
    print("Quoted wording retained. Review context, inputs and footage separately.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
