#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Builds one exact SOL/USD closing call for tomorrow from the levels that
matter and writes it to /output/entry.txt. The call is data, not prose:
the target, the flush low and the reclaimed level are constants, so the
sentence stays checkable against the market instead of drifting.

Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
"""

import os

TARGET_CLOSE = 66.40
FLUSH_LOW = 58.63
RECLAIMED_LEVEL = 60


def build_call() -> str:
    """One sentence: where SOL closes tomorrow, and why."""
    return (
        f"SOL closes tomorrow at ${TARGET_CLOSE:.2f} as shorts that sold "
        f"the ${FLUSH_LOW:.2f} flush keep covering into thin books above "
        f"the reclaimed ${RECLAIMED_LEVEL:.0f}."
    )


def main() -> None:
    sentence = build_call()
    if not 1 <= len(sentence) <= 160:
        raise ValueError(f"entry is {len(sentence)} chars, gate is 1-160")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(sentence)


if __name__ == "__main__":
    main()
