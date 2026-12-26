"""Check training examples before you use them. Run: uv run check_data.py"""

import json
from pathlib import Path


def problem(record):
    """Return what is wrong with a record, or None."""
    messages = record.get("messages", [])
    if len(messages) < 2:
        return "no answer"
    for message in messages:
        if not message["content"].strip():
            return "empty text"
    return None


good = 0
with (Path(__file__).parent / "data" / "chat.jsonl").open(encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        found = problem(json.loads(line))
        if found:
            print(f"line {number}: {found}")
        else:
            good += 1
print(good, "good examples")
