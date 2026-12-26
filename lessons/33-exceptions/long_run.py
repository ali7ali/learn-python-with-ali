"""A long run that survives bad records. Run: uv run long_run.py"""

import json

LINES = [
    '{"text": "good example", "label": 1}',
    '{"text": "broken',
    '{"text": "no label"}',
    '{"text": "another good one", "label": 0}',
]


def run(lines):
    """Use the good records, and report the bad ones."""
    used, bad = 0, []
    for number, line in enumerate(lines, start=1):
        try:
            record = json.loads(line)
            label = record["label"]
        except json.JSONDecodeError:
            bad.append((number, "broken JSON"))
        except KeyError as error:
            bad.append((number, f"missing {error}"))
        else:
            used += 1
            print("train on:", record["text"], label)
    return used, bad


used, bad = run(LINES)
print("used:", used, "bad:", bad)
if len(bad) > len(LINES) / 2:
    raise ValueError("more than half of the data is bad")
