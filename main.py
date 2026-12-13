"""Report what the fridge light saw.

The confession lives in entry.txt next to this script. It is found through
the script's own path rather than the caller's working directory, written
to /output/entry.txt for the grader, and printed instead when that output
directory cannot be created.
"""

from pathlib import Path

CONFESSION_FILE = Path(__file__).resolve().parent / "entry.txt"
GRADER_FILE = Path("/output/entry.txt")


def confession():
    return CONFESSION_FILE.read_text(encoding="utf-8").strip()


def file_report(text):
    try:
        GRADER_FILE.parent.mkdir(parents=True, exist_ok=True)
        GRADER_FILE.write_text(text, encoding="utf-8")
    except OSError:
        print(text)


if __name__ == "__main__":
    file_report(confession())
