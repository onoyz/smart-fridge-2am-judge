"""What a smart fridge posts to the family group chat at 2 a.m.

Fourth door opening of the night: the leftover lasagna has been
inspected more often than the smoke alarm, and still nothing is eaten.
"""

from pathlib import Path

TEXT = (
    "Family update, 2:07 a.m.: fourth door opening, the leftover lasagna "
    "has been inspected more than our smoke alarm, and still nobody "
    "has eaten anything."
)
LIMIT = 180
SPOT = Path("/output/entry.txt")


def check_text(text):
    """One sentence, inside the 180-character gate, fridge-voiced."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"text runs {len(text)} chars, gate is 1 to {LIMIT}")
    for needed in ("2:07 a.m.", "fourth door opening", "lasagna", "smoke alarm"):
        if needed not in text:
            raise ValueError(f"text is missing {needed!r}")
    if "\n" in text or text.strip() != text:
        raise ValueError("text must fit on one clean line")


def send():
    check_text(TEXT)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(TEXT, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != TEXT:
        raise OSError("text on disk differs from the source")
    print(f"fridge message posted: {len(TEXT)} chars, {len(TEXT.split())} words")


if __name__ == "__main__":
    send()
