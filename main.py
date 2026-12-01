#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 television remote control.

Writes one single-sentence, deadpan wall card to /output/entry.txt.
Deterministic, offline, standard library only.
"""

import os

TEXT = (
    "Television remote control (2024): a black slab of fifty-two buttons, "
    "of which its household used four, recovered twice a week from the gap "
    "between the sofa cushions."
)


def main() -> None:
    # Gate self-check: 1-280 UTF-8 characters, one sentence, non-blank.
    assert 1 <= len(TEXT) <= 280, f"entry length {len(TEXT)} outside 1-280"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "must be one sentence"
    assert TEXT.strip() == TEXT, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
