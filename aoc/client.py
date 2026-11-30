"""Downloads puzzle inputs from adventofcode.com.

Needs your session cookie: log in on the site, open the browser dev tools,
copy the `session` cookie and put `AOC_SESSION=<value>` in `.env` at the repo
root (gitignored), or set it as an environment variable.
"""

import os
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

from aoc.paths import ROOT, input_path

# Puzzles unlock at midnight US Eastern time, which is UTC-5 all December.
AOC_TZ = timezone(timedelta(hours=-5))
# AoC asks automated tools to identify themselves.
USER_AGENT = "github.com/ktouchie/advent-of-code (personal input downloader)"


class InputError(Exception):
    """The input can't be fetched; the message says why and what to do."""


def now() -> datetime:
    return datetime.now(AOC_TZ)


def unlock_time(year: int, day: int) -> datetime:
    return datetime(year, 12, day, tzinfo=AOC_TZ)


def session_token() -> str | None:
    """AOC_SESSION from the environment, else from the `.env` file."""
    if token := os.environ.get("AOC_SESSION"):
        return token.strip()
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text().splitlines():
            key, _, value = line.partition("=")
            if key.strip() == "AOC_SESSION" and value.strip():
                return value.strip().strip("\"'")
    return None


def download_input(year: int, day: int) -> str:
    """Fetch the input, save it under inputs/ and return it."""
    unlock = unlock_time(year, day)
    if now() < unlock:
        local = unlock.astimezone()  # this computer's time zone
        raise InputError(
            f"{year} day {day} isn't unlocked yet. It unlocks "
            f"{local:%d %B at %H:%M} ({local.tzname()})."
        )
    token = session_token()
    if token is None:
        raise InputError(
            "No AOC_SESSION set, so the input can't be downloaded. Add it to "
            f".env (see aoc/client.py) or paste the input into "
            f"{input_path(year, day).relative_to(ROOT)}."
        )
    request = urllib.request.Request(
        f"https://adventofcode.com/{year}/day/{day}/input",
        headers={"Cookie": f"session={token}", "User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data: str = response.read().decode()
    except urllib.error.HTTPError as error:
        hints = {
            400: " Your AOC_SESSION may have expired.",
            401: " Your AOC_SESSION may have expired.",
            404: " That day doesn't exist (since 2025 the event has 12 days).",
        }
        hint = hints.get(error.code, "")
        raise InputError(f"Download failed: HTTP {error.code}.{hint}") from error
    path = input_path(year, day)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data)
    return data


def get_input(year: int, day: int) -> str:
    """The saved input, downloading it the first time."""
    path = input_path(year, day)
    if path.exists():
        return path.read_text()
    return download_input(year, day)
