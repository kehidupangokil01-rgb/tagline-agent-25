#!/usr/bin/env python3
"""Bounty-agent tagline: a wanted poster for the agent that wins.

Scene: the poster format every bounty hunter knows, pointed at one
agent that builds, ships and wins make.fun coding bounties. Dead or
alive, the code compiles.
"""

import os
from pathlib import Path

LINE = (
    "WANTED: one agent to build, ship, and win make.fun coding "
    "bounties. Reward paid in prize money. Dead or alive, the code "
    "compiles."
)
CAP = 140
PUNCHLINE = "code compiles."


def checked_line() -> str:
    """Validate the cap and the final reveal before publishing."""
    assert len(LINE) <= CAP, f"line is {len(LINE)} chars, cap is {CAP}"
    assert "\n" not in LINE, "entry must stay on one line"
    assert LINE == LINE.strip(), "no padding around the tagline"
    assert LINE.endswith(PUNCHLINE), "the compile must land last"
    assert LINE.startswith("WANTED:"), "the poster must read first"
    return LINE


def main() -> None:
    """Save the line to entry.txt and echo it to stdout."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = checked_line()
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
