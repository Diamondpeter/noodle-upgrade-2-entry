#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single sentence — the best real-world upgrade for one packet of
instant noodles — to /output/entry.txt (at most 180 characters).
"""

import os

ENTRY = (
    "Whisk the soup powder with an egg yolk and a ladle of hot broth into a "
    "silky tare, toss the noodles through it, and finish with chilli oil "
    "\u2014 instant noodles, carbonara soul."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back and confirm the file holds exactly what we wrote.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the sentence"
    assert written.encode("utf-8") == text.encode("utf-8")
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
