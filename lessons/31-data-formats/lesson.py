"""Lesson 31: JSON, JSON Lines and CSV. Run: uv run lesson.py"""

import csv
import json
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)

# Step 1: from Python to JSON, and back
config = {"name": "tiny", "layers": 2, "dropout": None, "bias": True}
text = json.dumps(config)
print(text)
print(json.loads(text) == config)

# Step 2: JSON in a file
path = OUT / "config.json"
path.write_text(json.dumps(config, indent=2), encoding="utf-8")
print(path.read_text(encoding="utf-8"))
print(json.dumps({"word": "مرحبا"}))
print(json.dumps({"word": "مرحبا"}, ensure_ascii=False))

# Step 3: JSON Lines, one record in each line
records = [{"text": "I love it", "label": 1}, {"text": "Not good", "label": 0}]
path = OUT / "reviews.jsonl"
with path.open("w", encoding="utf-8") as file:
    for record in records:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")
print(path.read_text(encoding="utf-8"), end="")

with path.open(encoding="utf-8") as file:
    print([json.loads(line)["label"] for line in file])

# Step 4: CSV, a table
with (HERE / "data" / "scores.csv").open(encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))
print(rows[0])
print(max(float(row["loss"]) for row in rows))

with (OUT / "best.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["model", "note"])
    writer.writeheader()
    writer.writerow({"model": "small", "note": "fast, but simple"})
print((OUT / "best.csv").read_text(encoding="utf-8"))
