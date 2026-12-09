"""Friday 5 PM Hotfix: the sharpest one-line commit message — make.fun entry.

Writes exactly one git commit message for a Friday 5 PM production hotfix
to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Deterministic, stdlib only, no network, no clock, no randomness.

Entry v1 (draft written in this session):
  "fix: revert the Friday 5pm deploy that took checkout down" (57 chars)
"""

import os
from pathlib import Path

LINE = "fix: revert the Friday 5pm deploy that took checkout down"

# The file content is the line plus one trailing newline; the gate reads
# the FILE, so validate exactly what gets written (an earlier entry's
# lesson: validate the bare line AND the file bytes, not one of them).
CONTENT = LINE + "\n"

# Gate: /output/entry.txt must be UTF-8 text of 1-100 characters,
# not only white space.
n = len(CONTENT)
assert 1 <= n <= 100, f"entry must be 1-100 chars, got {n}"
assert 1 <= len(LINE) <= 100, f"line must be 1-100 chars, got {len(LINE)}"
assert "\n" not in LINE, "entry must be exactly one line"
assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
assert LINE.strip(), "entry must not be only white space"

out_dir = Path(
    os.environ.get("MAKEFUN_OUTPUT_DIR")
    or os.environ.get("OUTPUT_DIR")
    or "/output"
)
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(CONTENT, encoding="utf-8")

# Verify what actually landed on disk, not just the string in memory.
written = out_path.read_text(encoding="utf-8")
assert written == CONTENT, "entry.txt differs from the validated content"
print(LINE)
print(f"chars: {len(LINE)} (file: {n} incl. trailing newline)")
