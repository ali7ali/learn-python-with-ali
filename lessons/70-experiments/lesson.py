"""Lesson 70: experiments you can repeat. Run: uv run lesson.py"""

import json
from dataclasses import fields, replace
from pathlib import Path

import pandas as pd
from experiment import Settings, run, save

RUNS = Path(__file__).parent / "out" / "runs.jsonl"
RUNS.parent.mkdir(exist_ok=True)
RUNS.unlink(missing_ok=True)

# Step 1 and 2: with a seed, the same result again
print(run(Settings(seed=1)) == run(Settings(seed=1)))

# Step 3: all the settings in one place
base = Settings()
print(base)
print(replace(base, neighbors=1))

# Step 4: save every run, with its settings
for scale in [False, True]:
    for neighbors in [1, 5, 25]:
        for seed in range(5):
            settings = Settings(neighbors=neighbors, scale=scale, seed=seed)
            save(settings, run(settings), RUNS)
lines = RUNS.read_text(encoding="utf-8").splitlines()
print(len(lines), "runs")

# Step 5: compare them in one table
runs = pd.read_json(RUNS, lines=True)
table = runs.groupby(["scale", "neighbors"])["accuracy"].agg(["mean", "std", "min", "max"])
print(table.round(3))

# Step 6: take an old line, and repeat it
old = json.loads(lines[17])
names = [field.name for field in fields(Settings)]
settings = Settings(**{name: old[name] for name in names})
print(settings)
print(old["accuracy"], round(run(settings), 4))
