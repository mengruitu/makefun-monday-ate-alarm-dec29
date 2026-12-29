from pathlib import Path

line = "Running late. Monday’s trash day and the AirTag on my keys is stopping at every house."
entry = Path("/output/entry.txt")
if entry.parent.is_dir():
    entry.write_text(line + "\n", encoding="utf-8")
print(line)
