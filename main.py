"""One excuse, blurted out right after the meeting nap."""

import os
from pathlib import Path

MAX_CHARS = 160
LINE = (
    "Sorry, Dana, I shut my eyes at slide 47 to picture "
    "the migration and woke up in charge of it."
)


def check(text):
    if not text.strip() or "\n" in text:
        raise ValueError("needs to be one filled line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"{len(text)} chars, cap is {MAX_CHARS}")
    if text != text.strip() or "  " in text:
        raise ValueError("stray spaces")
    return text


def main():
    target = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(check(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
