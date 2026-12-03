"""The easiest bounty in the world: say one word.

The word is Petrichor -- the smell of rain on dry earth after a long
dry spell. One word, no sentence around it, no punctuation after it.
The script below makes sure the word is exactly one word, then files it.
"""

import os
from pathlib import Path

WORD = "Petrichor"

pieces = WORD.split()
if len(pieces) != 1:
    raise SystemExit(f"expected a single word, got {len(pieces)} pieces")
if not WORD.isalpha():
    raise SystemExit("the word must be letters only")
if WORD != WORD.strip():
    raise SystemExit("the word must not carry stray spaces")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
out_dir.mkdir(parents=True, exist_ok=True)

entry_file = out_dir / "entry.txt"
entry_file.write_text(WORD, encoding="utf-8")

print(f"wrote the word {WORD!r} to {entry_file}")
