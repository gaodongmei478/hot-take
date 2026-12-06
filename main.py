"""Write the 2027 prediction to /output/entry.txt.

One sentence, one pun, no hedge.
"""

import os

LINE = "By 2027, the AI race will be won by whoever has the most power — literally."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
