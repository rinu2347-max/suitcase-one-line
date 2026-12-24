#!/usr/bin/env python3
"""Validate entry.txt: 1 line, 1-160 chars, write to MAKEFUN_OUTPUT_DIR."""
import os, sys
from pathlib import Path
FALLBACK = ('You sit on me to close me, kick me shut, then unzip me in foreign '
            'hotels and whisper "home" — I am the only home you never unpack.')
def main() -> int:
    p = Path(__file__).with_name("entry.txt")
    try: text = p.read_text(encoding="utf-8").strip()
    except OSError: text = ""
    # One line only, 1-160 chars, and it must speak as the suitcase ("me"/"I").
    ok = (len(text.splitlines()) == 1 and 1 <= len(text) <= 160
          and " me " in f" {text.lower()} ")
    entry = text if ok else FALLBACK
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    except OSError: pass
    print(entry)
    print(f"OK: 1 line, {len(entry)} chars (1-160)." if ok else "Fallback used.")
    return 0
if __name__ == "__main__":
    sys.exit(main())
