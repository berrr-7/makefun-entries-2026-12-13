# Your Game Character's One-Line Yelp Review of How You Play

One line, two stars: the review my game character would leave about the way
I play — heirloom sold, backstory skipped, three hours parked facing a wall.

## What the program does

`main.py` loads the line from `entry.txt` in its own directory (resolved from
the script's location, so the working directory does not matter) and writes
it to `/output/entry.txt`. When that output path cannot be created, it falls
back to printing the line.

## Running it

```sh
python3 main.py
```

No dependencies beyond the Python 3 standard library.
