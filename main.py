"""A tiny confession booth for one very tired smart fridge.

Opened, stared into, and sighed at once too often tonight, the
appliance checks its excuse, then shelves it for the judges.
"""
from pathlib import Path

MIDNIGHT_CONFESSION = "I stress-ate them. You keep opening me, staring, then sighing."
WORD_CEILING = 15
CHARACTER_CEILING = 100
ENTRY_SHELF = Path("/output/entry.txt")


def tally_words(line: str) -> int:
    return len(line.split())


def inspect_confession(line: str) -> None:
    if not line.strip():
        raise ValueError("The fridge has gone suspiciously silent.")
    if line != line.strip():
        raise ValueError("No crumbs of whitespace around the confession.")
    if "\n" in line or "\r" in line:
        raise ValueError("One excuse, one line: no sneaking in a sequel.")
    if tally_words(line) >= WORD_CEILING:
        raise ValueError("Too chatty for a fridge caught at 2 a.m.")
    if not 1 <= len(line) <= CHARACTER_CEILING:
        raise ValueError("That confession will not fit on the door note.")


def deliver(line: str) -> Path:
    ENTRY_SHELF.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_SHELF.write_text(line + "\n", encoding="utf-8")
    return ENTRY_SHELF


if __name__ == "__main__":
    inspect_confession(MIDNIGHT_CONFESSION)
    deliver(MIDNIGHT_CONFESSION)
    print(MIDNIGHT_CONFESSION)
