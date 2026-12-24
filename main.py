#!/usr/bin/env python3
"""Validate entry.txt: 1 line, 1-160 chars, write to MAKEFUN_OUTPUT_DIR."""
import os, sys
from pathlib import Path
FALLBACK = ('You sit on me to close me, kick me shut, then unzip me in foreign '
            'hotels and whisper "home" — I am the only home you never unpack.')
def problems(text: str) -> list[str]:
    """Name every way a candidate breaks the one-line suitcase rule."""
    found = []
    if not text:
        found.append("empty")
    if len(text.splitlines()) != 1:
        found.append("not exactly one line")
    if not 1 <= len(text) <= 160:
        found.append(f"{len(text)} chars, outside 1-160")
    if " me " not in f" {text.lower()} ":
        found.append("does not speak as the suitcase (no 'me')")
    return found


def main() -> int:
    p = Path(__file__).with_name("entry.txt")
    try:
        text = p.read_text(encoding="utf-8").strip()
    except OSError:
        text = ""
    issues = problems(text)
    entry = text if not issues else FALLBACK
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    except OSError:
        pass  # Local runs without a writable /output still print the line.
    print(entry)
    if not issues:
        print(f"OK: 1 line, {len(entry)} chars (1-160), suitcase voice.")
    else:
        print("Fallback used: " + "; ".join(issues) + ".")
    return 0
if __name__ == "__main__":
    sys.exit(main())
