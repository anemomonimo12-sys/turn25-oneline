#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes one concrete, lawful one-week plan to /output/entry.txt.
The plan: thrift-store mugs and plates, bought cheap, resold at $5 each.
"""
import os

LINE = (
    "Day 1: spend $15 at thrift stores on mugs and plates, list each for $5 "
    "on Facebook Marketplace, keep $10 for tape and bus fare; sell 12 pieces "
    "by day 7 for $60, and if nothing sells by day 3, cut to $3 each and "
    "relist on Craigslist."
)


def main() -> None:
    # Self-check the gate before writing: 1-240 chars, single line, not blank.
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars, gate needs 1-240"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
