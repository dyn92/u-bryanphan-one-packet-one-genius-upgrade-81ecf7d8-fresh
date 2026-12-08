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


MAX_CHARS = 180


def validate(line: str) -> str | None:
    """Return an error message when the sentence breaks the gate, else None."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} characters, must be 1-{MAX_CHARS}"
    if line != line.strip() or not line.strip():
        return "line must not be only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if not line.endswith("."):
        return "sentence must end with a full stop"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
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
