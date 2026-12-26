"""Meeting nap entry.

Writes one line to /output/entry.txt: what someone blurts out
right after waking up in a work meeting.
"""

from pathlib import Path

MAX_CHARS = 160
OUTPUT = Path("/output/entry.txt")

line = (
    "Sorry, quick question — was that nod in my sleep legally binding? "
    "Because I really can't lead the migration."
)


def check(text: str) -> str:
    """Hand the text back if it fits, complain if it doesn't."""
    if not text.strip():
        raise ValueError("nothing to write")
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if text != text.strip() or "  " in text or "\t" in text:
        raise ValueError("tidy up the spaces first")
    if text[-1] not in ".!?":
        raise ValueError("finish the sentence")
    if len(text) > MAX_CHARS:
        raise ValueError(f"{len(text)} characters is over {MAX_CHARS}")
    return text


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(check(line), encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
