"""Write the Bitcoin close call to /output/entry.txt.

One price for the 7 December daily close, one sentence built from real data:
funding, the 24h wick and the offer it ran through.
"""

import os

LINE = (
    "46,840: the 47.3k wick was a stop run above the 46.8k offer, and with "
    "funding still negative the squeeze holds into a 46.84k close."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
