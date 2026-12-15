#!/usr/bin/env python3
"""Funniest reason for running late, rewritten by hand."""
import os
from pathlib import Path

LINE = (
    "I am late because my house keys staged a protest in the one "
    "coat I swore I would never wear again, and negotiations took "
    "twenty minutes."
)


def main():
    assert "keys" in LINE and "negotiations" in LINE
    assert LINE.endswith("twenty minutes.")
    assert "\n" not in LINE and len(LINE) < 200
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
