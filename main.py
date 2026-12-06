"""Write the post-wipe excuse to /output/entry.txt.

The sentence you say while the dashboard is still red.
"""

import os

LINE = "I was deleting the old cluster — turns out everything was the old cluster."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
