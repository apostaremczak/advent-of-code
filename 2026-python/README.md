# Advent of Code 2026 - Python

Python 3.15 + `uv` setup for Advent of Code 2026, based on [bczaicki/python-aoc-template](https://github.com/bczaicki/python-aoc-template).

## Quick Start

### 1. Install dependencies

```bash
uv sync
```

### 2. Set up your session cookie

```bash
cp .env.example .env
```

Edit `.env` and set `AOC_SESSION` to your `session` cookie from `adventofcode.com`.

### 3. Create a new day

```bash
uv run aoc create 1
```

This creates:
- `day1/solution/day01.py`
- `day1/tests/test_day01.py`
- `day1/solution/input.txt` (fetched automatically)
- `day1/description.txt` (fetched automatically)

You can also fetch input or description separately:

```bash
uv run aoc fetch-input 1
uv run aoc fetch-desc 1
```

### 4. Run tests

```bash
# Hot-reloading tests for a specific day
uv run test 1

# Run pytest directly
uv run pytest day1/tests/test_day01.py

# Run all tests
uv run pytest
```

### 5. Run a solution

```bash
uv run solution 1
```
