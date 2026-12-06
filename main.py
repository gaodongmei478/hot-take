"""Write the bold Bitcoin/AI 2027 call to /output/entry.txt.

One line, one country-sized comparison, one punch.
"""

import os

LINE = (
    "By 2027, an AI-managed fund will hold more Bitcoin than El Salvador, "
    "and its risk team will be a single prompt."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
