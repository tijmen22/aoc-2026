"""Download puzzle inputs once and cache them in inputs/NN.txt."""

import os
import urllib.error
import urllib.request
from pathlib import Path

from aoc import ROOT, YEAR

INPUTS = ROOT / "inputs"
USER_AGENT = "aoc-2026 personal fetch script"


def load_env() -> dict[str, str]:
    """Read KEY=value lines from .env; real environment variables win."""
    env = {}
    path = ROOT / ".env"
    if path.exists():
        for line in path.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                env[key.strip()] = value.strip().strip("\"'")
    return env | {k: v for k, v in os.environ.items() if k.startswith("AOC_")}


def get_input(day: int) -> str:
    """Return the raw input for a day, downloading it only if not cached."""
    path = INPUTS / f"{day:02d}.txt"
    if not path.exists():
        INPUTS.mkdir(exist_ok=True)
        path.write_text(download(day))
    return path.read_text()


def download(day: int) -> str:
    env = load_env()
    session = env.get("AOC_SESSION")
    if not session:
        raise SystemExit("No AOC_SESSION found. Put it in .env (see README).")

    agent = USER_AGENT
    if contact := env.get("AOC_CONTACT"):
        agent += f" ({contact})"

    request = urllib.request.Request(
        f"https://adventofcode.com/{YEAR}/day/{day}/input",
        headers={"Cookie": f"session={session}", "User-Agent": agent},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read().decode()
    except urllib.error.HTTPError as e:
        if e.code == 404:
            raise SystemExit(f"Day {day} is not available yet.")
        if e.code in (400, 500):
            raise SystemExit("Download refused: AOC_SESSION is probably expired or wrong.")
        raise SystemExit(f"Download failed: HTTP {e.code} {e.reason}")
