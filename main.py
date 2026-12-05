import os
from pathlib import Path

# One line, straight-faced, with the punchline last.

line = "Sorry I'm late—my neighbour locked himself out in a towel and I became his ladder, locksmith, and alibi."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(line + "\n", encoding="utf-8")
