# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/berrr-7/makefun-entries-2026-12-13/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/berrr-7/makefun-entries-2026-12-13/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153).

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
