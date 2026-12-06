#!/usr/bin/env python3
"""Out of Office, Out of Patience entry copier (stdlib only).

Reads entry.txt shipped next to this file and writes it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).

Fail-fast gates mirror the bounty RULES.txt gate, plus an auto-reply guard so
the line actually reads as an out-of-office auto-reply:
  * UTF-8 text, 1-160 characters, not only whitespace
  * exactly one line (a single trailing newline is allowed)
  * reads as an out-of-office auto-reply (contains "out of office")
  * carries a concrete number (a digit), so the snap is specific, not generic
  * punchline lands in the last words (ends with "ever sent.")
  * ends with a period, no control characters, no double spaces
"""

import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"


def fail(msg: str) -> "SystemExit":
    return SystemExit(f"main.py: FAIL: {msg}")


def main() -> int:
    raw = ENTRY.read_bytes()

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise fail(f"entry.txt is not valid UTF-8: {exc}") from exc

    body = text[:-1] if text.endswith("\n") else text

    if not (1 <= len(body) <= 160):
        raise fail(f"entry is {len(body)} characters, must be 1-160")
    if not body.strip():
        raise fail("entry is only whitespace")
    if "\n" in body or "\r" in body:
        raise fail("entry must be a single line")
    if "out of office" not in body.lower():
        raise fail("entry must read as an out-of-office auto-reply")
    if not re.search(r"\d", body):
        raise fail("entry must carry a concrete number (a digit)")
    if not body.endswith("ever sent."):
        raise fail("punchline must land in the last words (end 'ever sent.')")
    if not body.endswith("."):
        raise fail("entry must end with a period")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in body):
        raise fail("entry must not contain control characters")
    if "  " in body:
        raise fail("entry must not contain double spaces")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(raw)

    print(f"main.py: wrote {len(raw)} bytes to {out_path} "
          f"({len(body)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
