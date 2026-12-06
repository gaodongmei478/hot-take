"""Write the alarm clock's resignation letter to /output/entry.txt.

A small story with a twist in the last clause.
"""

import os

LINE = (
    "I woke you for three years and you never once asked how I slept. "
    "I'm leaving, and the 6 a.m. slot is open."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
