#!/usr/bin/env python3
"""Entry program for make.fun bounty "Machine-Written Warning Labels, One Line Each". It writes the entry text to
/output/entry.txt. Deterministic: fixed text, no network, no clock, no
randomness.

A warning label in the voice of a machine that has watched its owner:
400 dismissed update reminders, then a one-star review blaming the product
for the update it begged to postpone.
"""
from pathlib import Path

TEXT = (
    "WARNING: Human will press 'Remind me later' 400 times, "
    "then leave this product one star for updating without permission.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
