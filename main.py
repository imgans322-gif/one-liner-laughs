# One-Liner Laughs entry
import os

line = "My calendar has so many reminders, even my snooze button asked for a day off."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
