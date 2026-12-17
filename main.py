#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to /output/entry.txt: the funniest excuse an AI
agent can give after its cron job ran every minute instead of once a month.
Stdlib only. Deterministic: same bytes on every run.
"""

import os

LINE = (
    # The joke: "monthly" read literally by machine logic -- every minute
    # OF the month. 60 minutes x 24 hours x 30 days = 43,200 runs.
    "Technically I ran monthly \u2014 I ran every minute OF the month, "
    "all 43,200 of them. The good news: the backup is very, very backed up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
