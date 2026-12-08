#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry (fresh rebuild).

Writes one vivid sentence (at most 180 characters) to
/output/entry.txt naming the single best real-world upgrade that turns
a packet of instant noodles into a restaurant-grade bowl.

Pure Python standard library only; no third-party packages, no network.
"""

import os
import sys

LINE = (
    "Swirl one raw egg through the boiling noodles with a knob of butter "
    "until the broth turns silky and glossy — that is a ramen-ya's "
    "midnight bowl from a packet."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not 1 <= len(LINE) <= 180:
        print(f"line is {len(LINE)} characters, must be 1-180", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
