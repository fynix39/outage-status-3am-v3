"""Write the 3 A.M. outage status line to entry.txt.

The grader runs this as `python3 -P -s main.py` and reads
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). The line is one
calm, funny, honest status update of at most 140 characters.
"""

import os
from pathlib import Path

STATUS_LINE = (
    "3 A.M. outage: production's down, your data's untouched, rollback's "
    "running, and the deploy is pretending it was never here."
)


def main() -> None:
    # Gate guard: one line, 1-140 characters, never only whitespace, so a
    # future edit to STATUS_LINE cannot silently break the format.
    assert "\n" not in STATUS_LINE and 1 <= len(STATUS_LINE) <= 140
    assert STATUS_LINE.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(STATUS_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
