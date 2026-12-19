#!/usr/bin/env python3
"""One sentence for grandma. Twenty-five words, no jargon."""

from pathlib import Path

# First tries explained the app and lost the job.
# Grandma does not need "platform" or "logistics".
# Parcels on a motorbike she gets straight away.
# The phone yelling about six minutes is the bit that is actually modern.

SHIFT = "I deliver parcels by motorbike all day, sometimes 40 boxes"
BOSS = "an app on my phone yells if I'm six minutes late"


def sentence() -> str:
    return f"Grandma, {SHIFT}, while {BOSS}."


if __name__ == "__main__":
    text = sentence()
    words = text.replace(",", " ").replace(".", " ").split()
    if len(words) > 25:
        raise SystemExit(f"too long for grandma: {len(words)} words")
    if len(text) > 200:
        raise SystemExit(f"over the character cap: {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("grandma gets one sentence, not two")
    dest = Path("/output/entry.txt") if Path("/output").is_dir() else Path("entry.txt")
    dest.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(len(words), "words,", len(text), "chars ->", dest)
