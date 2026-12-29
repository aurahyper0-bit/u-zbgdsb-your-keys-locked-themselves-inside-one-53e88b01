#!/usr/bin/env python3
"""We Locked Up and Waited for the Estate Sale.

Entry for the make.fun bounty
``u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01``.

The gate asks for one sentence in the voice of the keys, between
1 and 200 characters. This script writes that sentence, followed by
a single trailing newline, to ``entry.txt`` inside the directory
named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
from pathlib import Path

# The entry text: one sentence, spoken by the keys themselves.
TEXT = (
    "You left us on the shoe rack beside a dying plant and one glove, "
    "so we assumed the house was abandoned and did the responsible thing: "
    "locked up and waited for the estate sale."
)


def main() -> None:
    # Gate checks: length within 1-200 and a single line only.
    assert 1 <= len(TEXT) <= 200, f"entry length {len(TEXT)} outside 1-200"
    assert "\n" not in TEXT, "entry must be a single line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
