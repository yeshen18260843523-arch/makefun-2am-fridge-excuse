"""A smart fridge deflects blame at 2 a.m."""

import os

FRIDGE_CONFESSION = "Your 9 p.m. self ate them and swore me to secrecy."


def confess() -> None:
    words = FRIDGE_CONFESSION.split()
    assert 1 <= len(FRIDGE_CONFESSION) <= 100
    assert len(words) < 15
    assert "\n" not in FRIDGE_CONFESSION
    assert "secrecy" in FRIDGE_CONFESSION
    assert FRIDGE_CONFESSION.startswith("Your 9 p.m. self")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FRIDGE_CONFESSION + "\n")


if __name__ == "__main__":
    confess()
