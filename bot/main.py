#!/usr/bin/env python3
"""Write the entry for The One Reply That Ends Any Group-Chat Argument (make.fun bounty u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)."""
import os
from pathlib import Path

ENTRY = 'New rule: whoever types in ALL CAPS has to host, cook, and explain this thread to Grandma.'
MAX_WORDS = 25
MAX_CHARS = 280


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY.split()) <= MAX_WORDS, f"entry exceeds {MAX_WORDS} words"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
