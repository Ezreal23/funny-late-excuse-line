#!/usr/bin/env python3
"""Write one funny excuse for being late to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my phone picked this morning to update, "
    "then spent twenty minutes becoming exactly the same phone, only slower."
)
MAX_CHARS = 160


def main() -> None:
    assert EXCUSE.strip() == EXCUSE
    assert "\n" not in EXCUSE and "\r" not in EXCUSE
    assert 1 <= len(EXCUSE) <= MAX_CHARS, len(EXCUSE)
    # One sentence: a single terminal full stop, at the very end.
    assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")

    # Read back and verify exactly what the scorer will see.
    written = target.read_text(encoding="utf-8")
    assert written == EXCUSE + "\n"
    assert len(written.rstrip("\n")) <= MAX_CHARS
    print(f"OK {len(EXCUSE)} chars: {EXCUSE}")


if __name__ == "__main__":
    main()
