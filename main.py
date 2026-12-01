#!/usr/bin/env python3
"""Gym excuse, entry 2: write one single-line excuse to /output/entry.txt.

The line is the funniest excuse for skipping the gym today, chosen by the
quality gate: a short line, one vivid specific detail (the membership that
auto-renews), payoff landing on the last few words, no cardio reframe.
"""

import os

LINE = "My gym membership auto-renews every month — the most consistent workout I have."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Self-check against the bounty gate: UTF-8 text, 1-200 chars, one line,
    # no trailing newline, byte-exact.
    raw = open("/output/entry.txt", "rb").read()
    text = raw.decode("utf-8")
    assert text == LINE, "entry.txt is not the exact line"
    assert 1 <= len(text) <= 200, "entry.txt outside the 1-200 char gate"
    assert "\n" not in text, "entry.txt must be a single line"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"


if __name__ == "__main__":
    main()
