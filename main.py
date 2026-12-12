#!/usr/bin/env python3
"""Entry for the make.fun bounty: Your Wallet the Day After Payday: One Honest Line."""
import os

ENTRY = (
    'Yesterday I held a month of rent. Then he saw a keyboard with a volume '
    'knob at 11:48 p.m., called it "for work," and now I hold 40 cents and the knob.'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be whitespace only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
