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
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
