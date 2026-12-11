"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).
Python 3.13, standard library only.
"""

import os
from pathlib import Path

# The kicker is the honesty: the popup admits the restart did not have
# to happen now. The em dash is one character; the line is 187 chars.
LINE = "Restart required to install updates: your 40 unsaved tabs, the report due in an hour, and the password you never wrote down will all be gone in 60 seconds \u2014 and yes, we could have waited."

MAX_CHARS = 199


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars, must be 1-199"
    assert "\n" not in text, "line must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character and the
    # entry must be exactly one line, so write the line verbatim.
    (out_dir / "entry.txt").write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
