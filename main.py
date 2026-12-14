#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You" ($2, https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-e6972496), by @piratedyan-02.
Gate: at most 200 characters, one line, English. 140 characters.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = "Sorry I didn't wake you — you hit snooze nine times, called me a liar at 7 a.m., then threw me across the room; I took the hint and retired."

def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
