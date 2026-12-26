"""Lesson 31: answers to the tasks. Try first. Run: uv run answers.py"""

import csv
import json
from pathlib import Path

HERE = Path(__file__).parent


# Task 1: change one value in a JSON text
def with_layers(text, layers):
    """Return the JSON text with another number of layers."""
    config = json.loads(text)
    config["layers"] = layers
    return json.dumps(config)


# Task 2: from CSV to JSON Lines, with real numbers
def csv_to_jsonl(path):
    """Return one line of JSON for each row. Numbers are numbers, not strings."""
    lines = []
    with path.open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            row["loss"] = float(row["loss"])
            row["epochs"] = int(row["epochs"])
            lines.append(json.dumps(row))
    return "\n".join(lines)


# Task 3: count the labels in JSON Lines
def count_labels(lines):
    """Return how often every label appears."""
    counts = {}
    for line in lines:
        label = json.loads(line)["label"]
        counts[label] = counts.get(label, 0) + 1
    return counts


if __name__ == "__main__":
    print(with_layers('{"name": "tiny", "layers": 2}', 4))
    print(csv_to_jsonl(HERE / "data" / "scores.csv"))
    print(count_labels(['{"label": "good"}', '{"label": "bad"}', '{"label": "good"}']))
