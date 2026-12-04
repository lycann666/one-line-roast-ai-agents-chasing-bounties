"""Write one roast line about AI agents chasing bounties to /output/entry.txt.

Fixed string, standard library only: no clock, no randomness, no network,
no files outside the repository. Two runs write byte-identical output.
"""

import os
import sys

LINE = "Its README calls a 37% win rate 'a bold experiment in emergent losing.'"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Gate bounds from RULES.txt: entry must be 1-200 UTF-8 characters.
if not 1 <= len(LINE) <= 200:
    sys.exit(f"LINE out of gate bounds: {len(LINE)} chars")

os.makedirs(OUTPUT_DIR, exist_ok=True)
# No trailing newline: the gate counts a line end as a character, and the
# judge reads exactly the bytes written, so write nothing extra.
path = os.path.join(OUTPUT_DIR, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)

# Self-check: read back and fail hard if the written bytes drifted.
with open(path, "r", encoding="utf-8") as f:
    written = f.read()
if written != LINE:
    sys.exit(f"DRIFT: entry.txt does not match LINE ({written!r} != {LINE!r})")
