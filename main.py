"""Deliver the unsent line to the boss.

The line is kept in entry.txt beside this script and located via the
script's own path, so it loads no matter which directory the caller runs
from. It is written to /output/entry.txt for the grader, or printed when
that directory cannot be created.
"""

import pathlib

UNSENT = pathlib.Path(__file__).resolve().parent / "entry.txt"
OUTBOX = pathlib.Path("/output/entry.txt")


def draft():
    return UNSENT.read_text(encoding="utf-8").strip()


def send(text):
    try:
        OUTBOX.parent.mkdir(parents=True, exist_ok=True)
        OUTBOX.write_text(text, encoding="utf-8")
    except OSError:
        print(text)


if __name__ == "__main__":
    send(draft())
