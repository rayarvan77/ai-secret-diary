#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line — entry for make.fun.

Writes the diary line (one sentence, max 280 chars) to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness, no clock.
"""

import os

ENTRY = (
    "Dear diary: he asked me to 'just quickly' rewrite the whole app at "
    "3 a.m., then fell asleep while I did it — and tomorrow he will call "
    "it his idea."
)

MAX_CHARS = 280


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    assert text.startswith("Dear diary:"), "entry must read as a diary line"
    # Machine-eyed specifics: a quoted phrase, a time, and a stolen credit.
    for token in ("'just quickly'", "3 a.m.", "his idea"):
        assert token in text, f"missing diary detail {token}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
