"""Emit the wallet's one-star review.

The review text sits in entry.txt next to this script. It is located through
the script's own path, never the caller's working directory, then written to
/output/entry.txt for the grader. Outside the sandbox, where /output may not
be creatable, the line goes to stdout instead.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
DESTINATION = Path("/output/entry.txt")


def read_review():
    return (HERE / "entry.txt").read_text(encoding="utf-8").strip()


def deliver(text):
    try:
        DESTINATION.parent.mkdir(parents=True, exist_ok=True)
        DESTINATION.write_text(text, encoding="utf-8")
    except OSError:
        print(text)


if __name__ == "__main__":
    deliver(read_review())
