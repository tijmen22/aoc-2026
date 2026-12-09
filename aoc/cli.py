"""`uv run aoc DAY [--test]`: scaffold, fetch, run and time a day."""

import argparse
import importlib.util
import subprocess
import sys
import time

from aoc import ROOT
from aoc.fetch import get_input

DAYS = ROOT / "days"

TEMPLATE = '''import pytest

SAMPLE = """\\
"""
SAMPLE_PART1 = None  # expected answer for SAMPLE
SAMPLE_PART2 = None


def part1(text: str):
    ...


def part2(text: str):
    ...


@pytest.mark.skipif(SAMPLE_PART1 is None, reason="fill in SAMPLE and SAMPLE_PART1")
def test_part1():
    assert part1(SAMPLE.removesuffix("\\n")) == SAMPLE_PART1


@pytest.mark.skipif(SAMPLE_PART2 is None, reason="fill in SAMPLE and SAMPLE_PART2")
def test_part2():
    assert part2(SAMPLE.removesuffix("\\n")) == SAMPLE_PART2
'''


def main() -> None:
    parser = argparse.ArgumentParser(prog="aoc", description="Run an Advent of Code 2026 day.")
    parser.add_argument("day", type=int, choices=range(1, 13), metavar="DAY", help="1-12")
    parser.add_argument("--test", action="store_true", help="run the day's sample tests")
    args = parser.parse_args()

    path = DAYS / f"day{args.day:02d}.py"
    if not path.exists():
        DAYS.mkdir(exist_ok=True)
        path.write_text(TEMPLATE)
        print(f"Created {path.relative_to(ROOT)}", flush=True)

    if args.test:
        result = subprocess.run([sys.executable, "-m", "pytest", str(path)], cwd=ROOT)
        sys.exit(result.returncode)

    text = get_input(args.day).removesuffix("\n")

    sys.path.insert(0, str(ROOT))  # so day files can `import utils`
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    for part in (1, 2):
        start = time.perf_counter()
        answer = getattr(module, f"part{part}")(text)
        elapsed = time.perf_counter() - start
        if answer is None:
            print(f"Part {part}: (not implemented)")
        else:
            print(f"Part {part}: {answer}  ({format_time(elapsed)})")


def format_time(seconds: float) -> str:
    if seconds < 1e-3:
        return f"{seconds * 1e6:.0f} µs"
    if seconds < 1:
        return f"{seconds * 1e3:.1f} ms"
    return f"{seconds:.2f} s"
