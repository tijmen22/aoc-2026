# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026) (12 days), in Python.

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```sh
uv sync
```

Then create `.env` with your session cookie. Find it in your browser's dev tools:
Application/Storage → Cookies → `adventofcode.com` → `session`.

```sh
AOC_SESSION=53616c7465645f5f...
# Optional: added to the User-Agent of input downloads
# AOC_CONTACT=github.com/you/aoc-2026
```

The cookie lasts about a month. If downloads start failing, copy a fresh one.

## Daily workflow

```sh
uv run aoc 9          # create days/day09.py if missing, fetch input, run both parts with timings
uv run aoc 9 --test   # run day 9's sample tests
uv run pytest         # run every day's sample tests
```

1. `uv run aoc 9` creates `days/day09.py` from a template.
2. Paste the sample from the puzzle text into `SAMPLE` and its answer into `SAMPLE_PART1`.
   Tests stay skipped until the expected answer is filled in.
3. Write `part1(text)`, check with `--test`, then run against the real input.
4. Submit the answer on the website by hand, then do the same for part 2.

`text` is the raw input with only the final newline removed.

## Layout

```
aoc/         runner (cli.py) and input fetcher (fetch.py)
days/        one file per day: part1, part2 and the sample tests
utils.py     helpers shared between days
inputs/      cached puzzle inputs (gitignored, never committed)
.env         session cookie (gitignored)
```

Inputs are not committed: the Advent of Code creator asks people not to share them. Each input is downloaded only once.
