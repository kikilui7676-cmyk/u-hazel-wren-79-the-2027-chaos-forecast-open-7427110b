import os
from pathlib import Path

# Fragments of the forecast line, in order.
PARTS = [
    "September 2027: a dozen eggs costs more ",
    "than I make in an hour, and my kid asks, ",
    '"Dad ',
    "\u2014",
    ' are we poor now, or just early?"',
]
LINE = "".join(PARTS) + "\n"

OUT = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
OUT.mkdir(parents=True, exist_ok=True)
OUT.joinpath("entry.txt").write_text(LINE, encoding="utf-8")
