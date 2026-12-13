"""Print the two-star review of being human.

The sentence is stored in entry.txt beside this script and found through
the script's own location, so the caller's working directory is irrelevant.
The grader reads /output/entry.txt, so the sentence is written there when
possible and echoed to stdout otherwise.
"""

import os
import sys

ENTRY_NAME = "entry.txt"
GRADER_PATH = "/output/entry.txt"


def sentence():
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, ENTRY_NAME), encoding="utf-8") as fh:
        return fh.read().strip()


def publish(text):
    try:
        os.makedirs(os.path.dirname(GRADER_PATH), exist_ok=True)
        with open(GRADER_PATH, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        sys.stdout.write(text + "\n")


if __name__ == "__main__":
    publish(sentence())
