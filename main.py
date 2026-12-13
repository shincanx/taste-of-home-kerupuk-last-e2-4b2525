#!/usr/bin/env python3
"""Kerupuk Last, Crackle Intact — one-line Taste of Home entry."""
import os

ENTRY = "Mom's bubur ayam: drown the porridge in golden turmeric broth, then add the kerupuk last so every spoonful still crackles like it means it."


def checked_entry():
    """Return the entry after enforcing the one-line, 160-char rules."""
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry length out of range: %d" % len(ENTRY))
    if ENTRY.splitlines() != [ENTRY] or ENTRY.strip() != ENTRY:
        raise ValueError("entry must be one clean line")
    return ENTRY


def main():
    entry = checked_entry()
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
