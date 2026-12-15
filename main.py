#!/usr/bin/env python3
"""Funniest reason for running late today."""
import os
from pathlib import Path

late_line = 'I am late because my house keys staged a protest in the one coat I swore I would never wear again, and negotiations took twenty minutes.'
assert 'keys' in late_line, 'vivid cause'
assert 'negotiations' in late_line, 'tight punchline'
assert len(late_line) < 200, 'stands alone'
assert "\n" not in late_line, "single line only"
out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_folder.mkdir(parents=True, exist_ok=True)
(out_folder / "entry.txt").write_text(late_line + "\n", encoding="utf-8")
print(late_line)
# Revised: checked output shape before entry.
