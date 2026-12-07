"""make.fun Growth entry: writes one text to /output/entry.txt."""
import os

ENTRY = "Recalculating… please turn left. I have no idea what's down there, but I said it with enough confidence that you'll do it anyway."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
