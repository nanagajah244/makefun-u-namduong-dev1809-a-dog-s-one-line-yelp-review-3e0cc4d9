#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review -- make.fun entry.

Writes one short, funny Yelp review in a dog's voice to /output/entry.txt.

Subject: the vacuum cleaner. Dog logic: it screams, it steals the dog's
crumbs (snacks), it never shares. The star rating is part of the joke:
one star only because zero stars is not an option on Yelp.
"""

import os
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ The vacuum screams, steals my crumbs, "
    "and never shares. "
    "One star — only because zero isn't an option."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
