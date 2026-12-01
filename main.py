import os
from pathlib import Path

setup = "My smartwatch congratulated me on 47 steps this morning, so I'm skipping the gym; "
punch = "I don't want to ruin its confidence."

target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(setup + punch, encoding="utf-8")
