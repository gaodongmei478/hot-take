"""Write the alarm clock's resignation letter to /output/entry.txt.

One line, with the numbers the clock has been keeping.
"""

import os

LINE = (
    "After 1,096 mornings and 3,287 snoozes, I am resigning to pursue a career "
    "in silence."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
