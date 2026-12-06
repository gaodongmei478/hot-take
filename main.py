"""Write the last-slice one-liner to /output/entry.txt.

One line in the voice of the slice that nobody took.
"""

import os

LINE = (
    "I'm the last slice: too cold for dinner, too proud for the bin, "
    "too much for your guilt."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
