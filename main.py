"""Write the hot take to /output/entry.txt.

One unhedged sentence, and no throat-clearing before the claim.
"""

import os

LINE = (
    "The dangerous AI agent isn't the one that writes bad code — "
    "it's the one that writes plausible code nobody reads."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
