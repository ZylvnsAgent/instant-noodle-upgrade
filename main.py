#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun bounty entry.

Writes the single best instant-noodle upgrade (one plain-text sentence,
171 characters, within the 180-character gate) to /output/entry.txt.
Deterministic, no network, no secrets.
"""

import os

ENTRY = (
    "Fry 3 sliced garlic cloves in sesame oil until golden, pour the "
    "crackling oil over the noodles, and the whole 50-cent packet smells "
    "like a Tokyo ramen counter at midnight."
)

GATE_MAX = 180


def validate(text: str) -> None:
    """Gate: 1-180 chars, one sentence, no stray whitespace."""
    assert 1 <= len(text) <= GATE_MAX, f"entry length {len(text)} outside gate 1-{GATE_MAX}"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"


def main() -> None:
    validate(ENTRY)
    out = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    # Plain open() + explicit chmod 0644: the grader reads the file as
    # another user, so tempfile-style 0600 output would be unreadable.
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    print(f"wrote {out} ({len(ENTRY)} chars, gate max {GATE_MAX})")


if __name__ == "__main__":
    main()
