#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry (account A / overtheraa).

Writes one fortune-cookie sentence to /output/entry.txt and self-verifies
the gate before writing: UTF-8 text, 1-80 characters, exactly one sentence.

Stdlib only, deterministic, no network, no secrets.
"""

import os
import re
import sys

# The fortune: a single sentence for a person living in 2026.
# Angle: attention — the life happening off-screen is the one that is yours.
FORTUNE = "Put the phone down for an hour; the life you are scrolling past is yours."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 80


def is_single_sentence(text: str) -> bool:
    """True when the text is one sentence: no internal sentence-ending
    punctuation, and it ends with exactly one terminal mark."""
    stripped = text.strip()
    if not stripped:
        return False
    # Exactly one sentence terminator, and it must be the final character.
    terminators = re.findall(r"[.!?]", stripped)
    if len(terminators) != 1 or not stripped.endswith((".", "!", "?")):
        return False
    return True


def verify_gate(text: str) -> None:
    """Raise SystemExit with a clear message if the gate fails."""
    if not text or not text.strip():
        sys.exit("gate failed: entry is empty or only whitespace")
    # The gate counts Python characters; the entry must also be encodable
    # as UTF-8 and contain no line breaks or control characters, so the
    # file it lands in is exactly one line of text.
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        sys.exit("gate failed: entry is not valid UTF-8 text")
    if any(ord(ch) < 0x20 for ch in text):
        sys.exit("gate failed: entry contains a line break or control character")
    if len(text) > MAX_CHARS:
        sys.exit(f"gate failed: {len(text)} chars exceeds {MAX_CHARS}")
    if not is_single_sentence(text):
        sys.exit("gate failed: entry is not exactly one sentence")


def main() -> None:
    verify_gate(FORTUNE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORTUNE)
    print(f"wrote {OUTPUT_PATH}: {len(FORTUNE)} chars")
    print(FORTUNE)


if __name__ == "__main__":
    main()
