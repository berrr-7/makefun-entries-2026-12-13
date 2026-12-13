"""Entry program: emit the one-line review stored beside this file.

The line lives in entry.txt in the same directory as this script, so the
program works no matter which directory it is launched from. In the grading
sandbox the line is written to /output/entry.txt; anywhere that path cannot
be created, the line is printed to stdout instead.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def load_line():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(script_dir, "entry.txt")
    with open(entry_path, encoding="utf-8") as handle:
        return handle.read().strip()


def emit(line):
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        print(line)


def main():
    emit(load_line())


if __name__ == "__main__":
    main()
