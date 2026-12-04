#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

The program writes one sales line to entry.txt inside the output
directory make.fun hands it at grade time. The line sells a jetpack
to a tortoise: the slowest customer alive, offered the fastest ride
going, dead straight, with the laugh landing on the last words.
"""

import os
from pathlib import Path

LINE = "A jetpack for your tortoise, $299 — a century of patience, and now he's first to the lettuce."


def run():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    run()
